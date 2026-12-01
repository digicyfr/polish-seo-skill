<p align="center">
  <img src="assets/hero.svg" width="1200" alt="Polish SEO Skill for Claude: audits what generic SEO tools miss on .pl sites, such as grammar, company data, Omnibus prices, BLIK and local directories" />
</p>

<h1 align="center">Polish SEO Skill for Claude</h1>

<p align="center">
  <strong>SEO audits for the Polish market, with reports in Polish.</strong><br />
  Grammar and city cases · KRS / NIP / REGON · Omnibus · RODO cookies · BLIK · Allegro & Ceneo · local directories
</p>

<p align="center">
  <a href="https://claude.com/product/claude-code"><img src="https://img.shields.io/badge/Claude%20Code-Plugin-blue" alt="Claude Code plugin" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/Made%20for-Poland%20%F0%9F%87%B5%F0%9F%87%B1-dc143c" alt="Made for Poland" />
  <img src="https://img.shields.io/badge/evals-31%2F31%20passing-brightgreen" alt="Evals: 31 of 31 passing" />
  <img src="https://img.shields.io/badge/python-3.9%2B%20stdlib-3776ab" alt="Python 3.9+, standard library only" />
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#what-it-checks">What it checks</a> ·
  <a href="#tested">Tested</a> ·
  <a href="#po-polsku">Po polsku</a>
</p>

---

## Why this exists

Most SEO tools judge a Polish website by US habits. They look for Yelp instead of Panorama Firm and Amazon instead of Allegro. They also treat keywords as fixed strings, although Polish nouns change form across seven cases.

