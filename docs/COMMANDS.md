# Commands Reference

## Overview

All SEO-PL commands start with `/seo-pl` followed by a subcommand.

## Page-fetching script

Use `"${CLAUDE_PLUGIN_ROOT}/scripts/seo-pl" run fetch_page.py https://example.com --json` for structured
retrieval. Both the raw path (default, `--render never`) and the rendered path
(`--render auto` or `--render always`) emit JSON through the same
`render_page._json_summary` contract, so the two share one key set: `url`,
`status_code`, `content`, `raw_content`, `is_spa`, `extracted_text`,
`publication_date`, `accessibility_tree`, `accessibility_error`,
`accessibility_partial`, `headers`, `redirect_chain`, `console_errors`,
`render_diagnostics`, `render_engine`, `render_ms`, `mode_used`, `error`,
`structured_data`, and `truncation`. The raw path fills renderer-only fields
(`is_spa`, `extracted_text`, `render_engine`, ...) with `None`/empty defaults.
Fetch errors still emit JSON and exit 1; successful fetches exit 0. HTTP status
codes are reported without changing this behavior.

Pass `--max-text N` to cap the `content`, `raw_content`, and `extracted_text`
fields at N characters each; `truncation.fields` reports the original and
returned character counts per field. `--max-text 0` (default) keeps full text.

Combine `--json --output page.html` to save successful HTML while keeping JSON
on stdout. `output_written` indicates whether HTML was saved. On fetch errors,
the output file is left untouched. Without `--json`, existing text output is
unchanged.

## Command List

### `/seo-pl setup`

Explicitly create or refresh the isolated Python runtime and Playwright Chromium.
This is required once after a marketplace plugin install. Manual installers run
the same setup automatically. It never installs packages globally.

### `/seo-pl doctor`

Check runtime, dependency, and Chromium readiness without changing the system.
Diagnostic output omits absolute paths and environment values.

### `/seo-pl audit <url>`

Full website SEO audit with parallel analysis.

**Example:**
```
/seo-pl audit https://example.com
```

**What it does:**
1. Runs Stage 0 fetch-once corpus sharing (`crawl_site.py` default 100 pages, ceiling 500; `keyword_discover.py`)
2. Detects business type
3. Delegates to up to 18 specialist subagents in parallel (11 always-on, including `seo-pl-cluster`, `seo-pl-agentic`, `seo-pl-sxo`, and `seo-pl-backlinks` + 7 conditional: `seo-pl-google`, `seo-pl-posthog`, `seo-pl-dataforseo`, `seo-pl-local`, `seo-pl-maps`, `seo-pl-ecommerce`, `seo-pl-drift`, and `seo-pl-legal` for Polish sites). The Matomo extension adds one more, `seo-pl-matomo`, when it is installed and configured
4. Generates SEO Health Score (0-100) and validates `audit-data.json`
5. Creates prioritized action plan, Ready-to-Paste Fix Kit, and optional PDF/Interactive HTML Workbench

**Output:**
- `FULL-AUDIT-REPORT.md`
- `ACTION-PLAN.md`
- `audit-data.json`
- `findings/` (per-specialist `.md` and `.json` findings)
- `fixes/` (Ready-to-Paste Fix Kit)
- `screenshots/` (if Playwright available)
- Interactive HTML Workbench / A4 PDF / XLSX (via `google_report.py`)

---

### `/seo-pl page <url>`

Deep single-page analysis.

**Example:**
```
/seo-pl page https://example.com/about
```

**What it analyzes:**
- On-page SEO (title, meta, headings, URLs)
- Content quality (word count, readability, E-E-A-T)
- Technical elements (canonical, robots, Open Graph)
- Schema markup
- Images (alt text, sizes, formats)
- Core Web Vitals potential issues

---

### `/seo-pl technical <url>`

Technical SEO audit across 9 categories.

**Example:**
```
/seo-pl technical https://example.com
```

**Categories:**
1. Crawlability
2. Indexability
3. Security
4. URL Structure
5. Mobile Optimization
6. Core Web Vitals (LCP, INP, CLS)
7. Structured Data
8. JavaScript Rendering
9. IndexNow Protocol

---

### `/seo-pl content <url>`

