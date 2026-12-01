# Legal information and trust signals

Polish buyers check who is behind a website before they pay or call. Missing
company data or terms are both a conversion problem and, in many cases, a legal
one. Google's quality raters also look for clear "who runs this site"
information (E-E-A-T), so these checks help rankings indirectly.

**Not legal advice.** Report what is visible or missing, cite the rule as
"likely applies", and recommend that the client confirms with a lawyer.
The rules below were checked against consolidated statute texts on
2026-12-01; laws change, so re-check anything marked ⚠︎ before relying on it.

## 1. Company identification

| Business form | What should be visible on the website | Rule |
|---|---|---|
| sp. z o.o. | (1) firma, siedziba i adres; (2) sąd rejestrowy and KRS number; (3) NIP; (4) wysokość kapitału zakładowego, and if the company was set up with the online S24 template and contributions are not yet paid, a statement that they are unpaid; (5) the group-of-companies name (oznaczenie grupy spółek), if it belongs to one | KSH art. 206 §1 |
| S.A. | Same list, but item 4 is share capital **and paid-up capital** (kapitał zakładowy i kapitał wpłacony) | KSH art. 374 §1 |
| Other partnerships (sp.k., sp.j.) | Name, seat, address, registry court, KRS, NIP | KSH (check per form) ⚠︎ |
| Anyone providing services online, including sole traders (JDG) | Email address; for a person: name, surname, address; otherwise: name or firma, seat and address. Regulated professions (lawyers, doctors…) also: professional body, title, register number | Ustawa o świadczeniu usług drogą elektroniczną art. 5 ust. 2 and 5 |
| Any business making an offer | NIP in the offer | Prawo przedsiębiorców art. 20 ust. 3 |
| Shops selling to consumers at a distance | Identity and contact details before the contract | Ustawa o prawach konsumenta art. 12 |

KRS, NIP and REGON on a sole trader's site are not all required by the
e-services act itself, but NIP is required in offers, and all three raise trust.

