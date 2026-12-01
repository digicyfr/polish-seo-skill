# Polish e-commerce SEO

## 1. Marketplaces and price comparison

**Allegro** is the biggest online marketplace in Poland and its listings often
rank in Google above independent shops for product queries. **Ceneo** (price
comparison) ranks for "[produkt] cena" and "[produkt] opinie" queries.

- Search the shop's top 5 product or category queries. Note whether Allegro,
  Ceneo, Empik or other marketplaces take the top positions. If they do, the
  realistic strategy is often to be present there as well (an Allegro store,
  a Ceneo feed) and to win long-tail and brand queries on the shop's own site.
- **Ceneo feed:** shops listed on Ceneo use an XML feed. Check that prices and
  availability match the shop (a mismatch loses Ceneo's trust programme).
- **Google Merchant Center:** free listings in Google Shopping are available
  in Poland. Check for `Product` JSON-LD with `offers.priceCurrency: "PLN"`,
  `availability` and, ideally, `shippingDetails` and `hasMerchantReturnPolicy`
  with `applicableCountry: "PL"`.

## 2. Platforms and their common problems

The script field `platform_signals` gives the likely platform from page and
header signatures (checked on live stores in December 2026: Shoper sends
`Server: DCSaaS`; IdoSell pages contain the `app_shop` JavaScript object and
`/gfx/pol/` paths). Treat it as a hint and confirm by looking at the site.

| Platform | Common SEO issues to check |
|---|---|
| WooCommerce (WordPress) | Duplicate category/tag archives indexed; filter URLs (`?filter_`, `?orderby=`) indexed; slow shared hosting; SEO plugin (Yoast/Rank Math) set to English defaults (e.g. "Search results for"); Omnibus plugin missing |
| Shoper | Default title patterns with the shop name repeated; duplicate product URLs across categories; check that canonical tags point to one version; filter pages |
| IdoSell (formerly IAI-Shop) | Many parameter URLs; product description templates duplicated across variants; check canonical and `robots` meta on filter and search pages |
| PrestaShop | Combination/attribute URLs, duplicate content between language versions, old versions with slow pages |
| Shopify | `/collections/x/products/y` duplicate paths (canonical usually handles it); fixed `/products/` URL structure; Polish translation apps leaving English text |

## 3. Product and category pages

- **Titles:** `[Produkt] [kluczowa cecha] – [cena od / dostawa] | [Sklep]`; inflected forms from GSC in the description.
- **Unique descriptions.** Copying the manufacturer's description is very common in Polish shops and makes the page identical to dozens of others, including Allegro listings.
- **Prices:** shown as "129,00 zł" or "129 zł" (comma decimal, space before zł). Omnibus 30-day lowest price next to any sale price (`pl-legal-trust.md`).
- **Delivery and payment near the price:** InPost Paczkomat, courier, delivery time ("wysyłka w 24h"), free-delivery threshold, BLIK. These raise conversion and click-through from Google when they appear in the snippet (shipping and return structured data).
- **Reviews:** product reviews in Polish, with `AggregateRating` only when the reviews are shown on the page.
- **Category pages:** 100–300 words of useful Polish text (buying advice, not keyword filler), plus FAQ with real customer questions ("Jaki rozmiar wybrać?", "Ile trwa dostawa?").

## 4. Seasonal demand in Poland

Plan content and category pages 4–8 weeks ahead of these peaks:

| Period | Demand |
|---|---|
| Walentynki (14 Feb) | Flowers, gifts, jewellery |
| Dzień Kobiet (8 Mar) | Flowers, gifts (strong in Poland) |
| Wielkanoc (Easter, moving date) | Food, decorations |
| Dzień Matki (26 May), Dzień Dziecka (1 Jun), Dzień Ojca (23 Jun) | Gifts, flowers, toys |
| Komunia (May) | Gifts, clothing, events |
| Back to school (August) | Stationery, clothing |
| Wszystkich Świętych (1 Nov) | Candles, cemetery flowers (znicze, wiązanki) |
| Black Friday, Mikołajki (6 Dec), Christmas | Everything |

## 5. Marketplace-safe recommendations

When the shop also sells on Allegro, avoid copying the same descriptions to
both. Recommend unique copy on the own site, and price or delivery advantages
the marketplace cannot match (pickup, gift wrapping, delivery the same day).