E-E-A-T and content quality analysis.

**Example:**
```
/seo-pl content https://example.com/blog/post
```

**What it evaluates:**
- Experience signals (first-hand knowledge)
- Expertise (author credentials)
- Authoritativeness (external recognition)
- Trustworthiness (transparency, security)
- AI citation readiness
- Content freshness

---

### `/seo-pl content-brief <topic or url>`

Generate a detailed SEO content brief: target keywords, search intent, heading outline, internal link targets, and competitor angle.

**Example:**
```
/seo-pl content-brief "best running shoes for flat feet"
```

**What it produces:**
- Primary and secondary target keywords
- Search intent and audience
- Section-by-section heading outline
- Internal link recommendations
- Competitor content angles to beat

---

### `/seo-pl schema <url>`

Schema markup detection, validation, and generation.

**Example:**
```
/seo-pl schema https://example.com
```

**What it does:**
- Detects existing schema (JSON-LD, Microdata, RDFa)
- Validates against Google's requirements
- Identifies missing opportunities
- Generates ready-to-use JSON-LD

---

### `/seo-pl geo <url>`

AI Overviews / Generative Engine Optimization.

**Example:**
```
/seo-pl geo https://example.com/blog/guide
```

**What it analyzes:**
- Citability score (quotable facts, statistics)
- Structural readability (headings, lists, tables)
- Entity clarity (definitions, context)
- Authority signals (credentials, sources)
- Structured data support

---

### `/seo-pl agentic [audit|fix|lighthouse|refresh] <url>`

Agent readiness: how well AI agents that browse and act for people can read and use the site.

**Examples:**
```
/seo-pl agentic https://example.com
/seo-pl agentic lighthouse https://example.com
/seo-pl agentic fix https://example.com
```

**What it analyzes:**
- Lighthouse Agentic Browsing result as Lighthouse computes it (X of N, N/A and informative audits excluded)
- Accessibility tree for agents (the 33 axe rules Lighthouse uses, plus the local Agent-UX heuristic)
- robots.txt groups per AI purpose (training, search, user-triggered) and Content-Signal
- llms.txt, Markdown delivery (`Accept: text/markdown`, `.md` alternates), ai-catalog.json, `/.well-known` files
- WebMCP tools and form annotations, labelled as a W3C Community Group draft

`fix` drafts robots.txt Content-Signal lines, llms.txt, ai-catalog.json and WebMCP scaffolds for review; nothing is deployed.

---

### `/seo-pl images <url>`

Image optimization analysis. Subcommands: `serp <keyword>` (image SERP / visual-search analysis), `optimize <path>` (local file optimization + IPTC AI labeling).

**Examples:**
```
/seo-pl images https://example.com
/seo-pl images serp "running shoes"
/seo-pl images optimize ./hero.webp
```

**What it checks:**
- Alt text presence and quality
- File sizes (flag >200KB)
- Formats (WebP/AVIF recommendations)
- Responsive images (srcset, sizes)
- Lazy loading
- CLS prevention (dimensions)

---

### `/seo-pl sitemap <url>`

Analyze existing XML sitemap.

**Example:**
```
/seo-pl sitemap https://example.com/sitemap.xml
```

**What it validates:**
- XML format
- URL count (<50k per file)
- URL status codes
- lastmod accuracy
- Deprecated tags (priority, changefreq)
- Coverage vs crawled pages

---

### `/seo-pl sitemap generate`

Generate new sitemap with industry templates.

**Example:**
```
/seo-pl sitemap generate
```

**Process:**
1. Select or auto-detect business type
2. Interactive structure planning
3. Apply quality gates (30/50 location page limits)
4. Generate valid XML
5. Create documentation

---

### `/seo-pl plan <type>`

Strategic SEO planning.

**Types:** `saas`, `local`, `ecommerce`, `publisher`, `agency`

**Example:**
```
/seo-pl plan saas
```

**What it creates:**
- Complete SEO strategy
- Competitive analysis
- Content calendar
- Implementation roadmap (4 phases)
- Site architecture design

---

### `/seo-pl competitor-pages [url|generate]`

Competitor comparison page generation.

**Examples:**
```
/seo-pl competitor-pages https://example.com/vs/competitor
/seo-pl competitor-pages generate
```

