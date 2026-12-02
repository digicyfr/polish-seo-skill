# Polish search data sources

Name the source of every number in the report. If no source is available, do
not estimate a search volume; describe demand qualitatively instead ("appears
in Google autocomplete", "Ceneo and Allegro rank for it").

| Source | What it gives | Access |
|---|---|---|
| Google Search Console | Real Polish queries, inflected forms, clicks, positions | Client's property; filter Country = Poland |
| Google Ads Keyword Planner | Volume ranges for Poland, Polish language | Google Ads account (ranges unless the account spends) |
| Senuto | Polish keyword database, visibility history, competitors on google.pl | Paid. Public API (docs-api.senuto.com, base `api.senuto.com`, bearer token) on Advanced and Prime plans; an "API + MCP" add-on exists for lower plans (check senuto.com/en/pricing) |
| Ahrefs / Semrush | Polish database (pl), backlinks | Paid |
| Google Trends | Seasonality and region within Poland (`geo=PL`) | Free |
| Google autocomplete and "Ludzie pytają też" (People also ask) | Real question phrasing in Polish | Free, via the browser on google.pl |
| Allegro and Ceneo search suggestions | Product-query phrasing and demand | Free, via the browser |
| StatCounter | Search engine and device share in Poland (November 2026: Google 89.0%, Bing 7.9%, Yandex 1.4%) | Free |

Bing's share (about 8%) is large enough that Bing Webmaster Tools and Bing
Places are worth setting up, and Bing's index also feeds Copilot and ChatGPT search.

## Tips

- Search google.pl with the browser set to Polish (`hl=pl&gl=pl`) when checking SERPs; results from another country differ.
- In GSC, group queries with `"${CLAUDE_PLUGIN_ROOT}/scripts/seo-pl" run pl_keyword_forms.py` before reading them, otherwise one topic looks like twenty small ones.
- Seasonality matters more than averages for many Polish shops (see the calendar in `pl-ecommerce.md`).
