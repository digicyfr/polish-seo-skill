#!/usr/bin/env python3
"""Collect Polish-market SEO facts from one web page and print them as JSON.

Standard library only when run on its own; inside the seo-pl plugin it fetches
through the plugin's url_safety.py (SSRF and DNS-rebinding protection). Usage:
  pl_page_facts.py --url https://example.pl/ [--follow-legal]
  pl_page_facts.py --file page.html --base-url https://example.pl/

The script measures; it does not judge. Each field is evidence that the
seo-pl skill interprets using its reference files.
"""
import argparse
import ipaddress
import json
import re
import socket
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

USER_AGENT = "Mozilla/5.0 (compatible; seo-pl-audit/0.1)"
MAX_BYTES = 5_000_000
TIMEOUT = 20

# ---------------------------------------------------------------- fetching

def _host_is_public(host):
    """Refuse loopback, private and link-local targets (basic SSRF guard)."""
    try:
        infos = socket.getaddrinfo(host, None)
    except socket.gaierror:
        return False
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            return False
    return True


class _SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urllib.parse.urlparse(newurl)
        if parsed.scheme not in ("http", "https") or not _host_is_public(parsed.hostname or ""):
            raise urllib.error.URLError(f"refused redirect to {newurl}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _macos_keychain_bundle():
    """Export macOS system root certificates to a cached PEM file. Needed because
    /etc/ssl/cert.pem on macOS lacks newer roots such as Certum Trusted Root CA,
    which many Polish sites use."""
    import os
    import subprocess
    import time
    path = os.path.expanduser("~/.cache/seo-pl/macos-roots.pem")
    if os.path.exists(path) and time.time() - os.path.getmtime(path) < 30 * 86400:
        return path
    try:
        pem = subprocess.run(["security", "find-certificate", "-a", "-p",
                              "/System/Library/Keychains/SystemRootCertificates.keychain"],
                             capture_output=True, text=True, timeout=20, check=True).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    if "BEGIN CERTIFICATE" not in pem:
        return None
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(pem)
    return path


def _ssl_context():
    """Verified TLS that also works on python.org builds for macOS, which ship
    without CA certificates. Certificate checks are never switched off."""
    import os
    import ssl
    ctx = ssl.create_default_context()
    try:
        import certifi
        ctx.load_verify_locations(cafile=certifi.where())
    except ImportError:
        pass
    for path in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt"):
        if os.path.exists(path):
            ctx.load_verify_locations(cafile=path)
    if sys.platform == "darwin":
        bundle = _macos_keychain_bundle()
        if bundle:
            ctx.load_verify_locations(cafile=bundle)
    return ctx


try:  # the full plugin ships url_safety.py next to this script
    import url_safety as _url_safety  # type: ignore
except Exception:  # standalone copy: fall back to the built-in guard below
    _url_safety = None


def _fetch_with_url_safety(url):
    headers = {"User-Agent": USER_AGENT, "Accept-Language": "pl-PL,pl;q=0.9"}
    resp = _url_safety.safe_requests_get(url, timeout=TIMEOUT, public_only=True, headers=headers, stream=True)
    try:
        resp.raise_for_status()
        raw, too_large = _url_safety.read_bounded(resp, MAX_BYTES)
        text = _url_safety.decode_body(raw, resp.headers.get("Content-Type", ""))
        cookies = resp.raw.headers.getlist("Set-Cookie") if hasattr(resp.raw.headers, "getlist") else []
        info = {"final_url": resp.url, "status": resp.status_code,
                "content_type": resp.headers.get("Content-Type"), "truncated": too_large,
                "server": resp.headers.get("Server"), "x_powered_by": resp.headers.get("X-Powered-By"),
                "set_cookie_names": sorted({c.split("=", 1)[0].strip() for c in cookies})}
    finally:
        resp.close()
    return text, info


def fetch(url):
    if _url_safety is not None:
        return _fetch_with_url_safety(url)
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError("only http and https URLs are supported")
    if not _host_is_public(parsed.hostname or ""):
        raise ValueError(f"refused non-public host: {parsed.hostname}")
    opener = urllib.request.build_opener(_SafeRedirect, urllib.request.HTTPSHandler(context=_ssl_context()))
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept-Language": "pl-PL,pl;q=0.9"})
    with opener.open(req, timeout=TIMEOUT) as resp:
        raw = resp.read(MAX_BYTES + 1)
        charset = resp.headers.get_content_charset() or "utf-8"
        info = {"final_url": resp.geturl(), "status": resp.status,
                "content_type": resp.headers.get("Content-Type"), "truncated": len(raw) > MAX_BYTES,
                "server": resp.headers.get("Server"), "x_powered_by": resp.headers.get("X-Powered-By"),
                "set_cookie_names": sorted({c.split("=", 1)[0].strip() for c in resp.headers.get_all("Set-Cookie") or []})}
    return raw[:MAX_BYTES].decode(charset, errors="replace"), info

# ---------------------------------------------------------------- parsing

class _PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.html_lang = None
        self.title = ""
        self.metas = {}
        self.links = []          # (rel, href, hreflang)
        self.anchors = []        # (href, text)
        self.h1 = []
        self.jsonld = []
        self.images = 0
        self.images_no_alt = 0
        self.checked_boxes = []
        self.text_parts = []
        self._stack = []
        self._a = None
        self._h1 = None
        self._script_type = None
        self._script_buf = []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.html_lang = a.get("lang") or None
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or a.get("http-equiv") or "").lower()
            if key:
                self.metas.setdefault(key, a.get("content", ""))
        elif tag == "link":
            self.links.append((a.get("rel", "").lower(), a.get("href", ""), a.get("hreflang")))
        elif tag == "a":
            self._a = [a.get("href", ""), []]
        elif tag == "h1":
            self._h1 = []
        elif tag == "img":
            self.images += 1
            if not a.get("alt", "").strip():
                self.images_no_alt += 1
        elif tag == "input" and a.get("type", "").lower() == "checkbox" and "checked" in a:
            self.checked_boxes.append(" ".join(a.get(k, "") for k in ("name", "id", "value", "class")).strip())
        elif tag == "script":
            self._script_type = a.get("type", "").lower()
            self._script_buf = []
        if tag not in ("meta", "link", "img", "br", "hr", "input"):
            self._stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "a" and self._a is not None:
            self.anchors.append((self._a[0], " ".join("".join(self._a[1]).split())))
            self._a = None
        elif tag == "h1" and self._h1 is not None:
            self.h1.append(" ".join("".join(self._h1).split()))
            self._h1 = None
        elif tag == "script":
            if self._script_type == "application/ld+json":
                self.jsonld.append("".join(self._script_buf))
            self._script_type = None
        if self._stack and self._stack[-1] == tag:
            self._stack.pop()
        elif tag in self._stack:
            while self._stack and self._stack.pop() != tag:
                pass

    def handle_data(self, data):
        top = self._stack[-1] if self._stack else ""
        if top == "title":
            self.title += data
            return
        if top == "script":
            self._script_buf.append(data)
            return
        if top in ("style", "noscript", "template"):
            return
        self.text_parts.append(data)
        if self._a is not None:
            self._a[1].append(data)
        if self._h1 is not None:
            self._h1.append(data)