**Capabilities:**
- Generate "X vs Y" comparison page layouts
- Create "Alternatives to X" page structures
- Build feature comparison matrices with scoring
- Generate Product + AggregateRating schema markup
- Apply conversion-optimized CTA placement
- Enforce fairness guidelines (accurate data, source citations)

---

### `/seo-pl hreflang [url]`

Hreflang and international SEO audit and generation. Subcommand: `audit <directory-or-url>` (audit hreflang across a local build directory or a live URL set).

**Examples:**
```
/seo-pl hreflang https://example.com
/seo-pl hreflang audit ./dist
```

**Capabilities:**
- Validate self-referencing hreflang tags
- Check return tag reciprocity (A→B requires B→A)
- Verify x-default tag presence
- Validate ISO 639-1 language and ISO 3166-1 region codes
- Check canonical URL alignment with hreflang
- Detect protocol mismatches (HTTP vs HTTPS)
- Generate correct hreflang link tags and sitemap XML

---

### `/seo-pl programmatic [url|plan]`

Programmatic SEO analysis and planning for pages generated at scale.

**Examples:**
```
/seo-pl programmatic https://example.com/tools/
/seo-pl programmatic plan
```

**Capabilities:**
- Assess data source quality (CSV, JSON, API, database)
- Plan template engines with unique content per page
- Design URL pattern strategies (`/tools/[tool-name]`, `/[city]/[service]`)
- Automate internal linking (hub/spoke, related items, breadcrumbs)
- Enforce thin content safeguards (quality gates, word count thresholds)
- Prevent index bloat (noindex low-value, pagination, faceted nav)

---

### `/seo-pl local <url>`

Local SEO analysis covering Google Business Profile, citations, reviews, and the map pack.

**Example:**
```
/seo-pl local https://example.com
```

**What it analyzes:**
- Google Business Profile signals (categories, hours, photos, posts)
- NAP (Name, Address, Phone) consistency across the page and external citations
- Review velocity, response rate, and sentiment
- Local schema markup (LocalBusiness, Restaurant, Service-specific types)
- Industry-specific local factors (brick-and-mortar, SAB, hybrid)
- Map pack visibility signals

---

### `/seo-pl maps [command] [args]`

Maps intelligence: geo-grid rank tracking, GBP profile audits, review intelligence, cross-platform NAP verification, competitor radius mapping.

**Examples:**
```
/seo-pl maps "Joe's Coffee" "austin tx"
/seo-pl maps grid "coffee shop" "austin tx"
/seo-pl maps gbp "Joe's Coffee" "austin tx"
/seo-pl maps reviews "Joe's Coffee" "austin tx"
/seo-pl maps competitors "auto repair" "denver"
/seo-pl maps nap "Joe's Coffee" "austin tx"
/seo-pl maps schema "Joe's Coffee" "austin tx"
```

**Capabilities:**
- Rank tracking on a geographic grid (typically 49 points)
- GBP profile audit with completeness scoring
- Review aggregation across Google, Yelp, Facebook, Bing
- Competitor discovery within a configurable radius

---

### `/seo-pl backlinks <url>`

Backlink profile analysis with a 3-tier data cascade: free (Common Crawl + verification), free with signup (Moz, Bing Webmaster Tools), paid (DataForSEO).

**Examples:**
```
/seo-pl backlinks https://example.com
/seo-pl backlinks gap https://example.com https://competitor.com
/seo-pl backlinks toxic https://example.com
/seo-pl backlinks new https://example.com
/seo-pl backlinks verify https://example.com --links known-links.txt
/seo-pl backlinks setup
```

**What it analyzes:**
- Domain Authority and Page Authority (Moz)
- Referring domain count and growth
- Anchor text distribution (branded, exact, partial, naked URL)
- Toxic / spammy backlink detection
- Lost backlinks
- Competitor link gap

---

### `/seo-pl cluster [command] <seed-keyword>`

SERP-based semantic topic clustering for content architecture planning. Built on the Pro Hub Challenge Semantic Cluster Engine. Subcommands: `plan <seed>` (full planning workflow; also `plan --from strategy` to import a `/seo-pl plan` output), `execute` (create content via claude-blog or output briefs), `map` (regenerate the interactive visualization). Bare `/seo-pl cluster <seed>` is shorthand for `plan`.

