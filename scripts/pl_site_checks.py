#!/usr/bin/env python3
"""Polish-market checks across a whole crawl, printed as JSON.

Reads the crawl summary written by crawl_site.py, checks every crawled title,
H1 and meta description for wrong city-name cases ("w Kraków" instead of
"w Krakowie"), then fetches a prioritised sample of pages (homepage, legal and
contact pages, product pages, location pages, best-linked pages) and collects
Polish facts on each with pl_page_facts.py: company identifiers with checksum
validation, legal-page links, phone and postcode formats, payments and
delivery, Omnibus lowest-price wording on discounted products, cookie consent,
pre-ticked consent boxes and links to the closed EU ODR platform.

Usage:
  pl_site_checks.py --crawl DOMAIN-audit/raw/crawl-summary.json --json
  pl_site_checks.py --crawl crawl-summary.json --max-pages 40 --verify-krs --output pl-site.json

The script measures; it does not judge. The seo-pl-legal, seo-pl-local and
seo-pl-ecommerce agents interpret the output with the pl-*.md references.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
from pathlib import Path
from typing import Any, Callable

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import pl_page_facts as facts  # noqa: E402

CITIES_PATH = _HERE.parent / "data" / "pl-cities.json"
DEFAULT_MAX_PAGES = 30
MAX_PAGES_CEILING = 150

LOC_PREPS = ("w", "we")
GEN_PREPS = ("z", "ze", "do", "od", "koło", "obok", "niedaleko", "okolice", "okolic")
# A nominative city name followed by one of these is part of a proper name
# (a station, an airport, an arena), not a grammar mistake.
PROPER_NAME_TAIL = re.compile(r"\s+(?:Główn\w*|Centraln\w*|Wschodni\w*|Zachodni\w*|Airport|Arena|Expo|Balice|Okęcie)\b")

LEGAL_KEYS_SHOP = ("regulamin", "polityka_prywatnosci", "cookies", "zwroty_odstapienie",
                   "dostawa_platnosci", "reklamacje", "kontakt")
LEGAL_KEYS_SERVICE = ("polityka_prywatnosci", "cookies", "kontakt")

PRIORITY_PATTERNS = [
    ("contact", re.compile(r"kontakt|contact|o-nas|about", re.I)),
    ("legal", re.compile(r"regulamin|polityka|prywatno|privacy|cookie|zwrot|odstapien|reklamac|dostaw|platnos|rodo|terms", re.I)),
    ("product", re.compile(r"/produkt|/product|/p/|,p\d|-p\d+|/sklep/|/shop/|/oferta/", re.I)),
]


# ---------------------------------------------------------------- city cases

def _fold(s: str) -> str:
    s = s.replace("ł", "l").replace("Ł", "L")
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def load_cities(path: Path = CITIES_PATH) -> list[dict[str, str]]:
    return json.loads(path.read_text(encoding="utf-8"))["cities"]


def _build_city_patterns(cities: list[dict[str, str]]) -> list[tuple[dict[str, str], re.Pattern, re.Pattern]]:
    out = []
    for c in cities:
        names = {c["name"], _fold(c["name"])}
        name_alt = "|".join(sorted((re.escape(n) for n in names), key=len, reverse=True))
        nom = re.compile(r"(?<![\w-])(" + "|".join(LOC_PREPS + GEN_PREPS) + r")\s+(" + name_alt + r")(?![\w-])",
                         re.IGNORECASE)
        # Right case, wrong preposition: "w Wrocławiu" instead of "we Wrocławiu".
        loc_prep, loc_word = c["loc"].split(" ", 1)
        gen_prep, gen_word = c["gen"].split(" ", 1)
        variants = []
        if loc_prep == "we":
            variants.append(r"w\s+" + re.escape(loc_word))
        if gen_prep == "ze":
            variants.append(r"z\s+" + re.escape(gen_word))
        prep = re.compile(r"(?<![\w-])(?:" + "|".join(variants) + r")(?![\w-])", re.IGNORECASE) if variants else None
        out.append((c, nom, prep))
    return out


def city_case_issues(text: str, patterns) -> list[dict[str, str]]:
    issues = []
    if not text:
        return issues
    for city, nom, prep in patterns:
        for m in nom.finditer(text):
            name_used = m.group(2)
            if PROPER_NAME_TAIL.match(text, m.end()):
                continue
            # Only flag when the city name is capitalised as a name, so the
            # common noun "łódź" (a boat) is not reported.
            if not name_used[:1].isupper():
                continue
            p = m.group(1).lower()
            expected = city["loc"] if p in LOC_PREPS else city["gen"]
            if p not in LOC_PREPS:
                expected = p + " " + city["gen"].split(" ", 1)[1] if p not in ("z", "ze") else city["gen"]
            issues.append({"city": city["name"], "found": m.group(0), "expected": expected,
                           "kind": "nominative_after_preposition",
                           "context": text[max(0, m.start() - 40): m.end() + 40].strip()})
        if prep:
            for m in prep.finditer(text):
                right = city["loc"] if m.group(0).lower().startswith("w") else city["gen"]
                issues.append({"city": city["name"], "found": m.group(0), "expected": right,
                               "kind": "wrong_preposition_form",
                               "context": text[max(0, m.start() - 40): m.end() + 40].strip()})
        for real in dict.fromkeys((city["loc"].split(" ", 1)[1], city["gen"].split(" ", 1)[1])):
            folded = _fold(real)
            if folded == real:
                continue
            for m in re.finditer(r"(?<![\w-])" + re.escape(folded) + r"(?![\w-])", text):
                issues.append({"city": city["name"], "found": m.group(0), "expected": real,
                               "kind": "missing_polish_letters",
                               "context": text[max(0, m.start() - 40): m.end() + 40].strip()})
    return issues


def location_city(url: str, title: str, h1: list[str], cities) -> str | None:
    slug = _fold(urllib.parse.unquote(urllib.parse.urlparse(url).path)).lower()
    for c in cities:
        forms = [c["name"], c["loc"].split(" ", 1)[1], c["gen"].split(" ", 1)[1]]
        slug_forms = {_fold(f).lower().replace(" ", "-") for f in forms}
        if any(re.search(r"(?<![a-z])" + re.escape(f) + r"(?![a-z])", slug) for f in slug_forms):
            return c["name"]
        hay = " ".join([title or ""] + list(h1 or []))
        if any(re.search(r"(?<![\w-])" + re.escape(f) + r"(?![\w-])", hay) for f in forms):
            return c["name"]
    return None


# ---------------------------------------------------------------- page choice

def _html_ok(p: dict[str, Any]) -> bool:
    return p.get("status") == 200 and p.get("_is_html", True) and not p.get("error")


def pick_pages(crawl: dict[str, Any], max_pages: int, cities) -> list[tuple[str, str]]:
    pages = [p for p in crawl.get("pages", []) if _html_ok(p)]
    start = crawl.get("meta", {}).get("start_url")
    chosen: list[tuple[str, str]] = []
    seen: set[str] = set()

    def add(url: str, why: str) -> None:
        if url and url not in seen and len(chosen) < max_pages:
            seen.add(url)
            chosen.append((url, why))

    home = next((p for p in pages if p.get("url") == start or p.get("final_url") == start), pages[0] if pages else None)
    if home:
        add(home.get("final_url") or home["url"], "homepage")
    for why, pat in PRIORITY_PATTERNS[:2]:
        for p in pages:
            if pat.search(p.get("final_url") or p["url"]):
                add(p.get("final_url") or p["url"], why)
    products = [p for p in pages if "Product" in (p.get("schema_types") or [])
                or PRIORITY_PATTERNS[2][1].search(p.get("final_url") or p["url"])]
    for p in products[: max(3, max_pages // 5)]:
        add(p.get("final_url") or p["url"], "product")
    for p in pages:
        if location_city(p.get("final_url") or p["url"], p.get("title") or "", p.get("h1") or [], cities):
            add(p.get("final_url") or p["url"], "location")
    for p in sorted(pages, key=lambda x: -(x.get("inlinks") or 0)):
        add(p.get("final_url") or p["url"], "well_linked")
    return chosen


# ---------------------------------------------------------------- aggregate

def _is_product(page_facts: dict[str, Any], why: str) -> bool:
    return why == "product" or "Product" in page_facts.get("jsonld", {}).get("types", [])


def analyse_site(crawl: dict[str, Any], fetch: Callable[[str], tuple[str, dict]], max_pages: int,
                 cities, verify_krs: Callable[[str], dict] | None = None) -> dict[str, Any]:
    patterns = _build_city_patterns(cities)
    pages = crawl.get("pages", [])
    start = crawl.get("meta", {}).get("start_url") or ""
    out: dict[str, Any] = {"notes": []}

    # 1. City cases and slugs on every crawled page (no fetch needed).
    city_issues, location_pages, slug_pages = [], [], []
    for p in pages:
        if not _html_ok(p):
            continue
        url = p.get("final_url") or p["url"]
        for field in ("title", "meta_description"):
            for i in city_case_issues(p.get(field) or "", patterns):
                city_issues.append({"url": url, "field": field, **i})
        for h in p.get("h1") or []:
            for i in city_case_issues(h, patterns):
                city_issues.append({"url": url, "field": "h1", **i})
        city = location_city(url, p.get("title") or "", p.get("h1") or [], cities)
        if city:
            location_pages.append({"url": url, "city": city, "title": p.get("title")})
        s = facts.slug_issues(url)
        if s["issues"]:
            slug_pages.append({"url": url, "issues": s["issues"]})

    # 2. Fetch a prioritised sample and collect Polish facts on each.
    chosen = pick_pages(crawl, max_pages, cities)
    checked, errors = [], []
    ids: dict[tuple[str, str], dict[str, Any]] = {}
    legal_found: dict[str, str] = {}
    phones, tel_bad, postcodes = set(), set(), set()
    payments, delivery, platforms, consent_tools, badges = set(), set(), set(), set(), set()
    capitals, prechecked, odr, non_pl, low_diacritics, omnibus_missing = [], [], [], [], [], []
    gtag_consent_pages, consent_default_pages, product_pages = [], [], []
    start_host = facts._base_domain(urllib.parse.urlparse(start).hostname)
    for url, why in chosen:
        try:
            html, info = fetch(url)
        except (OSError, ValueError, urllib.error.URLError) as e:
            errors.append({"url": url, "error": str(e)})
            continue
        final = info.get("final_url") or url
        if facts._base_domain(urllib.parse.urlparse(final).hostname) != start_host:
            errors.append({"url": url, "error": f"redirected to another domain: {final}"})
            continue
        f = facts.analyse(html, final, info)
        checked.append({"url": final, "why": why})
        text_issues = city_case_issues(" ".join([f.get("title") or ""] + f.get("h1", [])), patterns)
        for i in text_issues:
            if not any(c["url"] == final and c["found"] == i["found"] for c in city_issues):
                city_issues.append({"url": final, "field": "page", **i})
        for i in f["identifiers"]:
            rec = ids.setdefault((i["type"], i["value"]), {"type": i["type"], "value": i["value"],
                                                           "checksum_ok": i["checksum_ok"], "pages": []})
            if final not in rec["pages"]:
                rec["pages"].append(final)
        if f.get("share_capital"):
            capitals.append({"url": final, "value": f["share_capital"]})
        for k, v in f["legal_links"].items():
            legal_found.setdefault(k, v["url"])
        phones.update(f["phones"])
        tel_bad.update(f["tel_links_without_+48"])
        postcodes.update(f["postcodes"])
        payments.update(f["payments"])
        delivery.update(f["delivery"])
        platforms.update(f["platform_signals"])
        consent_tools.update(f["consent"]["tools"])
        badges.update(f["review_badges"])
        if f["consent"]["gtag_consent_call"]:
            gtag_consent_pages.append(final)
        if f["consent"]["consent_default_found"]:
            consent_default_pages.append(final)
        if f["consent"]["prechecked_consent_signals"]:
            prechecked.append({"url": final, "signals": f["consent"]["prechecked_consent_signals"]})
        if f["odr_platform_reference"]:
            odr.append({"url": final, "references": f["odr_platform_reference"]})
        if f["html_lang"] and not f["html_lang"].lower().startswith("pl"):
            non_pl.append({"url": final, "html_lang": f["html_lang"]})
        if f["text_chars"] > 2000 and f["polish_letter_ratio"] < 0.005:
            low_diacritics.append(final)
        if _is_product(f, why):
            product_pages.append(final)
            if f["omnibus"]["sale_signals"] and not f["omnibus"]["lowest_price_wording"]:
                omnibus_missing.append(final)
        for n in f["notes"]:
            if "parked" in n and n not in out["notes"]:
                out["notes"].append(n)

    is_shop = bool(product_pages or payments or {"WooCommerce", "Shoper", "IdoSell", "PrestaShop", "Shopify",
                                                  "Sky-Shop", "Magento", "Shoplo"} & platforms)
    wanted = LEGAL_KEYS_SHOP if is_shop else LEGAL_KEYS_SERVICE
    by_type: dict[str, list] = {}
    for rec in ids.values():
        by_type.setdefault(rec["type"], []).append(rec)
    conflicts = [t for t, recs in by_type.items() if len({r["value"] for r in recs if r["checksum_ok"]}) > 1]

    krs_checks = []
    if verify_krs:
        site_ids = {t: next((r["value"] for r in recs if r["checksum_ok"]), recs[0]["value"]) for t, recs in by_type.items()}
        for rec in by_type.get("KRS", [])[:3]:
            reg = verify_krs(rec["value"])
            if reg.get("found"):
                reg["nip_matches_site"] = (site_ids.get("NIP") == reg.get("nip")) if "NIP" in site_ids else None
                reg["regon_matches_site"] = ((reg.get("regon") or "").startswith(site_ids["REGON"])
                                             if "REGON" in site_ids else None)
            krs_checks.append(reg)

    if not [p for p in pages if _html_ok(p)]:
        out["notes"].append("the crawl returned no HTML pages (see the crawl meta: robots_skipped, errors_count); "
                            "nothing was checked. If robots.txt allows the homepage, run pl_page_facts.py on it")
    elif not checked:
        out["notes"].append("no page could be fetched for the Polish checks; see fetch_errors")
    elif not ids:
        out["notes"].append("no NIP, REGON or KRS found on the checked pages: footer data may be rendered by "
                            "JavaScript or missing; check the rendered homepage and contact page")

    out.update({
        "meta": {"start_url": start, "pages_in_crawl": len(pages), "pages_checked": len(checked),
                 "checked": checked, "fetch_errors": errors, "site_type_guess": "shop" if is_shop else "service"},
        "city_cases": {"issues": city_issues, "location_pages": location_pages},
        "slugs": {"pages_with_issues": slug_pages},
        "language": {"html_lang_not_polish": non_pl, "almost_no_polish_letters": low_diacritics},
        "identifiers": {"found": sorted(ids.values(), key=lambda r: (r["type"], r["value"])),
                        "invalid_checksums": [r for r in ids.values() if not r["checksum_ok"]],
                        "conflicting_types": conflicts, "share_capital": capitals,
                        "krs_register": krs_checks},
        "legal_links": {"found": legal_found,
                        "missing": [k for k in wanted if k not in legal_found] if checked else None,
                        "checked_against": "shop" if is_shop else "service"},
        "contact": {"phones": sorted(phones)[:20], "tel_links_without_+48": sorted(tel_bad)[:10],
                    "postcodes": sorted(postcodes)[:20]},
        "commerce": {"payments": sorted(payments), "delivery": sorted(delivery),
                     "platform_signals": sorted(platforms), "product_pages_checked": product_pages,
                     "discounted_without_lowest_price_wording": omnibus_missing},
        "consent": {"tools": sorted(consent_tools), "gtag_consent_call_pages": gtag_consent_pages,
                    "consent_default_pages": consent_default_pages, "prechecked": prechecked},
        "odr_platform_references": odr,
        "review_badges": sorted(badges),
    })
    return out



def _utf8_stdio():
    """Polish text must print on Windows consoles too, whose default code page cannot encode it."""
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass

def main(argv: list[str] | None = None) -> int:
    _utf8_stdio()
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--crawl", required=True, help="crawl-summary.json written by crawl_site.py")
    ap.add_argument("--max-pages", type=int, default=DEFAULT_MAX_PAGES,
                    help=f"pages to fetch for the Polish checks (default {DEFAULT_MAX_PAGES}, ceiling {MAX_PAGES_CEILING})")
    ap.add_argument("--verify-krs", action="store_true",
                    help="look up KRS numbers in the official register (api-krs.ms.gov.pl) and compare NIP/REGON")
    ap.add_argument("--output", help="also write the JSON to this file")
    ap.add_argument("--json", action="store_true", help="print JSON (default)")
    args = ap.parse_args(argv)
    crawl = json.loads(Path(args.crawl).read_text(encoding="utf-8"))
    if crawl.get("meta", {}).get("crawl_blocked_reason"):
        result: dict[str, Any] = {"error": "crawl was blocked", "reason": crawl["meta"]["crawl_blocked_reason"]}
    else:
        result = analyse_site(crawl, facts.fetch, max(1, min(args.max_pages, MAX_PAGES_CEILING)), load_cities(),
                              facts.verify_krs if args.verify_krs else None)
    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
