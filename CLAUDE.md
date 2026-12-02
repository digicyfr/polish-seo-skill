# SEO-PL: SEO for Polish websites, and every other site

## Project Overview

This repository contains **SEO-PL**, a Tier 4 Claude Code skill for comprehensive
SEO analysis across all industries, with a Polish-market layer built into every part.
It follows the Agent Skills open standard and the
3-layer architecture (directive, orchestration, execution). 30 sub-skills (24 core +
1 orchestrator + 5 extension mirrors), 20 sub-agents (17 core + 3 extension mirrors),
and an extensible reference
system cover technical SEO, content quality,
schema markup, image optimization, sitemap architecture, AI search optimization,
local SEO (GBP, citations, reviews, map pack), maps intelligence, semantic topic
clustering, search experience optimization (SXO), SEO drift monitoring, e-commerce
SEO, and international SEO with cultural adaptation profiles. Matomo and PostHog are
available as optional analytics extensions (GA4 alternative or complement).

The Polish layer: `scripts/pl_page_facts.py`, `scripts/pl_site_checks.py` and
`scripts/pl_keyword_forms.py` (standard library only), `data/pl-cities.json`,
the `skills/seo-pl/references/pl-*.md` references, the `seo-pl-legal` and
`seo-pl-keywords` skills, the `seo-pl-legal` agent, and a "Polish Market"
section in every specialist. Reports for Polish sites are written in Polish.

## Architecture

