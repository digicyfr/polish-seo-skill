<p align="center">
  <img src="assets/hero.svg" width="1200" alt="Animated: an SEO-PL audit of twojafirma.pl fixes five Polish problems one by one (city name grammar, missing NIP, Omnibus price, cookie reject button, page speed) while the site climbs in Google from #47 to #1 and AI assistants start citing it." />
</p>

<h3 align="center">SEO for Polish websites, and every other site, inside Claude Code.</h3>

<p align="center">
  30 sub-skills and 20 specialist agents that audit a site in parallel.<br />
  Reports in Polish, ready for your client. Free and MIT licensed.
</p>

<p align="center">
  <a href="https://github.com/digicyfr/polish-seo-skill/actions/workflows/ci.yml"><img src="https://github.com/digicyfr/polish-seo-skill/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI status" /></a>
  <a href="https://github.com/digicyfr/polish-seo-skill/releases/latest"><img src="https://img.shields.io/github/v/release/digicyfr/polish-seo-skill?color=dc143c" alt="Latest release" /></a>
  <a href="https://claude.com/product/claude-code"><img src="https://img.shields.io/badge/Claude%20Code-plugin-d97757" alt="Claude Code plugin" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/tests-4900%2B-2ea44f" alt="Over 4900 tests" />
  <img src="https://img.shields.io/badge/python-3.11%20to%203.14-3776ab" alt="Python 3.11 to 3.14" />
  <img src="https://img.shields.io/badge/Made%20in-Poland%20%F0%9F%87%B5%F0%9F%87%B1-dc143c" alt="Made in Poland" />
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#why-seo-pl">Why</a> ·
  <a href="#how-an-audit-works">How it works</a> ·
  <a href="#what-the-report-looks-like">Report</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#the-polish-layer">Polish layer</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#contributors">Contributors</a> ·
  <a href="#po-polsku">🇵🇱 Po polsku</a>
</p>

---

**SEO-PL is a free SEO plugin for Claude Code.** Give it any website and it runs a full audit: technical SEO, Core Web Vitals, content quality, structured data, AI search, local SEO, e-commerce, backlinks and more. Then it hands you a prioritised action plan with ready-to-paste fixes.

For Polish websites it goes further than any generic tool. It knows that Polish inflects every noun, that a shop needs a regulamin and an Omnibus price, that a company footer must show its KRS and NIP, and that Polish buyers look for BLIK and Paczkomat. It checks all of it with code, compares company data with the official KRS register, and writes the report in Polish.

## Quick start