**Examples:**
```
/seo-pl cluster plan "claude code skills"
/seo-pl cluster plan --from strategy
/seo-pl cluster execute
/seo-pl cluster map
```

**What it produces:**
- Keyword expansion from the seed (50-200 candidates)
- Pairwise SERP overlap comparison to detect semantic clusters
- Intent classification per cluster (informational, commercial, transactional, navigational)
- Hub-and-spoke content architecture proposal
- Internal link matrix between cluster pages
- Interactive `cluster-map.html` visualization

---

### `/seo-pl sxo <url>`

Search Experience Optimization: SERP backwards analysis, page-type mismatch detection, persona scoring. Subcommands: `<url> <keyword>` (analyze for a specific keyword), `wireframe <url>` (IST/SOLL wireframe), `personas <url>` (persona-only scoring, skips SERP).

**Examples:**
```
/seo-pl sxo https://example.com/blog/how-to-x
/seo-pl sxo https://example.com/page "target keyword"
/seo-pl sxo wireframe https://example.com/page
/seo-pl sxo personas https://example.com/page
```

**What it produces:**
- Page-type taxonomy classification (article, landing, product, tool, listing)
- SERP intent vs page-type alignment check
- User stories derived from SERP signals
- Multi-persona scoring (researcher, buyer, expert, casual visitor)
- Wireframe-level recommendations for fixing mismatches

---

### `/seo-pl drift baseline|compare|history <url>`

SEO drift monitoring. Captures baselines of SEO-critical page elements and compares against stored snapshots to detect regressions.

**Examples:**
```
/seo-pl drift baseline https://example.com
/seo-pl drift compare https://example.com
/seo-pl drift history https://example.com
```

**What it tracks:** title, meta description, canonical, hreflang, Open Graph, schema, headings, internal links, robots, sitemap entry, indexability, Core Web Vitals, response status, redirect chain.

**17 comparison rules** classify changes by severity (CRITICAL, HIGH, MEDIUM). SQLite-backed baselines.

---

### `/seo-pl ecommerce <url>`

E-commerce SEO covering product schema, marketplace intelligence, and pricing gap analysis. Subcommands: `products <keyword>` (Google Shopping competitive analysis), `gaps <domain>` (organic-vs-Shopping visibility gap), `schema <url>` (product schema validation + enhancement).

**Examples:**
```
/seo-pl ecommerce https://shop.example.com/product/x
/seo-pl ecommerce products "running shoes"
/seo-pl ecommerce gaps shop.example.com
/seo-pl ecommerce schema https://shop.example.com/product/x
```

**What it analyzes:**
- Product schema (Product, Offer, AggregateRating, Review)
- Google Shopping visibility
- Amazon marketplace presence
- Pricing gap vs competitors
- Out-of-stock and availability signals
- Faceted navigation crawl traps
- For Polish shops: Omnibus 30-day lowest price, BLIK and Polish payments, InPost and Polish delivery, Allegro and Ceneo presence, Shoper/IdoSell/WooCommerce pitfalls

---

### `/seo-pl legal <url>`

Polish legal and trust check. Collects facts with `pl_page_facts.py` (one page) or `pl_site_checks.py` (whole crawl) and compares the site's company data with the official KRS register.

**Examples:**
```
/seo-pl legal https://sklep.example.pl/
```

**What it analyzes:**
- KRS, NIP and REGON with checksum validation and a KRS register lookup (name, address, share capital)
- KSH art. 206 company data in the footer
- Regulamin, privacy, cookies, returns, complaints and delivery pages
- Omnibus 30-day lowest price on discounted products
- Cookie consent: tool, reject-all option, pre-ticked boxes, Consent Mode v2
- Links to the closed EU ODR platform, accessibility-law signals, trust signals (payments, delivery, reviews)

---

### `/seo-pl keywords <file or topic>`

Polish keyword grouping. Merges inflected forms and word orders into one topic with `pl_keyword_forms.py`, finds city-case variants, maps topics to pages and flags cannibalisation.

**Examples:**
```
/seo-pl keywords keywords.txt
/seo-pl keywords "fryzjer Kraków"
```