**Checks** (`pl_page_facts.py` fields `identifiers`, `legal_links`):
- Is a KRS, NIP or REGON shown, and does it pass the checksum? An invalid NIP is a typo the client will want to fix fast.
- Is the data in the footer or on the contact page? A footer is best; it is on every page.
- Does the company name in the footer match the one in the JSON-LD `Organization` and on Google Business Profile? (See `pl-local-citations.md`.)
- Confirm the numbers in the official register: run the script with `--verify-krs` (it queries api-krs.ms.gov.pl, the Ministry of Justice's public API). Check that the register's name, address and share capital match the footer, and report mismatches as **high** (an outdated address or capital erodes trust and can break KSH art. 206). For sole traders use CEIDG (aplikacja.ceidg.gov.pl); for REGON, wyszukiwarkaregon.stat.gov.pl. Look up only the client's own numbers; do not query registers in bulk.
- Watch for invisible characters (U+2060 word joiner, soft hyphens) inside the numbers in the HTML: they stop people copying the number into a register search. The script removes them before matching; mention them as a low-priority fix when the raw HTML contains them.

## 2. Terms and privacy pages

Look for links (in the footer, the cart and the checkout) to:

- **Regulamin** (terms of service / shop terms): required for services provided electronically and expected for every shop.
- **Polityka prywatności** (privacy policy, RODO/GDPR information).
- **Polityka cookies** (can be part of the privacy policy).
- For shops: **Zwroty / Odstąpienie od umowy** (returns; consumers have 14 days to withdraw from a distance contract without giving a reason, ustawa o prawach konsumenta art. 27 ust. 1; 30 days for contracts made during an unsolicited home visit or an organised trip, art. 27 ust. 2), **Dostawa i płatności** (delivery and payment), **Reklamacje** (complaints).

Missing regulamin on a shop is **high** priority. A privacy policy that names a
different company than the footer is **high** too: it signals a copied
template.

Also check inside the regulamin:

- **Outdated EU ODR platform link.** The EU online dispute resolution platform
  (ec.europa.eu/consumers/odr) closed on 20 July 2025, and the duty to link to
  it was repealed. Terms that still refer to it are out of date (**medium**):
  replace the reference with the Polish options (rzecznik konsumentów, the
  Inspekcja Handlowa consumer courts, UOKiK). The script field
  `odr_platform_reference` finds it in HTML; for a PDF regulamin, read the PDF.
- **Date of the last update.** Terms not updated since before the Omnibus
  changes (1 January 2023) or the accessibility law (28 June 2025) are worth a
  legal review.
- **PDF only.** A regulamin available only as an untagged PDF is harder to read
  on mobile and for screen readers; recommend an HTML version (**medium**).

## 3. Omnibus: lowest price in the last 30 days

Since 1 January 2023 (ustawa o informowaniu o cenach towarów i usług,
**art. 4 ust. 2–5**), a shop that announces a price reduction must also show
the lowest price from the 30 days before the reduction. Typical wording:
"Najniższa cena z 30 dni przed obniżką: 129,00 zł".

- Product on sale for less than 30 days: show the lowest price since sales started (ust. 3).
- Perishable or short-shelf-life goods: show the price before the first reduction (ust. 4).
- The rule also covers advertising that states a reduced price (ust. 5), e.g. newsletters and banners.

**Checks:** on product and category pages with a sale price (crossed-out
price, "promocja", "-20%"), is the 30-day lowest price shown? The script field
`omnibus` reports the wording it found. Prices are often rendered by
JavaScript, so check a rendered page before reporting it missing.

## 4. Cookies and consent

- Non-essential cookies (analytics, advertising) need prior, informed consent.
  The rule is Prawo komunikacji elektronicznej art. 399 (Dz.U. 2024 poz. 1221,
  in force since 10 November 2024), which replaced Prawo telekomunikacyjne
  art. 173. Strictly necessary cookies (for transmitting a message, or for a
  service the user asked for) are exempt (art. 399 ust. 3).
- For Google Ads and GA4 in the EEA, **Consent Mode v2** must be implemented
  for measurement and remarketing to keep working. The script field `consent`
  reports the consent tool and whether `gtag('consent', …)` appears.
- **Checks:**
  - Is there a "Odrzuć wszystkie" (reject all) option on the first layer of the
    banner, as visible as "Akceptuj"? Read it from the consent tool's
    configuration (OneTrust: `BannerShowRejectAllButton`) or the rendered page.
    Missing reject-all is **high**: EU regulators treat it as making refusal
    harder than consent.
  - **Pre-ticked consent.** `consent.prechecked_consent_signals` lists checked
    checkboxes about marketing, newsletter or consent, and JavaScript flags such
    as `MARKETING_CONSENT_PRECHECKED: true`. Consent by a pre-ticked box is not
    valid (CJEU C-673/17 Planet49). Report it as **high, to confirm in the
    browser**, since a flag in code may not be what the user sees.
  - Do analytics or ad tags fire before consent? Use the browser's network log.

## 5. Accessibility

The Polish law implementing the European Accessibility Act (ustawa z dnia
26 kwietnia 2024 r. o zapewnianiu spełniania wymagań dostępności niektórych
produktów i usług przez podmioty gospodarcze, Dz.U. 2024 poz. 731) applies
from 28 June 2025. It covers "usługi handlu elektronicznego": consumer
services offered through websites or mobile apps with a view to concluding a
contract (art. 5 pkt 32), which includes online shops.

- **Exempt:** services offered by micro-enterprises (art. 4 pkt 1). A
  micro-enterprise (Prawo przedsiębiorców art. 7 ust. 1 pkt 1) had, in at
  least one of the last two financial years, fewer than 10 employees on
  average **and** net turnover or balance-sheet total of at most the PLN
  equivalent of EUR 2 million. Ask the client before flagging this as a duty.
- **Transition:** service contracts concluded before 28 June 2025 may continue
  until they expire, but no later than 28 June 2030 (art. 85). Documents and
  recorded media published before 28 June 2025, and archived content not
  updated since, are excluded (art. 86).
- Public bodies have separate duties and need a "deklaracja dostępności".

**Checks:** basic signals only (image alt texts, form labels, language
attribute `lang="pl"`, contrast problems visible on the page). For a real
audit, recommend a WCAG 2.1 AA review.

## 6. Trust signals Polish buyers look for

| Signal | Where it should be |
|---|---|
| Phone number in +48 format, real address, NIP | Header or footer, contact page |
| Opinions: Google reviews, Ceneo "Zaufane Opinie", Opineo, Trusted Shops | Footer badge, product pages |
| BLIK, Przelewy24, PayU, card logos | Footer, cart, product page near the price |
| InPost Paczkomat, delivery time and cost | Product page, cart, delivery page |
| "Darmowa dostawa od X zł", "Zwrot do 14/30 dni" | Top bar, product page |
| Polish customer service hours | Contact page |

Missing BLIK on a B2C shop is a conversion issue worth flagging: it is the most
used online payment method in Poland (Gemius "E-commerce w Polsce 2025": 78% of
online buyers; Tpay 2026 survey: favourite method for 59%).