# ---------------------------------------------------------------- identifiers

def _digits(s):
    return re.sub(r"\D", "", s)


# Invisible characters some sites put inside or before numbers (seen on
# znanylekarz.pl: U+2060 before NIP/KRS/REGON). They break every regex below.
_INVISIBLE = re.compile("[­​-‏⁠-⁤﻿]")
_SPACES = re.compile("[   ]")


def clean(s):
    return _SPACES.sub(" ", _INVISIBLE.sub("", s))


def valid_nip(n):
    if len(n) != 10:
        return False
    w = [6, 5, 7, 2, 3, 4, 5, 6, 7]
    c = sum(int(n[i]) * w[i] for i in range(9)) % 11
    return c != 10 and c == int(n[9])


def valid_regon(n):
    if len(n) == 9:
        w = [8, 9, 2, 3, 4, 5, 6, 7]
    elif len(n) == 14:
        w = [2, 4, 8, 5, 0, 9, 7, 3, 6, 1, 2, 4, 8]
    else:
        return False
    c = sum(int(n[i]) * w[i] for i in range(len(w))) % 11
    return (0 if c == 10 else c) == int(n[-1])


ID_PATTERNS = {
    "NIP": re.compile(r"\bNIP\s*(?:PL)?\s*[:.\-]?\s*((?:PL)?\s*\d{3}[\s\-]?\d{2,3}[\s\-]?\d{2}[\s\-]?\d{2,3})", re.I),
    "REGON": re.compile(r"\bREGON\s*[:.\-]?\s*(\d{9}(?:\d{5})?)", re.I),
    "KRS": re.compile(r"\bKRS\s*(?:nr|numer)?\s*[:.\-]?\s*(\d{10})", re.I),
}