---

### `/seo-pl google [command] [url]`

Google SEO APIs. 4-tier credential system covering PageSpeed Insights, CrUX, CrUX History, Search Console, URL Inspection, Indexing API, GA4, and Keyword Planner.

**Setup & reporting:**
```
/seo-pl google setup                      # Configure/check credentials
/seo-pl google quotas                     # Show per-API quota usage
/seo-pl google report full                # Generate full PDF/HTML report
/seo-pl google report cwv-audit           # CWV-focused report
/seo-pl google report gsc-performance     # Search performance report
/seo-pl google report indexation          # Indexation status report
```

**PageSpeed / CrUX (Tier 0):**
```
/seo-pl google pagespeed <url>            # PageSpeed Insights (lab) + CWV
/seo-pl google crux <url>                 # CrUX field data
/seo-pl google crux-history <url>         # 25-week CrUX history
```

**Search Console / Indexing (Tier 1):**
```
/seo-pl google gsc <property>             # Search Analytics (clicks/impressions/CTR/position)
/seo-pl google inspect <url>              # URL Inspection (indexation status)
/seo-pl google inspect-batch <file>       # Batch URL inspection
/seo-pl google sitemaps <property>        # List submitted sitemaps + status
/seo-pl google index <url>                # Indexing API notify
/seo-pl google index-batch <file>         # Batch indexing notify
```
Use Indexing API commands only for pages with JobPosting or BroadcastEvent embedded in VideoObject. Route ordinary URLs to URL Inspection or sitemaps; `URL_UPDATED` does not guarantee indexing.

**GA4 (Tier 2):**
```
/seo-pl google ga4 [property-id]          # Organic traffic report
/seo-pl google ga4-pages [property-id]    # Top organic landing pages
```

**NLP / Keywords / YouTube:**
```
/seo-pl google nlp <url-or-text>          # NLP content analysis
/seo-pl google entities <url-or-text>     # Entity extraction
/seo-pl google entity <query>             # Entity lookup
/seo-pl google keywords <seed>            # Keyword Planner ideas (Tier 3)
/seo-pl google volume <keywords>          # Keyword search volume (Tier 3)
/seo-pl google youtube <query>            # YouTube search
/seo-pl google youtube-video <video_id>   # YouTube video analysis
/seo-pl google safety <url>               # Safe Browsing check
```

**Tiers:**
- Tier 0 (API key only): PSI, CrUX, CrUX History
- Tier 1 (+ OAuth or Service Account): GSC, URL Inspection, Indexing API
  (an OAuth sign-in is read-only by default; add `--indexing` to `google_auth.py --auth` for the Indexing API)
- Tier 2 (+ GA4 property config): GA4 organic traffic
- Tier 3 (+ Google Ads developer token): Keyword Planner

PDF and HTML reports generated via WeasyPrint and matplotlib.

---

### `/seo-pl image-gen [use-case] <description>`

AI image generation for SEO assets (extension). Powered by Gemini via nanobanana-mcp.

**Prerequisites:** Banana extension installed (`./extensions/banana/install.sh`)

**Use Cases:**
```
/seo-pl image-gen og <description>          # OG/social preview image (16:9, 1K)
/seo-pl image-gen hero <description>        # Blog hero image (16:9, 2K)
/seo-pl image-gen product <description>     # Product photography (4:3, 2K)
/seo-pl image-gen infographic <description> # Infographic visual (2:3, 4K)
/seo-pl image-gen custom <description>      # Custom with full Creative Director pipeline
/seo-pl image-gen batch <description> [N]   # Generate N variations (default: 3)
```

**What it does:**
1. Maps SEO use case to optimized domain mode, aspect ratio, and resolution
2. Constructs 6-component Reasoning Brief (Creative Director pipeline)
3. Generates image via Gemini API
4. Provides SEO checklist (alt text, file naming, WebP, schema markup)

---

### `/seo-pl firecrawl [command] <url>`

Full-site crawling and URL discovery via Firecrawl MCP (extension).

**Prerequisites:** Firecrawl extension installed (`./extensions/firecrawl/install.sh`)