**seo-pl** is a [Claude](https://claude.com/product/claude-code) skill that adds the Polish layer. It focuses on the checks that change rankings, trust and conversion in Poland. Run it on its own, or next to a general SEO skill such as [claude-seo](https://github.com/AgriciDaniel/claude-seo).

| A generic SEO audit says | seo-pl says |
|---|---|
| "fryzjer Kraków" and "fryzjer w Krakowie" are two keywords | One topic, one page; use the locative form **w Krakowie** in the H1 |
| Footer looks fine | **NIP fails its checksum**; sp. z o.o. footer lacks KRS, registry court and share capital (KSH art. 206) |
| Sale price detected | Missing the **Omnibus 30-day lowest price** (art. 4 ust. 2 of the price act) |
| Payments: card, PayPal | **No BLIK**, the most used online payment method in Poland |
| Cookie banner present | **No "Odrzuć wszystkie"** button; **pre-ticked** newsletter consent; GA4 fires without Consent Mode v2 |
| Terms page linked | Terms still point to the **EU ODR platform, closed on 20 July 2025** |
| `priceCurrency` set | `"zł"` is invalid in schema: use **`"PLN"`** |

## How it works

<p align="center">
  <img src="assets/how-it-works.svg" width="1200" alt="Four steps: collect facts with a script, verify company data in the official KRS register, apply Polish-market checks from verified references, and write a prioritised report in Polish" />
</p>

1. **Collect facts with code, not guesses.** `pl_page_facts.py` reads each page and returns JSON. It covers NIP/REGON/KRS with checksum validation, legal page links, prices and Omnibus wording, consent tools, pre-ticked boxes, payment and delivery methods, the shop platform (WooCommerce, Shoper, IdoSell, PrestaShop, Shopify), and structured data.
2. **Verify.** `--verify-krs` looks up the company in the Ministry of Justice's public KRS API and compares it with the footer. Parked domains and redirects to another site are flagged before anything else, so another company's data is never reported as the client's.
3. **Apply Polish-market checks.** Six reference files cover grammar, law, local SEO, e-commerce, data sources and formats. The legal points were checked against consolidated statute texts.
4. **Write the report.** It's in Polish by default, ranked Krytyczne → Niskie. It has quick wins with a way to measure each one, ready-to-paste fixes (titles, H1s, footer, JSON-LD), and a *Do potwierdzenia* list for anything that couldn't be verified.

## Commands

| Command | What it does |
|---|---|
| `audit <url>` | Full Polish-market audit: everything below, in one report |
| `page <url>` | One page: language, URL slug, Polish keyword forms, legal and trust signals |
| `local <url>` | Local SEO: name, address and phone in Polish formats, Google Business Profile, Polish directories, city-name cases |
| `ecommerce <url>` | Shop: platform pitfalls, Omnibus prices, delivery and payment trust, Allegro and Ceneo |
| `legal <url>` | Company data (KSH 206/374), regulamin, privacy, cookies, ODR, accessibility law |
| `keywords <list>` | Group Polish keyword variants by base form and map them to pages |
| `content <url or topic>` | Polish content quality and briefs: intent words, E-E-A-T signals Polish readers trust |

You don't have to type a command. Ask naturally, for example *"audyt SEO sklepu kwiaciarnia.pl"*, *"check the company data on this .pl site"* or *"group these GSC keywords for a Kraków client"*, and Claude loads the skill.

## What it checks

<table>
<tr>
<td width="50%" valign="top">

**🇵🇱 Language and keywords**
- Grouping across 7 grammatical cases (*buty damskie / butów damskich*)
- City cases: *w Krakowie*, *we Wrocławiu*, *w Bielsku-Białej*
- Polish letters in URLs (`/kwiaty-na-slub/`, not `/kwiaty-na-ślub/`)
- Polish intent words: *jak, ile kosztuje, opinie, z dostawą*

**⚖️ Legal and trust**
- KRS, NIP, REGON with checksums and an official register lookup
- KSH art. 206/374 footer data, regulamin, returns (14 days)
- Omnibus 30-day lowest price, including the perishable-goods rule
- Cookies (PKE art. 399), reject-all, pre-ticked consent, Consent Mode v2
- The closed EU ODR platform, and the accessibility law (EAA, from 28.06.2025)

</td>
<td width="50%" valign="top">

**📍 Local SEO**
- Google Business Profile, Bing Places, Apple Business Connect
- Panorama Firm, pkt.pl, Aleo, Biznes Finder, ZnanyLekarz, Booksy…
- Name, address and phone in Polish formats: `ul.`, `00-000`, `+48`
- Location pages that aren't just the same text with another city name

**🛒 E-commerce**
- Allegro and Ceneo competition, Ceneo feeds, Merchant Center in PLN
- BLIK, Przelewy24, PayU, InPost Paczkomat
- Platform pitfalls: WooCommerce, Shoper, IdoSell, PrestaShop, Shopify
- Polish seasonal calendar: Dzień Kobiet, Komunia, Wszystkich Świętych…

</td>
</tr>
</table>

## Install

### Option 1: Claude Code plugin (recommended)

In Claude Code, run:

```
/plugin marketplace add digicyfr/polish-seo-skill
/plugin install seo-pl@digicyfr-polish-seo
```

### Option 2: Install script (macOS / Linux)

```bash
git clone https://github.com/digicyfr/polish-seo-skill.git
cd polish-seo-skill
./install.sh
```

This copies the skill to `~/.claude/skills/seo-pl/`. Run it again after `git pull` to update.

### Option 3: Manual

Copy `skills/seo-pl/` into `~/.claude/skills/` (personal) or `.claude/skills/` in a project.

### Requirements

- Python 3.9 or newer. The scripts use only the standard library.
- Optional: install spaCy for more accurate keyword grouping, including two-word city names:
  ```bash
  pip install spacy && python -m spacy download pl_core_news_sm
  ```

## Example output

From a test audit of a staging flower shop with planted problems (excerpt):

```markdown
### Wysokie
- **NIP w stopce nie przechodzi kontroli sumy kontrolnej.** „NIP: 123-456-78-90”,
  skrypt zwraca checksum_ok: false. Rozwiązanie: wpisać prawdziwy NIP spółki…
- **Brak informacji o najniższej cenie z 30 dni (Omnibus) przy promocji.**
  Przekreślone 189,00 zł, cena 149,00 zł, „-21%”. Kwiaty cięte to towar szybko
  psujący się, więc może mieć zastosowanie art. 4 ust. 4: do potwierdzenia z prawnikiem.
- **Strona lokalna: błędna odmiana „w Kraków”.** Poprawnie: „w Krakowie”.

## Gotowe poprawki do wklejenia
Title: Kwiaciarnia w Krakowie – kwiaty z dostawą tego samego dnia | Kwiaciarnia Różana
H1:    Kwiaciarnia w Krakowie
```

## Tested

The skill was built with Anthropic's skill-creator process. In each round, the same prompts ran **with and without the skill**, and the reports were graded against fixed checks. The test cases are in [`skills/seo-pl/evals/`](skills/seo-pl/evals).

| Test (round 2) | With seo-pl | Without |
|---|---|---|
| Staging shop with 13 planted problems | **13 / 13** | 12 / 13 (missed the invalid NIP) |
| Legal and trust check of a large Polish site | **10 / 10** | 9 / 10 (missed pre-ticked consent flags) |
| Location pages for 6 tricky city names | 8 / 8 | 8 / 8 |
| **Total** | **31 / 31** | **29 / 31** |

The baseline also cited the Omnibus rule under the wrong article. The skill's references were checked against statute texts to prevent that. The skill uses about 18% more tokens, because it fetches more evidence: PDFs, consent settings and the KRS record.

## FAQ

<details>
<summary><strong>Is this legal advice?</strong></summary>

No. The skill reports missing or unclear information and cites the rule that likely applies. It never says the law has been broken, and it recommends a lawyer where the stakes are real. Legal facts were checked against consolidated statute texts on 1 December 2026. Laws change, so re-check anything time-sensitive.
</details>

<details>
<summary><strong>Does it work with claude-seo?</strong></summary>

Yes, and they work well together. Use [claude-seo](https://github.com/AgriciDaniel/claude-seo) for general technical SEO such as Core Web Vitals, schema validation and backlinks. Use seo-pl for the Polish layer, then merge the top findings into one report.
</details>

<details>
<summary><strong>What does it send over the internet?</strong></summary>

It fetches only the pages you ask it to audit, plus the public KRS API when you use `--verify-krs`. It does not send your data to any other service. The fetcher refuses private and local network addresses, and certificate checks stay on.
</details>

<details>
<summary><strong>Does it change my website?</strong></summary>

No. It reads pages and produces findings and ready-to-paste fixes. You decide what to apply.
</details>

<details>
<summary><strong>Can I get the report in English?</strong></summary>

Yes. Write to Claude in English or ask for English. Polish is the default because the usual reader is a Polish client.
</details>

## Repository layout

```
polish-seo-skill/
├── .claude-plugin/            # plugin + marketplace manifests
├── skills/seo-pl/
│   ├── SKILL.md               # entry point: commands, workflow, rules
│   ├── references/            # Polish grammar, law, local, e-commerce, data, formats
│   ├── scripts/               # pl_page_facts.py, pl_keyword_forms.py
│   ├── templates/raport-pl.md # client report template (Polish)
│   └── evals/                 # test cases used to benchmark the skill
├── assets/                    # README artwork
└── install.sh
```

---

## Po polsku

**seo-pl** to skill dla Claude, który robi audyt SEO stron pod polski rynek i pisze raport po polsku. Sprawdza to, co pomijają ogólne narzędzia SEO:

- **Odmiana fraz i nazw miast.** Rozpoznaje, że „fryzjer Kraków”, „fryzjer w Krakowie” i „fryzjerzy Kraków” to jeden temat, i poprawia błędy w rodzaju „w Kraków”.
- **Dane firmy.** Waliduje KRS, NIP i REGON, sprawdza dane w oficjalnym rejestrze KRS i obowiązkowe informacje z art. 206 KSH.
- **Prawo konsumenckie.** Cena Omnibus z 30 dni, regulamin, zwroty, zgody na cookies (art. 399 PKE), zaznaczone z góry zgody, nieaktualny link do platformy ODR, ustawa o dostępności.
- **Sklepy.** BLIK, Przelewy24, InPost, Allegro i Ceneo, typowe problemy WooCommerce, Shoper i IdoSell.
- **Lokalne SEO.** Profil Firmy w Google, Panorama Firm, pkt.pl, ZnanyLekarz, Booksy i poprawne formaty adresu, kodu pocztowego i telefonu.

**Instalacja w Claude Code:**

```
/plugin marketplace add digicyfr/polish-seo-skill
/plugin install seo-pl@digicyfr-polish-seo
```

Potem wystarczy napisać na przykład: *„Zrób audyt SEO sklepu kwiaciarnia.pl pod polski rynek”*.

Raport ma priorytety (Krytyczne → Niskie), szybkie wygrane z miernikami, gotowe poprawki do wklejenia i listę „Do potwierdzenia”. *Raport nie stanowi porady prawnej.*

---

## Authors and contributors

| | Role |
|---|---|
| **Azad Karipody Hamza** | Author and maintainer |
| **[DigiCyfr](https://github.com/digicyfr)** | Development, Polish SEO practice |
| **Cyfr sp. z o.o.** (Poland) | Publisher and copyright holder |

*Autorzy: Azad Karipody Hamza, DigiCyfr, Cyfr sp. z o.o. (Polska).*

Contributions are welcome: open an issue or a pull request.

## Credits

- Inspired by [claude-seo](https://github.com/AgriciDaniel/claude-seo) by AgriciDaniel (MIT): the idea of running checks in code, backing every finding with evidence, and ending with an action plan.
- Legal references checked against consolidated texts from the Sejm ELI API (isap.sejm.gov.pl) on 1 December 2026.

## License

[MIT](LICENSE) © 2026 Azad Karipody Hamza, DigiCyfr, Cyfr sp. z o.o. (Poland)