Inside [Claude Code](https://claude.com/product/claude-code):

```bash
/plugin marketplace add digicyfr/polish-seo-skill
/plugin install seo-pl@digicyfr-polish-seo
/seo-pl setup
```

Then run your first audit:

```bash
/seo-pl audit https://twojafirma.pl
```

Or just ask in plain words: *"Zrób audyt SEO strony kwiaciarnia.pl"*. More install options are in [Install](#install).

## Who it is for

- **SEO agencies and freelancers in Poland:** client-ready audits in Polish in minutes, with fixes your client's developer can paste in.
- **Shop owners:** WooCommerce, Shoper, IdoSell, PrestaShop and Shopify stores, checked for SEO and for the Polish consumer rules that cost trust and sales.
- **Local businesses:** hairdressers, dentists, florists, workshops. Google Business Profile, Polish directories and city pages that read naturally.
- **Anyone else:** the universal audit works on any site in any country, with the report in English.

## Why SEO-PL

| | Generic SEO tools | SEO-PL |
|---|---|---|
| Technical SEO, Core Web Vitals, schema, AI search | ✅ | ✅ |
| `fryzjer Kraków`, `fryzjer w Krakowie`, `fryzjerzy Kraków` | three unrelated keywords | one topic, grouped by base form |
| "Kwiaciarnia **w Kraków**" in a title | not noticed | flagged: "w Krakowie" |
| Company data in the footer | not checked | KRS, NIP, REGON with checksums, compared with the official KRS register |
| Shop terms and prices | not checked | regulamin, returns, Omnibus 30-day lowest price |
| Cookie banner | "has a banner" | reject-all option, pre-ticked consent, Consent Mode v2 |
| Local citations | Yelp, BBB | Panorama Firm, pkt.pl, Aleo, ZnanyLekarz, Booksy |
| Marketplaces and payments | Amazon, PayPal | Allegro, Ceneo, BLIK, Przelewy24, InPost |
| Report language | English | Polish (or English when you ask) |
| Price | monthly subscription | free, runs on your Claude plan |

## How an audit works

<p align="center">
  <img src="assets/how-it-works.svg" width="1200" alt="Four stages: crawl the site once, collect Polish facts and check the KRS register, run specialist agents in parallel, merge everything into one report in Polish." />
</p>

1. **Crawl once.** Up to 500 pages, robots.txt and sitemaps respected. Every agent reads the same saved data, so the site is not hit 18 times.
2. **Polish facts.** A script checks every title and H1 for wrong city cases, validates NIP and REGON checksums, looks up the KRS register, and finds legal pages, Omnibus wording, consent problems, payments and delivery. Facts come from code, so the same site gives the same findings every run.
3. **Specialists in parallel.** Up to 18 agents work at once: technical, content, schema, performance, AI search, keywords, sitemap, backlinks, visual, and for Polish sites the legal, local and e-commerce specialists with their Polish checks.
4. **One report.** A health score, priorities, quick wins with a way to check each one worked, a folder of ready-to-paste fixes, and a "Do potwierdzenia" list for anything that could not be verified. Markdown, PDF, HTML and Excel.

## What the report looks like

An example of the summary a Polish audit starts with (shortened, sample data):

```markdown
# Audyt SEO: kwiaciarnia-przyklad.pl

Ocena ogólna: 64/100

| Obszar                    | Ocena |
|---------------------------|-------|
| Techniczne SEO            | 71    |
| Treść                     | 58    |
| Rynek polski i zaufanie   | 49    |
| Dane strukturalne         | 40    |

## Krytyczne
1. Tytuł strony głównej: „Kwiaciarnia w Kraków”. Poprawnie: „Kwiaciarnia w Krakowie”.
2. Brak widocznej informacji o najniższej cenie z 30 dni przy 14 produktach w promocji.

## Szybkie wygrane
- Dodaj NIP, REGON i KRS do stopki (dane z rejestru KRS w folderze fixes/).
  Jak sprawdzić: stopka na każdej stronie pokazuje trzy numery.

## Do potwierdzenia
- Czy sklep sprzedaje konsumentom poza Polską (wpływa na wymagania regulaminu).
```

Every finding names the page and the evidence it rests on. Legal findings say "brak widocznej informacji" (no visible information), never "breach of law".

## Commands

| Command | What it does |
|---|---|
| `/seo-pl audit <url>` | Full site audit with parallel agents |
| `/seo-pl page <url>` | One page in depth |
| `/seo-pl legal <url>` | 🇵🇱 Company data, register check, regulamin, Omnibus, cookie consent |
| `/seo-pl keywords <file>` | 🇵🇱 Keyword grouping by base form, city cases, keyword-to-page map |
| `/seo-pl local <url>` | Local SEO: Google Business Profile, NAP, reviews, Polish directories |
| `/seo-pl ecommerce <url>` | Shops: product schema, Allegro, Ceneo, BLIK, InPost, Omnibus |
| `/seo-pl technical <url>` | Crawlability, indexing, security, URLs, Core Web Vitals |
| `/seo-pl content <url>` | E-E-A-T and content quality, Polish language checks |
| `/seo-pl schema <url>` | Detect, validate and generate structured data (PLN, NIP as `taxID`) |
| `/seo-pl geo <url>` | AI Overviews, ChatGPT and Perplexity readiness |
| `/seo-pl agentic <url>` | How well AI agents can use the site |
| `/seo-pl cluster <keyword>` | SERP-based topic clusters |
| `/seo-pl content-brief <topic>` | A writing brief with keywords, outline and internal links |
| `/seo-pl sitemap <url>` | Sitemap analysis or generation |
| `/seo-pl images <url>` | Image SEO |
| `/seo-pl hreflang <url>` | Multilingual sites (PL, EN, UK, DE) |
| `/seo-pl backlinks <url>` | Backlink profile (Moz, Bing, Common Crawl) |
| `/seo-pl google <command>` | Search Console, PageSpeed, CrUX, GA4 and PDF reports |
| `/seo-pl drift baseline\|compare <url>` | Catch changes after a redesign or deploy |
| `/seo-pl plan <type>` | Strategy for a SaaS, local business, shop, publisher or agency |
| `/seo-pl sxo <url>` | Does the page match what searchers want |
| `/seo-pl maps <command>` | Local rankings on a map grid |
| `/seo-pl programmatic <url>` | Programmatic pages at scale |
| `/seo-pl competitor-pages <url>` | "X vs Y" and alternatives pages |

Optional extensions add DataForSEO, Ahrefs, SE Ranking, Profound, Bing Webmaster Tools with IndexNow, Matomo, PostHog, Firecrawl, Unlighthouse, Shopify and AI image generation. Everything works without them. Full reference: [docs/COMMANDS.md](docs/COMMANDS.md).

## The Polish layer

Built into every specialist and switched on automatically when the site is Polish (a `.pl` domain, Polish text, a Polish company or PLN prices) or when you write in Polish.

<table>
<tr>
<td width="50%" valign="top">

**Language and keywords**
- Inflected forms grouped into one topic (spaCy Polish model when installed)
- City names in the right case after prepositions: "w Krakowie", "we Wrocławiu", "z Łodzi" (90 cities)
- Polish letters in URLs, missing Polish letters in text
- Polish intent words for informational, commercial and local searches

**Company data and law**
- KRS, NIP and REGON with checksum validation
- Official KRS register lookup: name, address, NIP, REGON, share capital
- KSH art. 206 footer data, regulamin, privacy, returns, complaints
- Links to the closed EU ODR platform

</td>
<td width="50%" valign="top">

**Shops**
- Omnibus 30-day lowest price on discounted products
- BLIK, Przelewy24, PayU, cards, InPost Paczkomat, DPD, ORLEN Paczka
- Allegro and Ceneo presence, Ceneo "Zaufane Opinie"
- WooCommerce, Shoper, IdoSell, PrestaShop and Sky-Shop detection

**Consent and trust**
- Cookie consent under PKE art. 399: reject-all option, pre-ticked boxes
- Consent Mode v2 for Google Ads and GA4
- Polish directories: Panorama Firm, pkt.pl, Aleo, ZnanyLekarz, Booksy
- Phone (+48), postcode and address formats

</td>
</tr>
</table>

The plugin finds gaps and recommends a lawyer where the stakes are real. Legal references were checked against consolidated statute texts.

## Install

You need [Claude Code](https://claude.com/product/claude-code) 1.0.33 or newer, Python 3.11 to 3.14, and Node.js.

**As a plugin (recommended).** Run inside Claude Code:

```bash
/plugin marketplace add digicyfr/polish-seo-skill
/plugin install seo-pl@digicyfr-polish-seo
/seo-pl setup
```

`/seo-pl setup` prepares the plugin's own Python environment and a headless browser without touching the rest of your system. `/seo-pl doctor` checks it any time. To update later, run `/plugin marketplace update digicyfr-polish-seo`.

<details>
<summary><b>Manual install: macOS and Linux</b></summary>
<br />

```bash
git clone --depth 1 https://github.com/digicyfr/polish-seo-skill.git
bash polish-seo-skill/install.sh
```

The installer downloads the release tag pinned inside it. Set `SEO_PL_TAG` to install another tag or branch.

</details>

<details>
<summary><b>Manual install: Windows (PowerShell)</b></summary>
<br />

```powershell
git clone --depth 1 https://github.com/digicyfr/polish-seo-skill.git
powershell -ExecutionPolicy Bypass -File polish-seo-skill\install.ps1
```

</details>

**More examples:**

```bash
/seo-pl audit https://twojafirma.pl          # full audit, report in Polish
/seo-pl legal https://sklep.pl               # company data, regulamin, Omnibus, cookies
/seo-pl keywords frazy.txt                   # group Polish keywords
/seo-pl local https://fryzjer-krakow.pl      # Google Business Profile and Polish directories
/seo-pl audit https://example.com            # any site, report in English
```

## What it runs and which servers it contacts

SEO-PL runs Python scripts from its `scripts/` folder in a private virtual environment, and two hooks: `pretool-guard.py`, which stops it from reading key files or sending secrets to SEO APIs, and `validate-schema.py`, which checks JSON-LD after an edit. It has no telemetry. Reports are saved as files on your machine.

- **The sites you audit.** It fetches the URLs you name and the pages it crawls on those sites. Claude Code's own WebSearch and WebFetch tools are used for search checks.
- **With no keys:** Common Crawl (`index.commoncrawl.org`, `data.commoncrawl.org`) for public link data in every full audit. The Polish legal check sends only the KRS number found on the site to the official KRS register (`api-krs.ms.gov.pl`). The first run installs Python packages from PyPI (`pypi.org`, `files.pythonhosted.org`).
- **Only after you agree:** Google and DuckDuckGo autocomplete (`suggestqueries.google.com`, `ac.duckduckgo.com`) for keyword ideas.
- **Only when you add your own key or account:** Google Search Console, GA4, CrUX, PageSpeed, Indexing, Natural Language, Gemini and Ads (`*.googleapis.com`, `accounts.google.com`), Bing Webmaster (`ssl.bing.com`), IndexNow (`api.indexnow.org`), Moz (`api.moz.com`), Keywords Everywhere (`openpagerank.keywordseverywhere.com`), DataForSEO (`api.dataforseo.com`), Firecrawl (`api.firecrawl.dev`) and PostHog (`mcp.posthog.com`). The optional Lighthouse check runs a pinned `npx` package from `registry.npmjs.org`.

The full list, with what is sent to each service, is in [PRIVACY.md](PRIVACY.md). The same hosts are declared under `network.hosts` in `.claude-plugin/plugin.json`.

## FAQ

<details>
<summary><b>Does it work for sites that are not Polish?</b></summary>
<br />

Yes. Every universal check runs on any site, and the report is in English. The Polish layer switches on only for Polish sites or when you write in Polish.

</details>

<details>
<summary><b>Is it free? Do I need API keys?</b></summary>
<br />

It is free and MIT licensed, with no limits or tracking. It works without API keys. Free Google APIs (Search Console, PageSpeed, CrUX, GA4) add real field data with `/seo-pl google setup`, and optional extensions connect paid services you already use. Keys stay on your machine.

</details>

<details>
<summary><b>Is the legal check legal advice?</b></summary>
<br />

No. It reports what is visible or missing on the site, cites the rule that likely applies, and recommends a lawyer where it matters. The KRS lookup sends only the KRS number found on the audited site to the Ministry of Justice's public register API.

</details>

<details>
<summary><b>Does my data leave my computer?</b></summary>
<br />

The pages it analyses are sent to Claude, the same as anything else you do in Claude Code. Reports are saved as files on your machine. No SEO service sees your data unless you connect one yourself. See [PRIVACY.md](PRIVACY.md).

</details>

<details>
<summary><b>How much of my Claude plan does a full audit use?</b></summary>
<br />

All specialist agents default to Sonnet to keep parallel audits fast and affordable; a full audit still uses more than a single-page check. You can change any agent's model in its file under [`agents/`](agents/).

</details>

<details>
<summary><b>Setup fails on an Intel Mac. What now?</b></summary>
<br />

Newer `cryptography` releases ship no ready-made builds for Intel Macs. SEO-PL pins an older version there automatically; if you installed an early copy, run `/plugin marketplace update digicyfr-polish-seo` and then `/seo-pl setup` again. More fixes are in [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).

</details>

<details>
<summary><b>How do I uninstall it?</b></summary>
<br />

Plugin install: `/plugin uninstall seo-pl@digicyfr-polish-seo`. Manual install: run `polish-seo-skill/uninstall.sh` (or `uninstall.ps1`). It removes only `seo-pl` skills and agents, so other SEO skills you have stay untouched. Credentials in `~/.config/seo-pl/` stay until you delete them.

</details>

## Roadmap

- Polish search volumes from Senuto and DataForSEO Poland
- All Polish towns and city districts, not only the 90 largest cities
- More Polish directories and review sites: Oferteo, Opineo, Trusted Shops
- Accessibility act (EAA) checks for shops
- VAT white list and CEIDG lookups for sole traders
- Branded PDF reports for agencies, and a before-and-after comparison of two audits

Have an idea? [Open an issue](https://github.com/digicyfr/polish-seo-skill/issues).

## Contributors

<table>
<tr>
<td align="center" width="33%" valign="top">
<b>Azad Karipody Hamza</b><br />
<sub>Author and maintainer</sub><br />
<sub>Product, Polish SEO practice, testing</sub>
</td>
<td align="center" width="33%" valign="top">
<a href="https://github.com/digicyfr"><img src="https://github.com/digicyfr.png?size=80" width="80" alt="DigiCyfr" /><br /><b>DigiCyfr</b></a><br />
<sub>Development and SEO agency</sub><br />
<sub>Audits, fixes, releases</sub>
</td>
<td align="center" width="33%" valign="top">
<b>Cyfr sp. z o.o.</b><br />
<sub>Publisher</sub><br />
<sub>Poland 🇵🇱</sub>
</td>
</tr>
</table>

Want to contribute? Bug reports, new Polish checks, cities and directory data are all welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), open an issue or send a pull request; every pull request runs the full test suite. Security problems go to [SECURITY.md](SECURITY.md). The full list is in [CONTRIBUTORS.md](CONTRIBUTORS.md).

If SEO-PL saves you time, a ⭐ on GitHub helps other Polish SEOs find it.

---

## Po polsku

**SEO-PL** to darmowa wtyczka SEO do Claude Code. Robi pełny audyt strony: technika, Core Web Vitals, treści, dane strukturalne, wyszukiwanie AI, SEO lokalne, sklepy i linki, a potem daje plan działań z gotowymi poprawkami do wklejenia. 30 umiejętności i 20 agentów-specjalistów, którzy pracują równolegle.

Dla polskich stron sprawdza to, czego nie widzą zagraniczne narzędzia:

- **Odmiana fraz i nazw miast.** „fryzjer Kraków”, „fryzjer w Krakowie” i „fryzjerzy Kraków” to jeden temat. Błędy w rodzaju „w Kraków” wyłapuje w każdym tytule i nagłówku H1 całej strony.
- **Dane firmy.** KRS, NIP i REGON z walidacją sum kontrolnych i porównaniem z oficjalnym rejestrem KRS; dane z art. 206 KSH w stopce.
- **Prawo konsumenckie.** Regulamin, zwroty, reklamacje, najniższa cena z 30 dni (Omnibus), zgody na cookies (art. 399 PKE), zaznaczone z góry zgody, nieaktualny link do platformy ODR.
- **Sklepy.** BLIK, Przelewy24, InPost, Allegro i Ceneo; WooCommerce, Shoper, IdoSell, PrestaShop.
- **SEO lokalne.** Profil Firmy w Google, Panorama Firm, pkt.pl, Aleo, ZnanyLekarz, Booksy; poprawne formaty adresu i telefonu.

**Instalacja w Claude Code:**

```bash
/plugin marketplace add digicyfr/polish-seo-skill
/plugin install seo-pl@digicyfr-polish-seo
/seo-pl setup
```

Potem wystarczy napisać: *„Zrób audyt SEO sklepu kwiaciarnia.pl”* albo `/seo-pl audit https://kwiaciarnia.pl`.

Raport jest po polsku: ocena punktowa, priorytety (Krytyczne → Niskie), szybkie wygrane z miernikami, gotowe poprawki do wklejenia i lista „Do potwierdzenia”. *Raport nie stanowi porady prawnej.*

**Autorzy:** Azad Karipody Hamza, DigiCyfr, Cyfr sp. z o.o. (Polska). Zgłoszenia i propozycje mile widziane w zakładce [Issues](https://github.com/digicyfr/polish-seo-skill/issues).

---

## License

[MIT](LICENSE). The full copyright notices are in the LICENSE file.
