# Changelog

## 0.2.0 (2026-12-01)

- `--verify-krs`: compare footer data with the official KRS register (api-krs.ms.gov.pl).
- New checks: pre-ticked consent boxes and flags, links to the closed EU ODR platform, reject-all button in the consent tool's settings.
- Parked domains and redirects to another domain are flagged before the audit starts.
- Fixed: invisible characters (U+2060) hiding NIP/KRS/REGON, NIP digits read as phone numbers, share capital written as "Wysokość kapitału", plurals like "fryzjerzy" in keyword grouping.
- Verified platform signatures for Shoper and IdoSell; macOS certificate fix for sites using Certum.
- Legal references corrected against statute texts (Omnibus is art. 4 ust. 2–5; KSH 206 items; e-services act art. 5).

## 0.1.0 (2026-12-01)

- First version: SKILL.md with seven commands, six reference files, `pl_page_facts.py`, `pl_keyword_forms.py`, Polish report template.
