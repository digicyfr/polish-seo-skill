---
name: seo-pl
description: "Polish-market SEO for websites that target Poland (.pl domains, Polish-language pages, Polish businesses and shops). Audits what generic SEO tools miss: Polish keyword inflection and city-name cases (fryzjer Kraków / fryzjer w Krakowie), legal trust signals (KRS, NIP, REGON, regulamin, Omnibus 30-day lowest price, RODO cookie consent, accessibility law), Polish local citations (Google Business Profile, Panorama Firm, pkt.pl, ZnanyLekarz, Booksy), Polish e-commerce (Allegro, Ceneo, InPost, BLIK, Przelewy24, WooCommerce, Shoper, IdoSell) and writes client-ready reports in Polish. Use this skill whenever the user asks for an SEO audit, SEO review, keyword research, local SEO, content plan or e-commerce check for a Polish site or client, mentions a .pl domain, writes in Polish about pozycjonowanie / audyt SEO / widoczność w Google, or wants an SEO report in Polish, even if they don't say 'Polish SEO'."
argument-hint: "[audit|page|local|ecommerce|legal|keywords|content] [url or keywords]"
metadata:
  version: "0.2.0"
  inspired-by: "claude-seo by AgriciDaniel (MIT) — https://github.com/AgriciDaniel/claude-seo"
---

# seo-pl: Polish-market SEO

Generic SEO tools judge a Polish site by US habits: Yelp instead of Panorama Firm,
Amazon instead of Allegro, keywords as fixed strings when Polish inflects every
noun into seven cases. This skill adds the Polish layer. It focuses on the checks
that change rankings, trust and conversion **in Poland**, and leaves universal
technical SEO (Core Web Vitals, crawl budget, generic schema) to the general
tools. If `claude-seo` (`/seo`) is installed, use it for the universal part and
this skill for the Polish part. Then merge both into one report.

## Commands

| Command | What it does | Reference to read |
|---|---|---|
| `audit <url>` | Full Polish-market audit: all sections below, one report | all, as each section needs |
| `page <url>` | One page: language, slug, Polish keyword forms, legal and trust signals | `pl-morphology.md`, `pl-legal-trust.md` |
| `local <url>` | Local SEO: NAP in Polish format, GBP, Polish directories, city-name cases | `pl-local-citations.md`, `pl-morphology.md` |
| `ecommerce <url>` | Shop: platform, Omnibus prices, delivery and payment trust, Ceneo/Allegro | `pl-ecommerce.md`, `pl-legal-trust.md` |
| `legal <url>` | Required company data, terms, privacy, cookies, accessibility | `pl-legal-trust.md` |
| `keywords <list or topic>` | Group Polish keywords by base form, map them to pages, find city variants | `pl-morphology.md`, `pl-data-sources.md` |
| `content <url or topic>` | Polish content quality and brief: intent words, E-E-A-T signals that Polish readers trust | `pl-morphology.md` |

With no command, infer it from the request; a bare URL means `audit`.

## Workflow

### 1. Collect facts with the scripts first

Measurements must come from code, so the same site gives the same findings every
run. Claude interprets the facts; it does not guess them.

```bash
python3 scripts/pl_page_facts.py --url https://example.pl/            # one page
python3 scripts/pl_page_facts.py --url https://example.pl/ --follow-legal --verify-krs   # + kontakt/regulamin/privacy pages + official KRS register
python3 scripts/pl_page_facts.py --file saved.html --base-url https://example.pl/   # HTML saved from the browser
python3 scripts/pl_keyword_forms.py keywords.txt                       # group keyword variants by base form
```

`scripts/` is inside this skill's folder (the base directory shown when the
skill loads, normally `~/.claude/skills/seo-pl/`). Call the scripts by that
full path, since the working directory is usually the user's project.
`pl_page_facts.py` returns JSON:
language, title, meta, canonical, hreflang, H1s, slug problems, JSON-LD types
and their currency/country fields, company identifiers (KRS, NIP, REGON with
checksum validation), phone and postcode formats, links to legal pages,
payment and delivery methods, Omnibus price wording, consent tools and
pre-ticked consent signals, links to the closed EU ODR platform, review
badges, and the likely shop platform. With `--verify-krs` it also looks up
the KRS number in the official register (api-krs.ms.gov.pl) and says whether
the register's NIP and REGON match the site; compare the register's name,
address and share capital with the footer yourself.