```
seo-pl/
  CLAUDE.md                          # Project instructions (this file)
  CONTRIBUTORS.md                    # Community credits (Pro Hub Challenge)
  AGENTS.md                          # Multi-platform agent instructions (Cursor, Antigravity)
  .claude-plugin/
    plugin.json                    # Plugin manifest (v1.0.0)
    marketplace.json               # Marketplace catalog for distribution
  skills/                            # 30 sub-skills (auto-discovered)
    seo/                           # Main orchestrator skill
      SKILL.md                     # Entry point, routing table, core rules
      references/                  # On-demand knowledge files (17 files)
    seo-pl-audit/SKILL.md            # Full site audit with parallel agents
    seo-pl-page/SKILL.md            # Deep single-page analysis
    seo-pl-technical/SKILL.md       # Technical SEO (9 categories)
    seo-pl-content/SKILL.md         # E-E-A-T and content quality
    seo-pl-content-brief/SKILL.md   # Content brief generation
    seo-pl-schema/SKILL.md          # Schema.org markup detection/generation
    seo-pl-sitemap/SKILL.md         # XML sitemap analysis/generation
    seo-pl-images/SKILL.md          # Image optimization analysis
    seo-pl-geo/SKILL.md             # AI search / GEO optimization
    seo-pl-agentic/                 # Agent readiness (Lighthouse Agentic Browsing, WebMCP)
      SKILL.md
      references/                # Lighthouse category, access policy, discovery, WebMCP, vendor matrix
    seo-pl-local/SKILL.md           # Local SEO (GBP, citations, reviews, map pack)
    seo-pl-maps/SKILL.md            # Maps intelligence (geo-grid, GBP audit, reviews, competitors)
    seo-pl-plan/SKILL.md            # Strategic SEO planning
    seo-pl-programmatic/SKILL.md    # Programmatic SEO at scale
    seo-pl-competitor-pages/SKILL.md # Competitor comparison pages
    seo-pl-hreflang/SKILL.md       # International SEO / hreflang
    seo-pl-google/                  # Google SEO APIs
      SKILL.md
      references/                # API reference files (11 files)
    seo-pl-backlinks/SKILL.md      # Backlink profile analysis
    seo-pl-cluster/                 # Semantic topic clustering (v1.9.0, by Lutfiya Miller)
      SKILL.md
      references/                # Clustering methodology, architecture, workflow
      templates/                 # cluster-map.html interactive visualization
    seo-pl-sxo/                     # Search Experience Optimization (v1.9.0, by Florian Schmitz)
      SKILL.md
      references/                # Page-type taxonomy, user stories, personas, wireframes
    seo-pl-drift/                   # SEO drift monitoring (v1.9.0, by Dan Colta)
      SKILL.md
      references/                # Comparison rules (17 rules, 3 severity levels)
    seo-pl-ecommerce/               # E-commerce SEO (v1.9.0, by Matej Marjanovic)
      SKILL.md
      references/                # Marketplace API endpoints
    seo-pl-dataforseo/SKILL.md     # Live SEO data via DataForSEO MCP (extension mirror)
    seo-pl-image-gen/              # AI image generation for SEO assets (extension mirror)
      SKILL.md
      references/                # Image gen reference files (9 files)
    seo-pl-bing/SKILL.md           # Bing Webmaster Tools and IndexNow (extension mirror)
    seo-pl-shopify/SKILL.md        # Shopify Crawler Access signed crawl (extension mirror)
    seo-pl-posthog/SKILL.md        # PostHog analytics via MCP (extension mirror)
  agents/                          # 20 subagents (auto-discovered)
    seo-pl-technical.md             # Crawlability, indexability, security
    seo-pl-content.md               # E-E-A-T, readability, thin content
    seo-pl-schema.md                # Structured data validation
    seo-pl-sitemap.md               # Sitemap quality gates
    seo-pl-performance.md           # Core Web Vitals, page speed
    seo-pl-visual.md                # Screenshots, mobile rendering
    seo-pl-geo.md                   # AI crawler access, GEO, citability
    seo-pl-agentic.md               # Agent readiness, Lighthouse Agentic Browsing
    seo-pl-local.md                 # GBP, NAP, citations, reviews, local schema
    seo-pl-maps.md                  # Geo-grid, GBP audit, reviews, competitor radius
    seo-pl-google.md                # Google API analyst (CrUX, GSC, GA4)
    seo-pl-backlinks.md             # Backlink profile analyst (Moz, Bing, CC, verify)
    seo-pl-dataforseo.md            # DataForSEO data analyst
    seo-pl-image-gen.md             # SEO image audit analyst
    seo-pl-posthog.md               # PostHog analytics analyst (read-only HogQL via MCP)
    seo-pl-cluster.md               # Semantic clustering analysis
    seo-pl-sxo.md                   # Search experience optimization
    seo-pl-drift.md                 # SEO drift monitoring
    seo-pl-ecommerce.md             # E-commerce SEO analysis
  hooks/                           # Quality gate hooks
    hooks.json                   # PreToolUse guard (pretool-guard.py) and PostToolUse schema validation (validate-schema.py)
  scripts/                         # 72 Python execution scripts
    google_auth.py               # Credential management (OAuth, SA, API key, 4-tier detection)
    google_properties.py         # Picks the GSC/GA4 property for the audited domain, fails closed on a mismatch
    profile_paths.py             # Credential directory (SEO_PL_PROFILE_DIR, default ~/.config/seo-pl)
    backlinks_auth.py            # Backlink API credential management (Moz, Bing)
    moz_api.py                   # Moz Link Explorer API (DA/PA, spam, domains, anchors)
    bing_webmaster.py            # Bing Webmaster Tools API (registered-site links/comparison)
    commoncrawl_graph.py         # Common Crawl web graph parser (PageRank, in-degree)
    verify_backlinks.py          # Backlink existence verification crawler
    pagespeed_check.py           # PSI v5 + CrUX API
    crux_history.py              # CrUX History API (25-week trends)
    gsc_query.py                 # Search Console (queries, pages, sitemaps, sites)
    gsc_inspect.py               # URL Inspection (single + batch)
    indexing_notify.py           # Indexing API v3 (URL_UPDATED/URL_DELETED)
    ga4_report.py                # GA4 organic traffic reports
    matomo_auth.py               # Matomo credential management (extension)
    matomo_report.py             # Matomo Reporting API client (extension)
    keywordseverywhere_api.py    # Keywords Everywhere (Open PageRank) backlinks fallback
    google_report.py             # PDF/HTML/XLSX report generator (WeasyPrint + matplotlib + openpyxl)
    youtube_search.py            # YouTube Data API v3
    nlp_analyze.py               # Cloud Natural Language API
    keyword_planner.py           # Google Ads Keyword Planner
    keyword_discover.py          # Deterministic seed keyword, cluster, and question discovery from crawl data
    crawl_site.py                # Bounded internal-link site crawler (robots.txt-aware, SSRF-safe)
    fetch_page.py                # Page fetcher with UA rotation
    parse_html.py                # HTML parser for SEO elements
    pl_page_facts.py             # Polish facts for one page (KRS/NIP/REGON, legal links, Omnibus, consent, payments)
    pl_site_checks.py            # Polish checks across a crawl (city cases, identifiers, legal pages, Omnibus)
    pl_keyword_forms.py          # Polish keyword grouping by base form (spaCy or approximate)
    page_checks.py               # Deterministic single-page on-page checker (47 checks, JSON findings)
    transport_check.py           # TLS certificate, security header and HTTPS redirect checker
    capture_screenshot.py        # Playwright screenshots
    analyze_visual.py            # Visual analysis helper
    drift_baseline.py            # SEO drift baseline capture (SQLite)
    drift_compare.py             # SEO drift comparison engine (17 rules)
    drift_report.py              # SEO drift HTML report generator
    drift_history.py             # SEO drift history query
    dataforseo_costs.py          # DataForSEO cost estimation and budget tracking
    dataforseo_merchant.py       # Google Shopping / Amazon data fetching
    dataforseo_normalize.py      # DataForSEO response normalization utility
    url_safety.py                # Canonical URL/SSRF safety module (validate, DNS-pin, safe fetch)
    browser_proxy.py             # Local egress guard for the headless browser: validates and pins every Chromium connection
    render_page.py               # Shared headless renderer (SPA-aware, Playwright)
    lcp_subparts.py              # LCP subparts breakdown via CrUX API
    preload_check.py             # Speculation Rules / bfcache / prerender / preload detector
    agent_ux_check.py            # Agent-friendly page auditor
    agentic_check.py             # Agent-readiness HTTP auditor (robots, llms.txt, Markdown, ARD, well-known, WebMCP)
    agentic_fix.py               # Agent-readiness fix drafter (robots Content-Signal, llms.txt, ai-catalog, WebMCP)
    lighthouse_agentic.py        # Lighthouse Agentic Browsing fraction reader (PSI or saved JSON)
    content_quality.py           # QRG-aligned content quality detector
    metadata_template.py         # Templated title/description detector (title echo + stock CTA)
    content_humanize.py          # AI-pattern remover (rewrites AI-typical phrasing)
    content_verify.py            # Claim extractor + citation-gap detector
    schema_generate.py           # JSON-LD generators for high-leverage v2 schema types
    schema_ecommerce_validate.py # Product schema validator (merchant-listing requirements)
    iptc_ai_label.py             # IPTC DigitalSourceType audit/injection for AI imagery
    parasite_risk.py             # Parasite-SEO risk scanner
    gbp_deprecation_lint.py      # GBP feature-deprecation linter
    domain_history.py            # Expired-domain heritage check
    seo_updates.py               # Primary-source Google updates query tool
    indexnow_submit.py           # IndexNow submitter
    ucp_check.py                 # UCP (Universal Commerce Protocol) profile auditor
    unlighthouse_run.py          # Unlighthouse CLI wrapper (site-wide Lighthouse, runs behind the egress guard via unlighthouse_http_proxy.cjs)
    validate_audit_data.py       # Audit envelope validator (score math, unmeasured keyword nulls, fix-kit placeholders)
    validate_backlink_report.py  # Backlink report validation
    portability_check.py         # Cross-platform portability lint for SKILL.md files
    consistency_check.py         # Reference-graph gate: dead refs, routing, lock, orphans
    release_sign.py              # SHA-256 manifest generator for release signing
    verify_release.py            # Verify checkout integrity against a release manifest
    sitemap_discovery.py         # Sitemap discovery (robots.txt, common paths)
    shopify_env.py               # .shopify-env reader and Crawler Access precheck
    shopify_crawl.py             # Signed sitemap-driven Shopify storefront crawl
    runtime.py                   # Managed runtime behind the seo-pl launcher
  schema/                          # Schema.org JSON-LD templates
  extensions/                      # 11 optional add-ons (5 MCP, 6 non-MCP)
    dataforseo/                  # DataForSEO MCP install scripts
    firecrawl/                   # Firecrawl MCP install scripts
    banana/                      # Banana MCP install scripts
    ahrefs/                      # Ahrefs MCP install scripts
    posthog/                     # PostHog MCP install scripts (skill and agent mirrored)
    bing-webmaster/              # Bing Webmaster and IndexNow key setup (API keys, no MCP)
    matomo/                      # Matomo Reporting API skill, agent and install scripts (no MCP)
    profound/                    # Profound API key install scripts and API helper profound_api.py (no MCP)
    seranking/                   # SE Ranking API key install scripts and API helper seranking_api.py (no MCP)
    unlighthouse/                # Unlighthouse install scripts (local CLI, no MCP)
    shopify/                     # Shopify Crawler Access crawl extension (no MCP, skill mirrored)
  docs/                            # Extended documentation
```

