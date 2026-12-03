# Changelog

## 1.0.2 (2026-12-04)

- `pl_site_checks.py` samples each page once: URLs that differ only in tracking parameters (`/contact?source=...`) count as one page, fetched at its canonical URL. On multilingual sites the Polish pages (`/pl` prefix or `lang=pl`) fill the sample first, starting from the Polish homepage.
- `pl_site_checks.py` guesses "shop" only on real shop signals: a cart or checkout link, an add-to-cart control, a Product offer with a price, or a shop-only engine. `/products` pages and a BLIK mention no longer make an agency or B2B site a shop. `meta.shop_signals` lists what was found and where.
- The delivery/payment legal link (`dostawa_platnosci`) must have an anchor or last path segment that reads like a policy page ("Dostawa i płatności", `/koszty-wysylki`), so service pages that mention delivery platforms or payment gateways no longer match.
- The `seo-pl` launcher works from a plain shell (terminal, Bash tool): it infers the plugin data directory (`~/.claude/plugins/data/<plugin>-<marketplace>`) from its install path in `~/.claude/plugins/cache/`, so `CLAUDE_PLUGIN_ROOT` and `CLAUDE_PLUGIN_DATA` no longer need exporting.
- `google_report.py`: when the PDF cannot be made (WeasyPrint without Pango) but other formats were written, the CLI prints a warning that says so. `docs/TROUBLESHOOTING.md` covers `brew install pango`.
- Ready for the Claude plugin directory: `plugin.json` declares the hosts the plugin reaches (`network.hosts`) and the `documentationUrl`, `supportUrl` and `privacyPolicyUrl` listing links, and a listing icon (`.claude-plugin/icon.png`, drawn from `assets/src/icon.svg`). The README says what the plugin runs and which servers it contacts, and PRIVACY.md lists the KRS register lookup.

## 1.0.1 (2026-12-02)

- Windows: the Polish scripts (`pl_keyword_forms.py`, `pl_site_checks.py`, `pl_page_facts.py`) no longer crash when printing Polish letters on a Windows console; they switch their output to UTF-8.
- Animated README banner (`assets/hero.svg`, CSS only, 24 KB) and its generator in `assets/src/make_hero.py`.
- README: quick start, sample Polish report, roadmap and contributors. `CONTRIBUTORS.md` added.
- Installers and docs pin `v1.0.1`.

## 1.0.0 (2026-12-02)

- seo-pl becomes a full SEO suite: universal technical, content, schema, performance, local, e-commerce, AI search and backlink checks, run by parallel specialist agents, with the Polish-market layer built into every part.