**Read `notes` first.** If it says the URL redirected to another domain or the
page looks parked or for sale, stop the audit there: report what the domain
shows now, with the evidence, and what the owner should do first. Facts from
another domain's page must never be reported as the client's.

The scripts use only the Python standard library. `pl_keyword_forms.py` gets
much better results when `spacy` with `pl_core_news_sm` is installed; it says
in its output which mode it used.

For the `legal` and `audit` commands, also fetch the cookie banner's own
configuration when the consent tool loads one (for OneTrust/CookiePro the
`…/consent/<id>/<id>.json` and language files referenced in the page), because
whether a "Odrzuć wszystkie" (reject all) button exists is set there, not in
the page HTML. If a regulamin is published only as a PDF, download it and read
its date and its references (ODR platform, UOKiK links).

### 2. Render JavaScript-heavy pages in the browser

Many Polish shops (Shoper, IdoSell, headless builds) render prices, cookie
banners and footers with JavaScript, so a plain fetch can miss them. When the
facts look empty (no prices on a product page, no footer company data, no
consent tool), open the page in a browser tool (whichever one the session's
instructions name), save the rendered HTML and
rerun the script with `--file`. Say in the report which pages were rendered.

### 3. Check the Polish layer

Read only the reference files the command needs (table above). Each one lists
what to check, why it matters in Poland, and how to phrase the fix.

- `references/pl-morphology.md`: inflection, city-name cases, diacritics in URLs, Polish intent words
- `references/pl-legal-trust.md`: KRS/NIP/REGON on the site, regulamin, returns, Omnibus, cookies, accessibility
- `references/pl-local-citations.md`: Google Business Profile, Polish directories by industry, NAP formats
- `references/pl-ecommerce.md`: Allegro and Ceneo, delivery and payment trust, platform-specific pitfalls
- `references/pl-data-sources.md`: where Polish search data comes from (GSC, Senuto, Keyword Planner, Trends)
- `references/pl-formats.md`: PLN, dates, phone numbers, addresses, schema values for Poland

### 4. Evidence before advice

Every finding carries its evidence: the URL, and the script field or the quoted
page text it rests on. When something cannot be verified (a directory listing
behind a login, a law that may have changed), put it under **Do potwierdzenia**
(to confirm) instead of stating it as fact. A wrong legal claim in a client
report costs more trust than a missing one, so legal findings say "brak
widocznej informacji" (no visible information) rather than "naruszenie prawa"
(breach of law): the skill is not a lawyer, and the report should recommend a
legal check where the stakes are real.

### 5. Prioritise by impact in Poland

Rank each finding as **Krytyczne / Wysokie / Średnie / Niskie** (critical, high,
medium, low) using these questions, in order:

1. Does it stop Google from indexing or understanding the page? (critical)
2. Does it lose Polish buyers' trust or break a legal duty that customers notice: no company data, no regulamin, no Omnibus price, no BLIK? (high)
3. Does it miss Polish search demand: wrong keyword form, no city-case variant, no location page? (high or medium)
4. Is it polish and hygiene? (low)

Split the action plan into **Szybkie wygrane** (quick wins, under a day) and
**Inwestycje strategiczne** (bigger projects). For each action give: what to do,
where, effort, and how the user will know it worked (a GSC query, a ranking, a
conversion metric).

### 6. Write the report

Use `templates/raport-pl.md`. Write in Polish by default, since the reader is
usually a Polish client; write in English when the user writes in English or
asks for it. Keep the technical identifiers (URLs, field names, code) as they
are. Save it as `<domena>-seo-pl/RAPORT.md` in the working directory, with the
raw script output beside it in `<domena>-seo-pl/dane/`, so the client's
developer can check every claim.

## Working with other skills

- **claude-seo (`/seo`)**: universal technical SEO, Core Web Vitals, schema validation, backlinks. Run it for the universal part and fold its top findings into the Polish report rather than duplicating its checks.
- **Google Search Console**: when the user has GSC access for the site, filter by country `pol` and look at queries with Polish inflected forms. This is the best evidence for `keywords` and `content`.
- **Lead and prospect reviews**: for a quick sales check of a prospect, run `page` on the homepage plus `legal`; that is usually enough to find two or three concrete, visible problems to mention.

## What this skill does not do

- It does not give legal advice. It finds missing or unclear information and recommends a check by a lawyer.
- It does not submit anything to directories, Google or marketplaces, and it does not change the site. It produces findings and ready-to-paste fixes that the user applies.
- It does not invent search volumes. Volumes come from a data source named in the report, or they are left out.