def find_identifiers(text):
    out = []
    seen = set()
    for kind, pat in ID_PATTERNS.items():
        for m in pat.finditer(text):
            num = _digits(m.group(1))
            if (kind, num) in seen:
                continue
            seen.add((kind, num))
            if kind == "NIP":
                ok = valid_nip(num)
            elif kind == "REGON":
                ok = valid_regon(num)
            else:
                ok = len(num) == 10  # KRS has no checksum
            out.append({"type": kind, "value": num, "checksum_ok": ok})
    return out


def find_capital(text):
    m = re.search(r"kapita[łl]\w*(?:\s+zak[łl]adow\w*)?[^0-9]{0,40}?(\d[\d .,]*\s*(?:zł|PLN|złotych))", text, re.I)
    return m.group(1).strip() if m else None


PHONE_RE = re.compile(
    r"(?<![\d\-])(?:"
    r"(?:\+48|0048)[\s\-]?\d{3}[\s\-]?\d{3}[\s\-]?\d{3}"          # +48 600 123 456 / +48 123456789
    r"|(?:\+48|0048)[\s\-]?\(?\d{2}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}"  # +48 12 345 67 89
    r"|\d{3}[\s\-]\d{3}[\s\-]\d{3}"                                 # 600 123 456
    r"|\(?\d{2}\)?[\s\-]\d{3}[\s\-]\d{2}[\s\-]\d{2}"                # (12) 345 67 89
    r")(?![\d\-])")


def find_phones(text):
    # Drop text that carries company identifiers so NIP/REGON/KRS digits are not read as phones.
    masked = text
    for pat in ID_PATTERNS.values():
        masked = pat.sub(" ", masked)
    return sorted({" ".join(m.group(0).split()) for m in PHONE_RE.finditer(masked)})[:10]


def verify_krs(krs):
    """Look up a KRS number in the official register API (api-krs.ms.gov.pl)."""
    for rejestr in ("P", "S"):
        url = f"https://api-krs.ms.gov.pl/api/krs/OdpisAktualny/{krs}?rejestr={rejestr}&format=json"
        try:
            body, _ = fetch(url)
            d = json.loads(body)["odpis"]["dane"]["dzial1"]
        except (OSError, ValueError, KeyError, urllib.error.URLError):
            continue
        dp, adr = d.get("danePodmiotu", {}), d.get("siedzibaIAdres", {}).get("adres", {})
        cap = d.get("kapital", {}).get("wysokoscKapitaluZakladowego", {})
        parts = [str(adr.get(k) or "") for k in ("ulica", "nrDomu", "nrLokalu", "kodPocztowy", "miejscowosc")]
        address = " ".join(" ".join(parts).split()) or None
        return {"krs": krs, "found": True, "rejestr": rejestr, "name": dp.get("nazwa"),
                "legal_form": dp.get("formaPrawna"), "nip": dp.get("identyfikatory", {}).get("nip"),
                "regon": dp.get("identyfikatory", {}).get("regon"), "address": address,
                "share_capital": f"{cap.get('wartosc')} {cap.get('waluta')}" if cap else None}
    return {"krs": krs, "found": False}