**Examples:**
```
/seo-pl firecrawl crawl https://example.com
/seo-pl firecrawl map https://example.com
/seo-pl firecrawl scrape https://example.com/page
/seo-pl firecrawl search "query" https://example.com
```

**What it does:**
- `crawl` walks the site discovering URLs and capturing content
- `map` returns the full URL inventory for a domain
- `scrape` extracts a single page in a model-friendly format
- `search` searches within a crawled site for a query

---

### `/seo-pl dataforseo [command]`

Live SEO data via DataForSEO MCP server (extension). 23 data commands across 9 API modules, plus cost-tracking commands.

**Prerequisites:** DataForSEO extension installed (`./extensions/dataforseo/install.sh`)

**SERP Analysis:**
```
/seo-pl dataforseo serp <keyword>              # Google organic results (also Bing/Yahoo)
/seo-pl dataforseo serp-images <keyword>       # Image elements in the organic SERP (no Images tool on the pinned server)
/seo-pl dataforseo serp-youtube <keyword>      # YouTube search results
/seo-pl dataforseo youtube <video_id>          # YouTube video deep analysis
```

**Keyword Research:**
```
/seo-pl dataforseo keywords <seed>             # Keyword ideas and suggestions
/seo-pl dataforseo volume <keywords>           # Search volume metrics
/seo-pl dataforseo difficulty <keywords>       # Keyword difficulty scores
/seo-pl dataforseo intent <keywords>           # Search intent classification
/seo-pl dataforseo trends <keyword>            # Google Trends data
```

**Domain & Competitors:**
```
/seo-pl dataforseo backlinks <domain>          # Full backlink profile
/seo-pl dataforseo competitors <domain>        # Competitor analysis
/seo-pl dataforseo ranked <domain>             # Ranked keywords
/seo-pl dataforseo intersection <domains>      # Keyword/backlink overlap
/seo-pl dataforseo traffic <domains>           # Traffic estimation
/seo-pl dataforseo subdomains <domain>         # Subdomains with ranking data
/seo-pl dataforseo top-searches <domain>       # Top queries mentioning domain
```

**Technical / On-Page:**
```
/seo-pl dataforseo onpage <url>                # On-page analysis (Lighthouse)
/seo-pl dataforseo tech <domain>               # Technology detection
/seo-pl dataforseo whois <domain>              # WHOIS data
```

**Content & Business Data:**
```
/seo-pl dataforseo content <keyword/url>       # Content analysis and trends
/seo-pl dataforseo listings <keyword>          # Business listings search
```

**AI Visibility / GEO:**
```
/seo-pl dataforseo ai-scrape <query>           # ChatGPT web scraper for GEO
/seo-pl dataforseo ai-mentions <keyword>       # LLM mention tracking
```

**Cost Tracking:**
```
/seo-pl dataforseo costs today                            # Today's DataForSEO spend
/seo-pl dataforseo costs summary                          # Spend summary across periods
/seo-pl dataforseo costs config --mode threshold --threshold 0.50   # Set cost-control mode/threshold
```

---

### `/seo-pl ahrefs [command] <url|topic>`

Ahrefs API metrics (extension). **Prerequisites:** Ahrefs extension installed (`./extensions/ahrefs/install.sh`).
```
/seo-pl ahrefs metrics <url>       # DR/UR, referring-domain count, organic traffic estimate
/seo-pl ahrefs backlinks <url>     # Top referring domains, anchor distribution, follow/nofollow ratio
/seo-pl ahrefs organic <url>       # Organic keywords, ranking distribution, traffic by country
/seo-pl ahrefs content <topic>     # Content Explorer top results, social shares, referring domains
```

---

### `/seo-pl bing [command]`

Bing Webmaster Tools + IndexNow (extension). The `seo-pl-bing` skill ships with the plugin. **Prerequisites:** keys stored once with `./extensions/bing-webmaster/install.sh` (or `install.ps1`).
```
/seo-pl bing links <url>                 # Inbound links from Bing Webmaster
/seo-pl bing compare <urlA> <urlB>       # Compare two URLs' Bing link profiles
/seo-pl bing submit <url> --host <host>                # IndexNow single-URL submit (requires key)
/seo-pl bing submit-batch <file> --host <host>         # IndexNow batch submit (requires key)
/seo-pl bing verify-indexnow --host <host>             # Verify the IndexNow key is published
```

