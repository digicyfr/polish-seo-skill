# SEO-PL: Multi-Platform Agent Instructions

> For **Cursor**, **Cursor Cloud Agents**, **Google Antigravity**, **Gemini CLI**,
> **Grok Build**,
> **OpenAI Codex CLI**, **Cline**, **Aider**, and any other agent harness that
> reads project-root agent instructions.
>
> Claude Code users: see `CLAUDE.md` instead.

## Cross-platform portability (v2.0.0)

Every skill in `skills/*/SKILL.md` is authored to a portable subset of the
Claude Code skill spec. Validate compatibility with your harness via:

```bash
./scripts/seo-pl run portability_check.py
```

The check confirms each `SKILL.md` has the minimum frontmatter every harness
expects (`name`, `description`, optional `model`, optional `tools`) and warns
on Claude-Code-specific features (`maxTurns`, multi-line tool list with
descriptive comments) that other harnesses may ignore but do not reject.

### Per-harness notes

| Harness | How to load seo-pl |
|---|---|
| **Cursor** | Symlink or copy `skills/` and `agents/` into `.cursor/rules/`. Commands are invoked as text prompts; the harness reads `SKILL.md` body as system context. |
| **Cursor Cloud Agents** | Push the repo; Cloud Agents read `AGENTS.md` automatically at session start. |
| **Google Antigravity** | Point the workspace at this repo root; Antigravity reads `AGENTS.md` first, falls back to `skills/`. |
| **Gemini CLI** | `gemini init` in this repo loads `AGENTS.md`. Skills are activated via `activate_skill <name>` in conversation. |
| **Grok Build** | Open this repository in Grok Build. It reads `AGENTS.md` and Claude Code compatible plugins and skills without a separate layout. Use `grok inspect` to verify discovery. See the [official compatibility guide](https://docs.x.ai/build/features/skills-plugins-marketplaces). |
| **OpenAI Codex CLI** | Reads `AGENTS.md` from project root. Bash tools work as documented; some Claude-specific tool names (Read/Write/Edit) are aliased to Codex equivalents transparently. |
| **Cline** | Loads `AGENTS.md` from project root. Skills appear as system messages; subagent delegation falls back to in-context expansion. |
| **Aider** | Reads `AGENTS.md` if present; otherwise falls back to README. Aider does not support sub-agent dispatch; the seo-pl-* skills run inline. |

### Tool-name compatibility

Where seo-pl skills mention Claude Code tools (`Read`, `Write`, `Edit`,
`Bash`, `Glob`, `Grep`, `WebFetch`), each harness typically has an equivalent:

| Claude Code | Codex | Cline | Aider | Cursor / Antigravity |
|---|---|---|---|---|
| Read       | read_file        | read_file       | (inline)        | read |
| Write      | write_file       | write_file      | /add then edit  | write |
| Edit       | apply_diff       | replace_in_file | /edit           | edit |
| Bash       | bash             | execute_command | /run            | shell |
| Glob       | glob             | search_files    | (inline)        | find |
| Grep       | grep             | search_files    | /grep           | grep |
| WebFetch   | fetch / browse   | (browser tool)  | (n/a)           | fetch |

These mappings are automatic in most harnesses; we list them for transparency
in case a recipe needs a specific call.

## Overview

SEO-PL is a Tier 4 SEO analysis skill with 30 sub-skills (24 core + 1 orchestrator +
5 extension mirrors), 20 sub-agents (17 core + 3 extension mirrors), and 72 Python execution scripts,
with a Polish-market layer built into every part.

## Quick Reference

| Command | What it does |
|---------|-------------|
| `/seo-pl audit <url>` | Full website audit with parallel subagent delegation |
| `/seo-pl page <url>` | Deep single-page analysis |
| `/seo-pl technical <url>` | Technical SEO audit (9 categories) |
| `/seo-pl content <url>` | E-E-A-T and content quality analysis |
| `/seo-pl content-brief <topic>` | Generate a content brief for a topic |
| `/seo-pl schema <url>` | Schema.org detection, validation, generation |
| `/seo-pl sitemap <url>` | XML sitemap analysis or generation |
| `/seo-pl images <url>` | Image SEO: on-page audit, SERP analysis, file optimization |
| `/seo-pl geo <url>` | AI Overviews / Generative Engine Optimization |
| `/seo-pl agentic <url>` | Agentic commerce & AI browsing readiness (WebMCP, Lighthouse Agentic) |
| `/seo-pl plan <type>` | Strategic SEO planning |
| `/seo-pl cluster <keyword>` | SERP-based semantic clustering and content architecture |
| `/seo-pl sxo <url>` | Search Experience Optimization: page-type analysis, personas |
| `/seo-pl drift baseline <url>` | Capture SEO baseline for change monitoring |
| `/seo-pl drift compare <url>` | Compare current state to stored baseline |
| `/seo-pl drift history <url>` | Show drift history over time |
| `/seo-pl ecommerce <url>` | E-commerce SEO: product schema, marketplace intelligence |
| `/seo-pl programmatic [url]` | Programmatic SEO at scale |
| `/seo-pl competitor-pages [url]` | Competitor comparison pages |
| `/seo-pl local <url>` | Local SEO analysis (GBP, citations, reviews) |
| `/seo-pl maps [cmd] [args]` | Maps intelligence (geo-grid, GBP audit, competitors) |
| `/seo-pl hreflang <url>` | Hreflang/i18n SEO audit, cultural profiles, content parity |
| `/seo-pl google [cmd] [url]` | Google SEO APIs (GSC, PageSpeed, CrUX, Indexing, GA4) |
| `/seo-pl backlinks <url>` | Backlink profile analysis |
| `/seo-pl backlinks setup` | Setup free backlink APIs |
| `/seo-pl backlinks verify <url>` | Verify known backlinks still exist |
| `/seo-pl dataforseo [cmd]` | Live SEO data via DataForSEO (extension) |
| `/seo-pl image-gen [use-case]` | AI image generation for SEO assets (extension) |
| `/seo-pl firecrawl [cmd] <url>` | Full-site crawling and site mapping (extension) |
| `/seo-pl ahrefs [cmd] <target>` | Ahrefs backlink and keyword data (extension) |
| `/seo-pl bing [cmd] <url>` | Bing Webmaster data and IndexNow (extension) |
| `/seo-pl profound [cmd]` | LLM brand-citation tracking (extension) |
| `/seo-pl seranking [cmd]` | AI share-of-voice tracking (extension) |
| `/seo-pl matomo [cmd] [args]` | Matomo Reporting API: GA4 alternative or supplement (extension) |
| `/seo-pl posthog [cmd]` | PostHog via MCP: GA4 alternative or supplement (extension) |
| `/seo-pl unlighthouse <url>` | Multi-page Lighthouse audits (extension) |
| `/seo-pl shopify [crawl\|check] <url>` | Signed crawl of a Shopify store you administer, then the audit (extension) |

## Using with Cursor / Cursor Cloud

Cursor reads this file automatically. All SKILL.md files contain the full
analysis logic as natural language instructions. Python scripts in `scripts/`
provide execution capabilities.

**Running scripts directly** (Cursor doesn't have MCP):
```bash
# Page fetching with SSRF protection
./scripts/seo-pl run fetch_page.py https://example.com

# HTML parsing for SEO elements
./scripts/seo-pl run parse_html.py --url https://example.com

# PageSpeed Insights
./scripts/seo-pl run pagespeed_check.py https://example.com --json

# Drift baseline
./scripts/seo-pl run drift_baseline.py https://example.com

# DataForSEO (requires credentials)
DATAFORSEO_USERNAME=user DATAFORSEO_PASSWORD=pass ./scripts/seo-pl run dataforseo_merchant.py search "keyword"
```

**Cursor Cloud gotchas:**
- SSL certificates may not resolve for some domains. Investigate the certificate issue rather than disabling verification.
- Run bundled tools through `seo-pl`; never call the venv interpreter directly.
- Screenshots save to `/tmp/` not CWD. Check absolute paths.

## Using with Google Antigravity

Antigravity discovers this project via `.claude-plugin/plugin.json`.
Place the repo in `~/.gemini/antigravity/plugins/seo-pl/` or install via:

```bash
bash install.sh
```

## Architecture

```
skills/                    # 30 sub-skills (auto-discovered)
  seo/SKILL.md            # Main orchestrator + routing
  seo-pl-cluster/            # Semantic clustering (v1.9.0)
  seo-pl-sxo/                # Search Experience Optimization (v1.9.0)
  seo-pl-drift/              # SEO drift monitoring (v1.9.0)
  seo-pl-ecommerce/          # E-commerce SEO (v1.9.0)
  seo-pl-legal/              # Polish legal and trust check
  seo-pl-keywords/           # Polish keyword grouping and city cases
  seo-pl-audit/              # Full site audit
  seo-pl-page/               # Single-page analysis
  seo-pl-technical/          # Technical SEO
  seo-pl-content/            # E-E-A-T quality
  seo-pl-content-brief/      # Content brief generation
  seo-pl-schema/             # Schema.org markup
  seo-pl-sitemap/            # XML sitemaps
  seo-pl-images/             # Image optimization
  seo-pl-geo/                # AI search / GEO
  seo-pl-agentic/            # Agent readiness (Lighthouse Agentic Browsing, WebMCP)
  seo-pl-local/              # Local SEO
  seo-pl-maps/               # Maps intelligence
  seo-pl-plan/               # Strategic planning
  seo-pl-hreflang/           # International SEO
  seo-pl-google/             # Google APIs
  seo-pl-backlinks/          # Backlink analysis
  seo-pl-programmatic/       # Programmatic SEO
  seo-pl-competitor-pages/   # Competitor pages
  seo-pl-dataforseo/         # DataForSEO (extension)
  seo-pl-image-gen/          # AI images (extension)
  seo-pl-bing/               # Bing Webmaster and IndexNow (extension)
  seo-pl-shopify/            # Shopify Crawler Access signed crawl (extension)
  seo-pl-posthog/            # PostHog analytics via MCP (extension)
agents/                    # 20 subagents
scripts/                   # 70 Python scripts, including the managed runtime
schema/                    # JSON-LD templates
extensions/                # 11 extensions. 5 MCP: DataForSEO, Firecrawl, Banana, Ahrefs, PostHog. 6 non-MCP: SE Ranking, Profound, Bing Webmaster, Matomo, Unlighthouse, Shopify
```

## Key Principles

1. **Progressive Disclosure**: Read SKILL.md for routing, load references on demand
2. **Industry Detection**: Auto-detect SaaS, e-commerce, local, publisher, agency
3. **Security**: All scripts call `validate_url()` for SSRF protection
4. **Config location**: `~/.config/seo-pl/` for API credentials, or the directory in `SEO_PL_PROFILE_DIR`

## Credits

Maintained by Azad Karipody Hamza, [DigiCyfr](https://github.com/digicyfr) and Cyfr sp. z o.o. (Poland).
v1.9.0 community contributions by Lutfiya Miller, Chris Muller, Florian Schmitz,
Dan Colta, and Matej Marjanovic. See [CONTRIBUTORS.md](CONTRIBUTORS.md).
