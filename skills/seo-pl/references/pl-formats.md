# Polish formats and schema values

| Item | Correct Polish format | Common mistake |
|---|---|---|
| Price | 1 299,00 zł or 1299 zł (comma decimal, space as thousands separator) | 1,299.00 PLN; zł12 |
| Currency in schema | `"priceCurrency": "PLN"`, `"price": "1299.00"` (dot in schema) | "zł" or "PLN " with space |
| Date | 01.12.2026 or 1 grudnia 2026 | 12/01/2026 |
| Time | 9:00–17:00 | 9am–5pm |
| Phone | +48 12 345 67 89 (landline), +48 600 123 456 (mobile) | missing +48 in `tel:` links |
| `tel:` link | `tel:+48600123456` | `tel:600 123 456` |
| Postcode | 31-019 (two digits, hyphen, three digits) | 31019 |
| Address | ul. Floriańska 12/3, 31-019 Kraków | street number before street name |
| Country in schema | `"addressCountry": "PL"` | "Poland", "Polska" (accepted but ISO code is safer) |
| Language | `<html lang="pl">` or `lang="pl-PL"` | `lang="en"` left from a theme |
| hreflang | `pl` or `pl-PL`; `x-default` for the language chooser | `pl-PO`, `po` |
| Opening hours schema | `"openingHours": "Mo-Fr 09:00-17:00"` | Polish day names in schema |
| Decimal in text | 4,5 / 5 | 4.5 / 5 |

## Minimal LocalBusiness JSON-LD for a Polish business

```json
{
  "@context": "https://schema.org",
  "@type": "Florist",
  "name": "Kwiaciarnia Przykład",
  "url": "https://przyklad.pl/",
  "telephone": "+48 600 123 456",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "ul. Floriańska 12/3",
    "postalCode": "31-019",
    "addressLocality": "Kraków",
    "addressCountry": "PL"
  },
  "openingHours": "Mo-Sa 09:00-19:00",
  "priceRange": "$$",
  "taxID": "0000000000",
  "vatID": "PL0000000000"
}
```

Replace every value with verified data; never publish placeholder numbers.