def _base_domain(host):
    host = (host or "").lower()
    return host[4:] if host.startswith("www.") else host

# ---------------------------------------------------------------- signals

LEGAL_LINKS = {
    "regulamin": r"regulamin|terms",
    "polityka_prywatnosci": r"prywatno|privacy|rodo",
    "cookies": r"cookie|ciasteczk",
    "zwroty_odstapienie": r"zwrot|odst[aą]pieni",
    "dostawa_platnosci": r"dostaw|wysy[łl]k|p[łl]atno|shipping|delivery|payment",
    "reklamacje": r"reklamac",
    "kontakt": r"kontakt|contact",
    "deklaracja_dostepnosci": r"dost[eę]pno[sś]",
}

PAYMENTS = {"BLIK": r"\bblik\b", "Przelewy24": r"przelewy24|\bp24\b", "PayU": r"\bpayu\b", "Tpay": r"\btpay\b",
            "PayPo": r"\bpaypo\b", "karta (Visa/Mastercard)": r"\bvisa\b|mastercard", "Paynow": r"\bpaynow\b", "Google Pay": r"google ?pay", "Apple Pay": r"apple ?pay",
            "PayPal": r"paypal", "raty": r"\braty\b|na raty"}
DELIVERY = {"InPost/Paczkomat": r"inpost|paczkomat", "DPD": r"\bdpd\b", "DHL": r"\bdhl\b", "GLS": r"\bgls\b",
            "Poczta Polska": r"poczta polska|pocztex", "ORLEN Paczka": r"orlen ?paczka", "odbiór osobisty": r"odbi[oó]r osobisty"}
CONSENT_TOOLS = {"Cookiebot": r"cookiebot", "CookieYes": r"cookieyes|cookie-law-info", "Complianz": r"complianz",
                 "OneTrust": r"onetrust|optanon", "Usercentrics": r"usercentrics", "iubenda": r"iubenda",
                 "CookieHub": r"cookiehub", "Cookie Notice": r"cookie-notice", "Klaro": r"\bklaro\b",
                 "Borlabs": r"borlabs", "consentmanager": r"consentmanager"}
REVIEW_BADGES = {"Ceneo Zaufane Opinie": r"ceneo", "Opineo": r"opineo", "Trusted Shops": r"trustedshops|trusted shops",
                 "TrustMate": r"trustmate", "Google Customer Reviews": r"merchantwidget|customer_reviews|surveyoptin",
                 "Google reviews widget": r"elfsight|trustindex"}
# Signatures verified on live stores, 2026-12 (Shoper, IdoSell); Sky-Shop from Wappalyzer fingerprints.
PLATFORMS = {"WooCommerce": r"wp-content/plugins/woocommerce|woocommerce-(?:page|cart|checkout)|wc-block",
             "WordPress": r"wp-content|wp-includes",
             "Shoper": r"server: dcsaas|x-powered-by: dcsaas|shoper\.cloud/api|\.shoparena\.pl|/skins/user/rwd_shoper"
                       r"|/skins/shoper_|/environment/cache/images/productgfx_|/libraries/images/1px\.gif|shoper-foot",
             "IdoSell": r"\bapp_shop\b|\biai_ajax\b|idosell\.com/checkup|idosell_shop_|idosell_logo"
                        r"|/ajax/getcookieconsent\.php|/gfx/pol/",
             "PrestaShop": r"prestashop", "Shopify": r"cdn\.shopify\.com|shopify\.theme",
             "Sky-Shop": r"content=\"sky-shop\"|skyshop-container", "Magento": r"mage/cookies|magento",
             "Wix": r"wix\.com|wixstatic", "Shoplo": r"shoplo"}

