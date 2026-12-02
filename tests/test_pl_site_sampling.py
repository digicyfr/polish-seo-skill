"""pl_site_checks.py: sample selection and site-type guess on a multilingual B2B site.

Regressions from the digicyfr.com audit: 85 /xx/contact?source=... URLs filled
the whole 30-page sample with DE/EN contact variants, a B2B agency with
/products pages and a BLIK mention was guessed to be a shop, and a page about
delivery-platform integrations was taken for the delivery/payment policy.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import pl_page_facts as facts  # noqa: E402
import pl_site_checks as site  # noqa: E402

BASE = "https://www.agency.example"


def _page(path: str, inlinks: int = 1, **extra) -> dict:
    return {"url": BASE + path, "status": 200, "title": path, "h1": [], "inlinks": inlinks,
            "schema_types": [], "_is_html": True, **extra}


def multilingual_crawl() -> dict:
    pages = [_page("/", 90, final_url=BASE + "/en")]
    for lang in ("en", "de", "fr", "pl"):
        pages.append(_page(f"/{lang}", 50))
        pages.append(_page(f"/{lang}/privacy-policy", 40))
        pages.append(_page(f"/{lang}/products", 30))
        pages.append(_page(f"/{lang}/products/pos", 20))
    # The trap: tracking variants of the contact page, all highly linked.
    for lang in ("de", "en"):
        for i in range(40):
            pages.append(_page(f"/{lang}/contact?source=cta-{i}", 60,
                               canonical=f"{BASE}/{lang}/contact"))
    pages.append(_page("/pl/contact?source=footer", 10, canonical=BASE + "/pl/contact"))
    pages += [_page(f"/pl/uslugi/usluga-{i}", 5) for i in range(12)]
    pages += [_page(f"/en/blog/post-{i}", 8) for i in range(12)]
    return {"meta": {"start_url": BASE + "/"}, "pages": pages}


def test_query_string_variants_are_sampled_once_using_the_canonical():
    chosen = site.pick_pages(multilingual_crawl(), 30, site.load_cities())
    urls = [u for u, _ in chosen]
    assert len(urls) == len(set(urls))
    assert not any("?source=" in u for u in urls)
    contact = [u for u in urls if u.endswith("/contact")]
    assert sorted(contact) == [BASE + "/de/contact", BASE + "/en/contact", BASE + "/pl/contact"]


def test_polish_pages_come_first_on_a_multilingual_site():
    chosen = site.pick_pages(multilingual_crawl(), 30, site.load_cities())
    assert chosen[0] == (BASE + "/pl", "homepage")
    langs = [site.page_language(u) for u, _ in chosen]
    first_other = next(i for i, lang in enumerate(langs) if lang != "pl")
    assert all(lang == "pl" for lang in langs[:first_other])
    assert all(lang != "pl" for lang in langs[first_other:])
    # Every Polish page fits in the sample before any other language.
    polish = {p["url"].split("?")[0] for p in multilingual_crawl()["pages"] if "/pl" in p["url"]}
    assert {u for u, _ in chosen[:first_other]} == polish


def test_single_language_site_keeps_the_old_order():
    crawl = {"meta": {"start_url": BASE + "/"},
             "pages": [_page("/", 5), _page("/kontakt", 1), _page("/regulamin", 1), _page("/blog", 9)]}
    chosen = site.pick_pages(crawl, 10, site.load_cities())
    assert [w for _, w in chosen] == ["homepage", "contact", "legal", "well_linked"]


def test_content_parameters_are_not_collapsed():
    pages = site.dedupe_pages([_page("/index.php?id=1"), _page("/index.php?id=2"),
                               _page("/index.php?id=2&utm_source=x"), _page("/x?lang=pl"), _page("/x?lang=en")])
    assert len(pages) == 4


def test_page_language():
    assert site.page_language(BASE + "/pl/kontakt") == "pl"
    assert site.page_language(BASE + "/pl-PL/kontakt") == "pl"
    assert site.page_language(BASE + "/kontakt?lang=pl") == "pl"
    assert site.page_language(BASE + "/p/123") is None
    assert site.page_language(BASE + "/go/offer") is None


AGENCY = """<!doctype html><html lang="pl"><head><title>Cyfr POS</title>
<script type="application/ld+json">{"@type":"SoftwareApplication","offers":{"price":"0"}}</script>
<script type="application/ld+json">{"@type":"Product","name":"Moduł Odoo"}</script></head>
<body><h1>Cyfr POS</h1><p>Obsługujemy płatności BLIK i Przelewy24 w Twoim sklepie.</p>
<nav><a href="/pl/odoo/integracje-gastronomia">Integracje z platformami dostaw</a>
<a href="/pl/uslugi/bramki-platnosci">Bramki płatności</a></nav>
<footer><a href="/pl/privacy-policy">Polityka prywatności</a> <a href="/pl/contact">Kontakt</a></footer>
</body></html>"""

SHOP = """<!doctype html><html lang="pl"><head><title>Bukiet</title>
<script type="application/ld+json">{"@type":"Product","offers":{"@type":"Offer","price":"99.00","priceCurrency":"PLN"}}</script>
</head><body><button class="single_add_to_cart_button">Dodaj do koszyka</button>
<a href="/koszyk/">Koszyk</a>
<footer><a href="/dostawa-i-platnosci">Dostawa i płatności</a></footer></body></html>"""


def test_agency_with_products_pages_and_blik_is_not_a_shop():
    crawl = {"meta": {"start_url": BASE + "/pl"},
             "pages": [_page("/pl", 9), _page("/pl/products/cyfr-pos", 5, schema_types=["Product"])]}
    r = site.analyse_site(crawl, lambda u: (AGENCY, {"final_url": u}), 10, site.load_cities())
    assert "BLIK" in r["commerce"]["payments"]
    assert r["meta"]["site_type_guess"] == "service"
    assert r["meta"]["shop_signals"] == {}
    assert r["legal_links"]["checked_against"] == "service"
    assert "zwroty_odstapienie" not in r["legal_links"]["missing"]
    assert "reklamacje" not in r["legal_links"]["missing"]
    assert "dostawa_platnosci" not in r["legal_links"]["found"]


def test_real_shop_signals_make_a_shop():
    crawl = {"meta": {"start_url": BASE + "/"}, "pages": [_page("/", 9), _page("/produkt/bukiet", 3)]}
    r = site.analyse_site(crawl, lambda u: (SHOP, {"final_url": u}), 10, site.load_cities())
    assert r["meta"]["site_type_guess"] == "shop"
    assert set(r["meta"]["shop_signals"]) == {"add_to_cart", "cart_or_checkout_link", "product_offer_with_price"}
    assert r["legal_links"]["found"]["dostawa_platnosci"] == BASE + "/dostawa-i-platnosci"


def test_each_shop_signal_alone():
    base = BASE + "/"
    assert facts.shop_signals([("/cart", "Cart")], "", [], base) == ["cart_or_checkout_link"]
    assert facts.shop_signals([("/checkout/", "")], "", [], base) == ["cart_or_checkout_link"]
    assert facts.shop_signals([], '<form><button name="add-to-cart" value="5">Kup</button></form>', [], base) == [
        "add_to_cart"]
    assert facts.shop_signals([], "", ['{"@graph":[{"@type":"Product","offers":[{"lowPrice":"10"}]}]}'], base) == [
        "product_offer_with_price"]
    # Not shop signals: a /products page, a product without a price, a cart on another site.
    assert facts.shop_signals([("/products/pos", "POS"), ("https://other.example/cart", "")], "",
                              ['{"@type":"Product","offers":{"priceCurrency":"PLN"}}'], base) == []


def test_delivery_policy_link_must_look_like_a_policy_page():
    ok = [("/dostawa-i-platnosci", "Dostawa i płatności"), ("/koszty-wysylki", "Koszty wysyłki"),
          ("/info/shipping-and-payment", "Shipping"), ("/strona/12", "Formy płatności"),
          ("/sposoby-dostawy.html", "Więcej")]
    bad = [("/pl/odoo/integracje-gastronomia", "Integracje z platformami dostaw"),
           ("/pl/uslugi/bramki-platnosci", "Bramki płatności"),
           ("/blog/jak-obnizyc-koszty-dostawy-w-sklepie", "Jak obniżyć koszty dostawy w sklepie internetowym")]
    for href, text in ok:
        assert facts.looks_like_delivery_policy(BASE + href, text), href
        assert "dostawa_platnosci" in facts.classify_legal_links([(href, text)], BASE + "/")
    for href, text in bad:
        assert not facts.looks_like_delivery_policy(BASE + href, text), href
        assert "dostawa_platnosci" not in facts.classify_legal_links([(href, text)], BASE + "/")