---

### `/seo-pl matomo [command] [site-id]`

Matomo Reporting API (extension). **Prerequisites:** Matomo extension installed (`./extensions/matomo/install.sh`), which writes the instance URL, API token, and optional default site ID to `~/.config/seo-pl/matomo.json` (0600), or to `matomo.json` in `SEO_PL_PROFILE_DIR` when it is set. `MATOMO_URL`, `MATOMO_API_TOKEN`, and `MATOMO_SITE_ID` in the environment override the file. Works against self-hosted Matomo or Matomo Cloud; an instance on a private address must be named in `SEO_PL_LOCAL_TARGETS`.

Use as a GA4 alternative or supplement when you want full data ownership, no Google dependency, or privacy-first analytics.
```
/seo-pl matomo check                  # Probe credentials and confirm Matomo version
/seo-pl matomo organic [site-id]      # Organic traffic trend (28d) + top landing pages
/seo-pl matomo top-pages              # Top organic landing pages only
/seo-pl matomo device                 # Visits by device type
/seo-pl matomo country                # Visits by country
/seo-pl matomo referrers              # Channel + search-engine breakdown
/seo-pl matomo keywords               # Organic search keywords (often "(not provided)")
```

All commands accept `--days` (default 28), `--limit` (default 50),
`--site-id`, and `--json`. The audit orchestrator spawns the
`seo-pl-matomo` agent automatically when credentials are present.

---

### `/seo-pl posthog [command]`

PostHog analytics via the PostHog MCP server (extension). The `seo-pl-posthog` skill and agent ship with the plugin. **Prerequisites:** the PostHog MCP server registered (`./extensions/posthog/install.sh` or `install.ps1` offers to do it), connected and authenticated (`/mcp`). No credentials are stored by seo-pl. Queries run as HogQL through the MCP `exec` tool (`call execute-sql`).

Use as a GA4 alternative or supplement when the site already sends `$pageview` events to PostHog. PostHog has no keyword data; use `/seo-pl google` for Search Console.
```
/seo-pl posthog check                 # Confirm the MCP is connected and $pageview events exist
/seo-pl posthog organic               # Organic search visits per day (28d)
/seo-pl posthog top-pages             # Top organic landing pages
/seo-pl posthog device                # Organic traffic by device type
/seo-pl posthog country               # Organic traffic by country
/seo-pl posthog referrers             # Referrer / channel breakdown
```

Options: days (default 28) and limit (default 50). The audit orchestrator
spawns the `seo-pl-posthog` agent automatically when the MCP is connected.

---

### `/seo-pl profound [command] <brand>`

LLM brand-citation tracking via Profound (extension). **Prerequisites:** Profound extension installed.
```
/seo-pl profound citations <brand>     # Citation rate per LLM + 30-day trend
/seo-pl profound prompts <brand>       # Top prompts that surface (or miss) the brand
/seo-pl profound competitors <brand>   # Brands cited alongside yours for the same prompts
/seo-pl profound alerts <brand>        # Spike/drop alerts vs 7-day baseline
```

---

### `/seo-pl seranking [command] <brand|keyword|url>`

AI-visibility + SERP via SE Ranking (extension). **Prerequisites:** SE Ranking extension installed.
```
/seo-pl seranking ai-visibility <brand>   # Share-of-voice across ChatGPT/Gemini/Perplexity/AI Overviews/AI Mode
/seo-pl seranking serp <keyword>          # Top 100 organic positions + SERP features
/seo-pl seranking backlinks <url>         # Backlink profile (free-tier alternative to Ahrefs/DataForSEO)
/seo-pl seranking competitors <url>       # Top 10 organic competitors + shared-keyword gaps
```

---

### `/seo-pl unlighthouse <url>`

Multi-page Lighthouse audit via Unlighthouse (extension, MIT, no API quota). **Prerequisites:** Node.js 22+ and the unlighthouse npm package (`./extensions/unlighthouse/install.sh`).
```
/seo-pl unlighthouse https://example.com
/seo-pl unlighthouse https://example.com --device desktop
/seo-pl unlighthouse https://example.com --max-routes 50 --output-dir ./reports
```