PL_LETTERS = set("ąćęłńóśźżĄĆĘŁŃÓŚŹŻ")


def _hits(patterns, haystack):
    return sorted(k for k, p in patterns.items() if re.search(p, haystack, re.I))


# "dostaw" and "płatno" also appear in service pages ("integracje z platformami
# dostaw", "bramki płatności"). A delivery/payment policy link has an anchor or a
# last path segment made only of policy words, such as "Dostawa i płatności",
# /koszty-wysylki or /shipping-and-payment.
POLICY_KEY_WORDS = {"dostawa", "dostawy", "dostawie", "dostaw", "wysylka", "wysylki", "wysylce", "platnosci",
                    "platnosc", "platnosciach", "shipping", "delivery", "payment", "payments"}
POLICY_WORDS = POLICY_KEY_WORDS | {"i", "oraz", "and", "formy", "forma", "sposoby", "sposob", "metody", "koszty",
                                   "koszt", "czas", "zasady", "informacje", "o", "info", "methods", "costs",
                                   "policy", "polityka", "zamowienia", "realizacja", "terminy"}


def _fold(s):
    s = s.replace("ł", "l").replace("Ł", "L")
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()


def _policy_words(text):
    words = [w for w in re.split(r"[^a-z0-9]+", _fold(text)) if w]
    return bool(words) and len(words) <= 6 and set(words) <= POLICY_WORDS and bool(set(words) & POLICY_KEY_WORDS)


def looks_like_delivery_policy(url, text):
    """True for a link to a delivery/payment policy page, not a page that only mentions delivery."""
    segments = [seg for seg in urllib.parse.unquote(urllib.parse.urlparse(url).path).split("/") if seg]
    last = re.sub(r"\.(?:html?|php|aspx?)$", "", segments[-1]) if segments else ""
    return _policy_words(last) or _policy_words(text or "")


def classify_legal_links(anchors, base):
    found = {}
    host = urllib.parse.urlparse(base).hostname
    for href, text in anchors:
        if not href or href.startswith(("mailto:", "tel:", "javascript:", "#")):
            continue
        absu = urllib.parse.urljoin(base, href)
        hay = (urllib.parse.unquote(absu) + " " + text).lower()
        for key, pat in LEGAL_LINKS.items():
            if key not in found and re.search(pat, hay) and urllib.parse.urlparse(absu).hostname == host:
                if key == "dostawa_platnosci" and not looks_like_delivery_policy(absu, text):
                    continue
                found[key] = {"url": absu, "text": text[:80]}
    return found


CART_PATH_RE = re.compile(r"/(?:koszyk|cart|basket|checkout|kasa)(?:[/?#.]|$)", re.I)
ADD_TO_CART_RE = re.compile(r"add[-_ ]to[-_ ]cart|addtocart|dodaj do koszyka|do koszyka|add_to_basket"
                            r"|name=[\"']add-to-cart[\"']", re.I)
PRICE_KEYS = ("price", "lowPrice", "highPrice")


def _offer_has_price(offers):
    for o in offers if isinstance(offers, list) else [offers]:
        if isinstance(o, dict):
            if any(str(o.get(k) or "").strip() for k in PRICE_KEYS):
                return True
            spec = o.get("priceSpecification")
            if isinstance(spec, (dict, list)) and _offer_has_price(spec):
                return True
    return False


def _product_offer_with_price(blocks):
    def walk(node):
        if isinstance(node, dict):
            t = node.get("@type")
            types = t if isinstance(t, list) else [t]
            if any(x in ("Product", "ProductGroup") for x in types if isinstance(x, str)) \
                    and _offer_has_price(node.get("offers")):
                return True
            return any(walk(v) for v in node.values())
        if isinstance(node, list):
            return any(walk(v) for v in node)
        return False

    for b in blocks:
        try:
            if walk(json.loads(b)):
                return True
        except json.JSONDecodeError:
            continue
    return False


