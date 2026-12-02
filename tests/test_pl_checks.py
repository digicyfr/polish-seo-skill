"""Polish-market layer: pl_page_facts.py, pl_site_checks.py, pl_keyword_forms.py."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import pl_page_facts as facts  # noqa: E402
import pl_site_checks as site  # noqa: E402

SHOP_HOME = """<!doctype html><html lang="pl"><head><title>Kwiaciarnia w Kraków | Kwiaty z dostawą</title>
<meta name="description" content="Kwiaty z dostawą do Gdańsk i we Wrocławiu.">
<script type="application/ld+json">{"@type":"Organization","address":{"addressCountry":"PL"}}</script>
<script>gtag('consent','default',{'ad_storage':'denied'});</script></head>
<body><h1>Kwiaciarnia w Kraków</h1>
<form><input type="checkbox" name="newsletter_marketing" checked> Zgoda na newsletter</form>
<footer>Kwiaty Sp. z o.o., ul. Długa 1, 31-147 Kraków, NIP: 123-456-78-90, REGON 123456785, KRS 0000123456,
kapitał zakładowy 5 000 zł. Tel. 600 123 456 <a href="tel:600123456">zadzwoń</a>
<a href="/regulamin">Regulamin</a> <a href="/polityka-prywatnosci">Polityka prywatności</a>
<a href="https://ec.europa.eu/consumers/odr">Platforma ODR</a> Płatność BLIK, Przelewy24. Wysyłka InPost.</footer>
</body></html>"""

PRODUCT = """<!doctype html><html lang="pl"><head><title>Bukiet róż</title>
<script type="application/ld+json">{"@type":"Product","offers":{"priceCurrency":"PLN","price":"160.00"}}</script></head>
<body><h1>Bukiet róż</h1><p>Promocja -20%</p><del>200 zł</del> 160 zł""" + " tekst" * 50 + "</body></html>"


def crawl_fixture():
    return {
        "meta": {"start_url": "https://kwiaty.example.pl/"},
        "pages": [
            {"url": "https://kwiaty.example.pl/", "status": 200, "title": "Kwiaciarnia w Kraków | Kwiaty",
             "meta_description": "Dostawa do Gdańsk", "h1": ["Kwiaciarnia w Kraków"], "inlinks": 5,
             "schema_types": ["Organization"], "_is_html": True},
            {"url": "https://kwiaty.example.pl/produkt/bukiet-roz", "status": 200, "title": "Bukiet róż",
             "h1": ["Bukiet róż"], "inlinks": 2, "schema_types": ["Product"], "_is_html": True},
            {"url": "https://kwiaty.example.pl/Kwiaciarnia_Łódź", "status": 200, "title": "Kwiaciarnia Łódź",
             "h1": ["Kwiaty w Łódź"], "inlinks": 1, "schema_types": [], "_is_html": True},
            {"url": "https://kwiaty.example.pl/404", "status": 404, "title": "", "h1": [], "_is_html": True},
        ],
    }


def fake_fetch(url):
    html = PRODUCT if "produkt" in url else SHOP_HOME
    return html, {"final_url": url, "status": 200}


@pytest.fixture(scope="module")
def result():
    return site.analyse_site(crawl_fixture(), fake_fetch, 10, site.load_cities())


def test_nip_regon_checksums():
    assert facts.valid_nip("5260250274")
    assert not facts.valid_nip("1234567890")
    assert facts.valid_regon("123456785")
    ids = {i["type"]: i for i in facts.find_identifiers("NIP: 123-456-78-90 REGON 123456785 KRS 0000123456")}
    assert ids["NIP"]["checksum_ok"] is False
    assert ids["REGON"]["checksum_ok"] is True


def test_invisible_characters_do_not_hide_identifiers():
    text = facts.clean("NIP:⁠ 526-025-02-74")
    assert facts.find_identifiers(text)[0]["value"] == "5260250274"


def test_city_case_errors_found_in_titles_and_h1(result):
    found = {(i["found"], i["expected"]) for i in result["city_cases"]["issues"]}
    assert ("w Kraków", "w Krakowie") in found
    assert ("do Gdańsk", "do Gdańska") in found
    assert ("w Łódź", "w Łodzi") in found


def test_correct_forms_and_bare_city_keywords_are_not_flagged():
    pats = site._build_city_patterns(site.load_cities())
    for ok in ("Fryzjer Kraków", "Hotel w Krakowie", "we Wrocławiu", "pociąg do Kraków Główny",
               "kupię łódź w Gdyni", "ze Szczecina"):
        assert site.city_case_issues(ok, pats) == [], ok


def test_wrong_preposition_and_missing_letters():
    pats = site._build_city_patterns(site.load_cities())
    kinds = {(i["kind"], i["expected"]) for t in ("w Wrocławiu", "z Szczecina", "w Lodzi")
             for i in site.city_case_issues(t, pats)}
    assert ("wrong_preposition_form", "we Wrocławiu") in kinds
    assert ("wrong_preposition_form", "ze Szczecina") in kinds
    assert ("missing_polish_letters", "Łodzi") in kinds


def test_slug_issues_and_location_pages(result):
    slugs = {p["url"]: p["issues"] for p in result["slugs"]["pages_with_issues"]}
    issues = slugs["https://kwiaty.example.pl/Kwiaciarnia_Łódź"]
    assert {"polish_diacritics_in_url", "uppercase_in_url", "underscore_in_url"} <= set(issues)
    assert any(p["city"] == "Łódź" for p in result["city_cases"]["location_pages"])


def test_site_facts_shop(result):
    assert result["meta"]["site_type_guess"] == "shop"
    assert any(r["type"] == "NIP" for r in result["identifiers"]["invalid_checksums"])
    assert "zwroty_odstapienie" in result["legal_links"]["missing"]
    assert "regulamin" in result["legal_links"]["found"]
    assert "BLIK" in result["commerce"]["payments"]
    assert result["commerce"]["discounted_without_lowest_price_wording"] == [
        "https://kwiaty.example.pl/produkt/bukiet-roz"]
    assert result["consent"]["prechecked"]
    assert result["odr_platform_references"]
    assert "tel:600123456" in result["contact"]["tel_links_without_+48"]


def test_offsite_redirect_is_not_attributed_to_the_site():
    def fetch(url):
        return SHOP_HOME, {"final_url": "https://other.example.com/"}
    r = site.analyse_site(crawl_fixture(), fetch, 3, site.load_cities())
    assert r["meta"]["pages_checked"] == 0
    assert all("another domain" in e["error"] for e in r["meta"]["fetch_errors"])


def test_blocked_crawl_is_reported(tmp_path):
    crawl = tmp_path / "crawl.json"
    crawl.write_text(json.dumps({"meta": {"crawl_blocked_reason": "robots.txt unreachable"}, "pages": []}))
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "pl_site_checks.py"), "--crawl", str(crawl)],
                         capture_output=True, text=True, encoding="utf-8", check=True)
    assert json.loads(out.stdout)["error"] == "crawl was blocked"


def test_keyword_forms_groups_city_cases():
    words = "fryzjer kraków\nfryzjer w krakowie\nfryzjerzy kraków\nkoloryzacja włosów kraków\n"
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "pl_keyword_forms.py"), "-", "--json"],
                         input=words, capture_output=True, text=True, encoding="utf-8", check=True)
    groups = json.loads(out.stdout)["groups"]
    fryzjer = next(g for g in groups if "fryzjer w krakowie" in g["variants"])
    assert set(fryzjer["variants"]) >= {"fryzjer kraków", "fryzjer w krakowie", "fryzjerzy kraków"}


def test_cities_data_is_well_formed():
    cities = site.load_cities()
    assert len(cities) >= 80
    for c in cities:
        assert c["loc"].split(" ")[0] in ("w", "we"), c
        assert c["gen"].split(" ")[0] in ("z", "ze"), c


def test_page_facts_reports_city_cases_and_cards():
    f = facts.analyse(SHOP_HOME, "https://kwiaty.example.pl/")
    found = {(c["field"], c["expected"]) for c in f["city_cases"]}
    assert ("title", "w Krakowie") in found and ("h1", "w Krakowie") in found
    assert ("meta_description", "do Gdańska") in found
    f2 = facts.analyse("<html><body>Płatność kartą Visa</body></html>", "https://x.example.pl/")
    assert "karta (Visa/Mastercard)" in f2["payments"]
