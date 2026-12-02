<p align="center">
  <img src="assets/hero.svg" width="1200" alt="SEO-PL: full SEO audits with 20 agents, plus what others miss on Polish sites: grammar, company data, Omnibus, BLIK, local directories." />
</p>

<p align="center">
  <b>SEO for Polish websites, and every other site, inside Claude Code.</b><br />
  30 sub-skills and 20 specialist agents. Reports in Polish. MIT licensed.
</p>

<p align="center">
  <a href="https://claude.com/product/claude-code"><img src="https://img.shields.io/badge/Claude%20Code-plugin-d97757" alt="Claude Code plugin" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/Made%20for-Poland%20%F0%9F%87%B5%F0%9F%87%B1-dc143c" alt="Made for Poland" />
  <img src="https://img.shields.io/badge/tests-4900%2B%20passing-2ea44f" alt="Over 4900 tests passing" />
  <img src="https://img.shields.io/badge/python-3.11%20to%203.14-3776ab" alt="Python 3.11 to 3.14" />
</p>

<p align="center">
  <a href="#why-seo-pl">Why</a> ·
  <a href="#how-an-audit-works">How it works</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#the-polish-layer">Polish layer</a> ·
  <a href="#install">Install</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#po-polsku">Po polsku</a>
</p>

---

**SEO-PL is a free SEO plugin for Claude Code.** Give it any website and it runs a full audit: technical SEO, Core Web Vitals, content quality, structured data, AI search, local SEO, e-commerce, backlinks and more, then hands you a prioritised action plan with ready-to-paste fixes.

For Polish websites it goes further than any generic tool. It knows that Polish inflects every noun, that a shop needs a regulamin and an Omnibus price, that a company footer must show its KRS and NIP, and that Polish buyers look for BLIK and Paczkomat. It checks all of it with code, compares company data with the official KRS register, and writes the report in Polish, ready for your client.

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

## How an audit works

<p align="center">
  <img src="assets/how-it-works.svg" width="1200" alt="Four stages: crawl the site once, collect Polish facts and check the KRS register, run specialist agents in parallel, merge everything into one report in Polish." />
</p>

1. **Crawl once.** Up to 500 pages, robots.txt and sitemaps respected. Every agent reads the same saved data.
2. **Polish facts.** A script checks every title and H1 for wrong city cases, validates NIP and REGON checksums, looks up the KRS register, and finds legal pages, Omnibus wording, consent problems, payments and delivery. Facts come from code, so the same site gives the same findings every run.
3. **Specialists in parallel.** Up to 18 agents work at once: technical, content, schema, performance, AI search, keywords, sitemap, backlinks, visual, and for Polish sites the legal, local and e-commerce specialists with their Polish checks.
4. **One report.** A health score, priorities (Krytyczne, Wysokie, Średnie, Niskie), quick wins with a way to check each one worked, a folder of ready-to-paste fixes, and a "Do potwierdzenia" list for anything that could not be verified. Markdown, PDF, HTML and Excel.

## Commands

| Command | What it does |
|---|---|
| `/seo-pl audit <url>` | Full site audit with parallel agents |
| `/seo-pl page <url>` | One page in depth |
| `/seo-pl legal <url>` | **Polish** company data, register check, regulamin, Omnibus, cookie consent |
| `/seo-pl keywords <file>` | **Polish** keyword grouping by base form, city cases, keyword-to-page map |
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

Built into every specialist, switched on automatically when the site is Polish (a `.pl` domain, Polish text, a Polish company or PLN prices) or when you write in Polish.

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
- BLIK, Przelewy24, PayU, InPost Paczkomat, DPD, ORLEN Paczka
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

Legal findings say "brak widocznej informacji" (no visible information), never "breach of law": the plugin finds gaps and recommends a lawyer where the stakes are real. Legal references were checked against consolidated statute texts.

## Install

You need [Claude Code](https://claude.com/product/claude-code) 1.0.33 or newer, Python 3.11 to 3.14, and Node.js. Run these three commands inside Claude Code:

```bash
/plugin marketplace add digicyfr/polish-seo-skill
/plugin install seo-pl@digicyfr-polish-seo
/seo-pl setup
```

`/seo-pl setup` prepares the plugin's own Python environment and a headless browser without touching the rest of your system. `/seo-pl doctor` checks it any time.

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

**Your first audit:**

```bash
/seo-pl audit https://twojafirma.pl          # full audit, report in Polish
/seo-pl legal https://sklep.pl               # company data, regulamin, Omnibus, cookies
/seo-pl keywords frazy.txt                   # group Polish keywords
/seo-pl audit https://example.com            # any site, report in English
```

Or just ask in plain words: *"Zrób audyt SEO strony kwiaciarnia.pl"*.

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
<summary><b>How do I uninstall it?</b></summary>
<br />

Plugin install: `/plugin uninstall seo-pl@digicyfr-polish-seo`. Manual install: run `polish-seo-skill/uninstall.sh` (or `uninstall.ps1`). It removes only `seo-pl` skills and agents. Credentials in `~/.config/seo-pl/` stay until you delete them.

</details>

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

---

## Authors

| | Role |
|---|---|
| **Azad Karipody Hamza** | Author and maintainer |
| **[DigiCyfr](https://github.com/digicyfr)** | Development, Polish SEO practice |
| **Cyfr sp. z o.o.** (Poland) | Publisher |

*Autorzy: Azad Karipody Hamza, DigiCyfr, Cyfr sp. z o.o. (Polska).*

Contributions are welcome: open an issue or a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE).