def shop_signals(anchors, html, jsonld_blocks, base):
    """Signals that the site really sells online: a cart or checkout, an add-to-cart
    control, or Product markup with a priced offer. A /products URL or a mention of
    BLIK alone does not make a B2B or agency site a shop."""
    signals = []
    host = urllib.parse.urlparse(base).hostname
    for href, _ in anchors:
        absu = urllib.parse.urljoin(base, href or "")
        if urllib.parse.urlparse(absu).hostname == host and CART_PATH_RE.search(urllib.parse.urlparse(absu).path):
            signals.append("cart_or_checkout_link")
            break
    if ADD_TO_CART_RE.search(html):
        signals.append("add_to_cart")
    if _product_offer_with_price(jsonld_blocks):
        signals.append("product_offer_with_price")
    return signals


def slug_issues(url):
    path = urllib.parse.unquote(urllib.parse.urlparse(url).path)
    issues = []
    if any(ch in PL_LETTERS for ch in path):
        issues.append("polish_diacritics_in_url")
    elif any(ord(ch) > 127 for ch in path):
        issues.append("non_ascii_in_url")
    if path != path.lower():
        issues.append("uppercase_in_url")
    if "_" in path:
        issues.append("underscore_in_url")
    if "--" in path:
        issues.append("double_hyphen_in_url")
    if len(path) > 115:
        issues.append("long_path")
    return {"path": path, "issues": issues}


def jsonld_summary(blocks):
    types, currencies, countries, errors = set(), set(), set(), []

    def walk(node):
        if isinstance(node, dict):
            t = node.get("@type")
            for x in (t if isinstance(t, list) else [t]):
                if isinstance(x, str):
                    types.add(x)
            if isinstance(node.get("priceCurrency"), str):
                currencies.add(node["priceCurrency"])
            if isinstance(node.get("addressCountry"), (str, dict)):
                c = node["addressCountry"]
                countries.add(c if isinstance(c, str) else str(c.get("name")))
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    for i, b in enumerate(blocks):
        try:
            walk(json.loads(b))
        except json.JSONDecodeError as e:
            errors.append(f"block {i}: {e.msg} at line {e.lineno}")
    return {"blocks": len(blocks), "types": sorted(types), "priceCurrency": sorted(currencies),
            "addressCountry": sorted(countries), "parse_errors": errors}


PARKED_RE = re.compile(r"sprzeda[żz]y domeny|domena (?:jest )?na sprzeda[żz]|domain (?:is )?for sale|buy this domain"
                       r"|domena zaparkowana|parked (?:free|domain)", re.I)
ODR_RE = re.compile(r"ec\.europa\.eu/consumers/odr|platform[aęy] (?:internetow\w+ )?ODR|\bODR platform", re.I)
PRECHECK_JS_RE = re.compile(r"PRECHECKED['\"]?\s*[:=]\s*true", re.I)
CONSENT_WORDS = re.compile(r"zgod|newsletter|marketing|consent|rodo|regulamin|terms|privacy|prywat", re.I)