## Commands

| Command | Use Case |
|---------|----------|
| `/seo-pl audit <url>` | Full website audit with parallel subagents |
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
| `/seo-pl shopify [crawl\|check] <url>` | Uncapped signed crawl of a Shopify store you administer, then the audit (extension) |

## Development Rules

- Keep SKILL.md files under 500 lines / 5000 tokens
- Reference files should be focused and under 200 lines
- Scripts must have docstrings, CLI interface, and JSON output
- Follow kebab-case naming for all skill directories
- Agents invoked via Agent tool, never via Bash
- Bundled tools run through `"${CLAUDE_PLUGIN_ROOT}/scripts/seo-pl" run`; plugin state uses `CLAUDE_PLUGIN_DATA`
- Manual Python dependencies install into `~/.claude/skills/seo-pl/.venv/`
- Test with `python3 -m pytest tests/` after changes (if applicable)

## Security Rules

- **Never commit credentials**: `.env`, `client_secret*.json`, `oauth-token.json`, `service_account*.json` are all in `.gitignore`
- **URL validation**: All scripts that connect to user-supplied URLs must use `scripts/url_safety.py` (`validate_url_strict()` plus the pinned safe request helpers). This blocks private IPs, loopback, metadata endpoints, redirect rebinding, and DNS rebinding.
- **OAuth tokens**: Never store `client_secret` in the token file. Read it from the client_secret.json file at runtime.
- **No hardcoded paths**: Use `os.path.dirname(os.path.abspath(__file__))` for relative paths, never a user-specific absolute path
- **Config location**: `~/.config/seo-pl/google-api.json` and `~/.config/seo-pl/backlinks-api.json`; `SEO_PL_PROFILE_DIR` moves them, with `oauth-token.json` and `matomo.json`, into a per-project directory (user-space, not in repo)