---

### `/seo-pl shopify [crawl|check] <url>`

Uncapped, sitemap-complete crawl of a Shopify store you administer, signed with the store's Crawler Access signature from a project-local `.shopify-env`, then the `seo-pl-audit` pipeline on the crawl artifacts (extension, no API keys). The `seo-pl-shopify` skill ships with the plugin. Without a valid signature for the host, `seo-pl-audit` runs unchanged. **Prerequisites:** a signature from the Shopify admin (Online Store > Preferences > Crawler access) in `.shopify-env` (`./extensions/shopify/install.sh` or `install.ps1` can create the file from the template; see `extensions/shopify/docs/SHOPIFY-SETUP.md`).
```
/seo-pl shopify https://shop.example              # precheck, signed crawl, full audit
/seo-pl shopify crawl https://shop.example        # crawl only, artifacts in ./crawl
/seo-pl shopify check https://shop.example        # is there a valid signature for this host?
```

---

## Quick Reference

| Command | Use Case |
|---------|----------|
| `/seo-pl audit <url>` | Full website audit with parallel subagents |
| `/seo-pl shopify <url>` | Uncapped signed crawl of a Shopify store you administer, then the audit (extension) |
| `/seo-pl page <url>` | Single page analysis |
| `/seo-pl technical <url>` | Technical SEO across 9 categories |
| `/seo-pl content <url>` | E-E-A-T and content quality |
| `/seo-pl content-brief <topic>` | Detailed content brief: keywords, outline, internal links |
| `/seo-pl schema <url>` | Schema markup detection, validation, generation |
| `/seo-pl sitemap <url>` | Sitemap validation |
| `/seo-pl sitemap generate` | Create new sitemap with industry templates |
| `/seo-pl images <url>` | Image optimization |
| `/seo-pl geo <url>` | AI search optimization (GEO) |
| `/seo-pl agentic <url>` | Agent readiness (Lighthouse Agentic Browsing, AI agent access, WebMCP) |
| `/seo-pl local <url>` | Local SEO (GBP, citations, reviews) |
| `/seo-pl maps [command]` | Maps intelligence (geo-grid, GBP audit, competitors) |
| `/seo-pl backlinks <url>` | Backlink profile analysis |
| `/seo-pl cluster <seed>` | SERP-based semantic clustering |
| `/seo-pl sxo <url>` | Search Experience Optimization |
| `/seo-pl drift baseline\|compare\|history <url>` | SEO drift monitoring |
| `/seo-pl ecommerce <url>` | E-commerce SEO |
| `/seo-pl legal <url>` | Polish legal and trust check |
| `/seo-pl keywords <file or topic>` | Polish keyword grouping and city cases |
| `/seo-pl hreflang [url]` | Hreflang and international SEO |
| `/seo-pl plan <type>` | Strategic planning by industry |
| `/seo-pl programmatic [url\|plan]` | Programmatic SEO analysis |
| `/seo-pl competitor-pages [url\|generate]` | Competitor comparison pages |
| `/seo-pl google [command] [url]` | Google SEO APIs (GSC, PSI, CrUX, GA4) |
| `/seo-pl dataforseo [command]` | Live SEO data (extension) |
| `/seo-pl image-gen [use-case] <desc>` | AI image generation (extension) |
| `/seo-pl firecrawl [command] <url>` | Full-site crawling (extension) |
| `/seo-pl ahrefs [command] <url>` | Backlinks, organic keywords, and content data via the official Ahrefs MCP (extension) |
| `/seo-pl seranking [command]` | AI Share-of-Voice across ChatGPT, Gemini, Perplexity, AI Overviews, AI Mode (extension) |
| `/seo-pl profound [command]` | LLM citation tracking with time-series data (extension) |
| `/seo-pl bing [command] <url>` | Bing Webmaster Tools + IndexNow URL submission (extension) |
| `/seo-pl matomo [command] [args]` | Matomo Reporting API: GA4 alternative or complement (extension) |
| `/seo-pl posthog [command]` | PostHog via MCP: GA4 alternative or complement (extension) |
| `/seo-pl unlighthouse <url>` | Multi-page Lighthouse runner, runs locally (extension) |