def analyse(html, base_url, headers=None):
    html = clean(html)
    p = _PageParser()
    p.feed(html)
    text = " ".join(" ".join(p.text_parts).split())
    letters = [ch for ch in text if ch.isalpha()]
    pl_ratio = round(sum(ch in PL_LETTERS for ch in letters) / len(letters), 4) if letters else 0.0
    canon = [h for rel, h, _ in p.links if "canonical" in rel.split()]
    hreflang = [{"hreflang": hl, "href": h} for rel, h, hl in p.links if "alternate" in rel.split() and hl]
    tel_links = [h for h, _ in p.anchors if h.lower().startswith("tel:")]
    phones = find_phones(text)
    postcodes = sorted(set(re.findall(r"(?<![\d\-])\d{2}-\d{3}(?![\d\-])", text)))[:10]
    prechecked = [b for b in p.checked_boxes if CONSENT_WORDS.search(b)] + \
                 [m.group(0) for m in PRECHECK_JS_RE.finditer(html)]
    omnibus = [m.group(0) for m in re.finditer(r"najni[żz]sz[a-z]* cen[a-z]*[^.]{0,80}", text, re.I)][:3]
    sale_signals = bool(re.search(r"promocj|wyprzeda|rabat|-\d{1,2}\s?%|<del|<s>|old-price|price--old|regular-price", html, re.I))
    raw_lower = html.lower()
    header_text = " ".join(f"{k.replace('_', '-')}: {v}" for k, v in (headers or {}).items() if isinstance(v, str)).lower()
    site_host = (urllib.parse.urlparse(base_url).hostname or "").lower()
    notes = []
    if len(text) < 500:
        notes.append("very little visible text: page may be rendered by JavaScript; rerun with --file on browser-rendered HTML")
    if p.html_lang and not p.html_lang.lower().startswith("pl"):
        notes.append(f"html lang is '{p.html_lang}', not Polish")
    if letters and len(letters) > 2000 and pl_ratio < 0.005:
        notes.append("almost no Polish diacritics in a long text: content may be written without ą/ę/ł etc., or not in Polish")
    if PARKED_RE.search(p.title) or PARKED_RE.search(text[:3000]):
        notes.append("page looks like a parked or for-sale domain: do not audit it as a working site")
    try:  # city-name cases ("w Kraków" -> "w Krakowie"); needs data/pl-cities.json
        import pl_site_checks as _sc
        _pats = _sc._build_city_patterns(_sc.load_cities())
        city_cases = []
        for field, value in [("title", p.title), ("meta_description", p.metas.get("description") or "")] + \
                [("h1", h) for h in p.h1] + [("text", text)]:
            for issue in _sc.city_case_issues(" ".join(value.split()), _pats):
                if not any(c["found"] == issue["found"] and c["field"] == field for c in city_cases):
                    city_cases.append({"field": field, **issue})
    except (ImportError, OSError, ValueError):
        city_cases = None
    return {
        "url": base_url,
        "html_lang": p.html_lang,
        "city_cases": city_cases,
        "title": " ".join(p.title.split()),
        "meta_description": p.metas.get("description"),
        "meta_robots": p.metas.get("robots"),
        "canonical": canon,
        "hreflang": hreflang,
        "h1": p.h1,
        "slug": slug_issues(base_url),
        "text_chars": len(text),
        "polish_letter_ratio": pl_ratio,
        "images": {"total": p.images, "missing_alt": p.images_no_alt},
        "jsonld": jsonld_summary(p.jsonld),
        "identifiers": find_identifiers(text),
        "share_capital": find_capital(text),
        "phones": phones,
        "tel_links": tel_links[:5],
        "tel_links_without_+48": [t for t in tel_links if "+48" not in t and "0048" not in t][:5],
        "postcodes": postcodes,
        "legal_links": classify_legal_links(p.anchors, base_url),
        "payments": _hits(PAYMENTS, text + " " + raw_lower),
        "delivery": _hits(DELIVERY, text + " " + raw_lower),
        "omnibus": {"sale_signals": sale_signals, "lowest_price_wording": omnibus},
        "consent": {"tools": _hits(CONSENT_TOOLS, raw_lower),
                    "gtag_consent_call": bool(re.search(r"gtag\(\s*['\"]consent['\"]", html)),
                    "consent_default_found": bool(re.search(r"['\"]consent['\"]\s*,\s*['\"]default['\"]", html)),
                    "prechecked_consent_signals": prechecked[:5]},
        # The EU ODR platform closed on 20 July 2025; links to it are outdated.
        "odr_platform_reference": [m.group(0) for m in ODR_RE.finditer(html)][:3],
        # A review platform's own site is not "showing a badge" (e.g. ceneo.pl itself).
        "review_badges": [b for b in _hits(REVIEW_BADGES, raw_lower)
                          if b.split()[0].lower().replace(" ", "") not in site_host],
        "platform_signals": _hits(PLATFORMS, raw_lower + " " + header_text),
        "shop_signals": shop_signals(p.anchors, html, p.jsonld, base_url),
        "generator": p.metas.get("generator"),
        "notes": notes,
    }