## Report Generation Rules

- **All SEO reports must use `scripts/google_report.py`** as the canonical report generator
- **Dependencies**: `matplotlib>=3.9.0,<4.0.0` (charts) + `weasyprint>=70.0` (HTML-to-PDF) + `openpyxl` (multi-sheet XLSX), in `requirements.txt`
- **Formats**: A4 PDF via WeasyPrint (`--format pdf`), self-contained Interactive HTML Workbench (`--format html`, with one-click Copy buttons, severity filters, and interactive checklist tracking), and full-audit multi-sheet XLSX workbook (`--format xlsx`, or `--format both` / `--format all`) + matplotlib charts at 200 DPI
- **Visual deliverables**: Embed desktop/mobile above-the-fold screenshots from `{domain}-audit/screenshots/` when available, plus the 2x2 Effort-vs-Impact SVG quadrant in PDF and HTML outputs
- **Validation gate**: Run `scripts/validate_audit_data.py` on full-audit `audit-data.json` envelopes to enforce weighted score math, strict null precision on unmeasured keyword fields, and fix-kit placeholder checks (`google_report.py` runs this gate automatically)
- **Style**: Clean white title page with navy (#1e3a5f) accent, Times New Roman body font
- **Color palette**: Navy #1e3a5f (headers), dark gold #b8860b (accents), forest green #2d6a4f (pass), warm amber #d4740e (warnings), deep red #c53030 (fail), warm cream #faf9f7 (backgrounds)
- **Structure**: Title page → TOC with scores → Executive Summary → Data sections → Recommendations → Methodology
- **Charts**: 85% width, max-height 120mm, figure captions on every chart, saved to `charts/` at 200 DPI
- **No `page-break-inside: avoid`** on any element (causes white gaps in WeasyPrint)
- **Post-generation review**: `_review_pdf()` runs automatically, checking for empty images, thin sections, duplicates
- **Before presenting any PDF to the user**: verify the review passes (`"status": "PASS"`)
- **Cross-skill enforcement**: After completing ANY analysis command (audit, page, technical, content, schema, geo, local, maps), offer: "Generate a PDF or Interactive HTML report? Use `/seo-pl google report`"
- **Google logo** appears on title page only when Google API data is included ("Powered by Google APIs"); non-Google full audits render clean standalone branding

## Key Principles

1. **Progressive Disclosure**: Metadata always loaded, instructions on activation, resources on demand
2. **Industry Detection**: Auto-detect SaaS, e-commerce, local, publisher, agency
3. **Parallel Execution**: Full audits spawn up to 18 subagents simultaneously
4. **Extension System**: 11 extensions. DataForSEO, Firecrawl, Banana, Ahrefs, and PostHog connect an MCP server; SE Ranking, Profound, Bing Webmaster, Matomo, Unlighthouse, and Shopify do not

## Repository

| Remote | URL | Visibility |
|---|---|---|
| `origin` | `https://github.com/digicyfr/polish-seo-skill` | Public |

- Work on a branch and open a pull request; CI runs the test suite.
- A release is a merge to `main`, then a tag (`vX.Y.Z`) and a GitHub Release. The installers pin the release tag, so push the tag right after the merge.
- Never move or delete a release tag.