def _utf8_stdio():
    """Polish text must print on Windows consoles too, whose default code page cannot encode it."""
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass

def main():
    _utf8_stdio()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--url")
    src.add_argument("--file", help="HTML file, e.g. saved from a browser after JavaScript rendering")
    ap.add_argument("--base-url", help="the page's URL when using --file")
    ap.add_argument("--follow-legal", action="store_true",
                    help="also fetch kontakt, regulamin and privacy pages (same host) and collect identifiers there")
    ap.add_argument("--verify-krs", action="store_true",
                    help="look up each KRS number found in the official register (api-krs.ms.gov.pl) and compare")
    args = ap.parse_args()

    try:
        if args.url:
            html, info = fetch(args.url)
            base = info["final_url"]
        else:
            with open(args.file, encoding="utf-8", errors="replace") as f:
                html = f.read()
            base = args.base_url or "https://example.invalid/"
            info = {"source_file": args.file}
    except (OSError, ValueError, urllib.error.URLError) as e:
        print(json.dumps({"error": str(e), "url": args.url or args.file}, ensure_ascii=False, indent=2))
        return 1

    result = {"fetch": info, **analyse(html, base, info)}

    if args.url and _base_domain(urllib.parse.urlparse(args.url).hostname) != _base_domain(urllib.parse.urlparse(base).hostname):
        result["redirected_offsite"] = {"requested": args.url, "final": base}
        result["notes"].insert(0, f"the URL redirected to another domain ({urllib.parse.urlparse(base).hostname}); "
                                  "every fact below describes that site, not the requested one")
        args.follow_legal = False  # legal pages of the other site would be misattributed

    if args.follow_legal and args.url:
        extra = {}
        for key in ("kontakt", "regulamin", "polityka_prywatnosci"):
            link = result["legal_links"].get(key)
            if not link:
                continue
            try:
                sub_html, _ = fetch(link["url"])
                sub = analyse(sub_html, link["url"])
                extra[key] = {"url": link["url"], "identifiers": sub["identifiers"],
                              "share_capital": sub["share_capital"], "phones": sub["phones"],
                              "postcodes": sub["postcodes"]}
            except (OSError, ValueError, urllib.error.URLError) as e:
                extra[key] = {"url": link["url"], "error": str(e)}
        result["legal_pages"] = extra

    if args.verify_krs and "redirected_offsite" not in result:
        found = [i for i in result["identifiers"] if i["type"] == "KRS"]
        for page in result.get("legal_pages", {}).values():
            found += [i for i in page.get("identifiers", []) if i["type"] == "KRS"]
        site_ids = {i["type"]: i["value"] for i in result["identifiers"]}
        for page in result.get("legal_pages", {}).values():
            for i in page.get("identifiers", []):
                site_ids.setdefault(i["type"], i["value"])
        checks = []
        for krs in sorted({i["value"] for i in found})[:3]:
            reg = verify_krs(krs)
            if reg.get("found"):
                reg["nip_matches_site"] = site_ids.get("NIP") == reg.get("nip") if "NIP" in site_ids else None
                reg["regon_matches_site"] = (reg.get("regon") or "").startswith(site_ids["REGON"]) if "REGON" in site_ids else None
            checks.append(reg)
        result["krs_register"] = checks

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
