# Local SEO in Poland

Google holds most search in Poland (StatCounter, November 2026: Google 89%,
Bing 8%), so Google Business Profile
(GBP) and the local pack decide most local visibility. Polish directories and
industry platforms matter for two reasons: they rank on page one for many
local queries themselves, and AI assistants and Bing draw on them.

## 1. NAP consistency (name, address, phone)

The single source of truth is the official register: KRS for companies, CEIDG
for sole traders. Compare these four places:

1. The official register (name and registered address)
2. The website footer and contact page (`pl_page_facts.py` fields `phones`, `postcodes`, `identifiers`)
3. JSON-LD `LocalBusiness` / `Organization`
4. Google Business Profile, and the directories below

Format rules for Poland (see `pl-formats.md`): street as "ul. Floriańska 12/3",
postcode "31-019 Kraków", phone "+48 12 345 67 89". Small differences ("ul."
vs "ulica") are fine; a different phone number or an old address is not.

## 2. Google Business Profile

- Primary category matches the main service, in Polish ("Kwiaciarnia", not a vague "Sklep").
- Business name is the real name, without keyword stuffing ("Kwiaciarnia Róża" not "Kwiaciarnia Róża Kraków Kwiaty Dostawa"). Stuffing risks suspension.
- Polish description, opening hours including public holidays (Polish holidays: Wszystkich Świętych, Boże Narodzenie, Wielkanoc and others have very different demand).
- Photos, products or services list, regular posts.
- Reviews: count, average, recency, and whether the owner replies in Polish.
- The website link points to the matching location page, not just the homepage, when there are several locations.

## 3. Polish directories and platforms

General (relevant for most local businesses):

| Platform | Notes |
|---|---|
| Google Business Profile | Essential |
| Bing Places, Apple Business Connect | Cheap to set up; feed Bing, Copilot, Apple Maps and Siri |
| Facebook page | Still a common trust check in Poland |
| Panorama Firm (panoramafirm.pl) | Large general directory, ranks for "[branża] [miasto]" |
| pkt.pl | Large general directory |
| Aleo (aleo.com) | Company register data for businesses; B2B trust |
| Biznes Finder (biznesfinder.pl), firmy.pl, baza-firm.com.pl | Active general directories |
| Cylex (cylex-polska.pl), Firmy.net | Secondary directories (Firmy.net looks little maintained) |
| Oferteo, Fixly | Lead platforms for services (renovation, trades) |

Directory status was checked on 2026-12-01. Zumi.pl is closed (it now
redirects to jakdojade.pl), so recommend removing old Zumi links from
citation lists. Aleo, Cylex, Fixly and GoWork sit behind bot protection and
could not be fully checked; confirm in the browser before recommending them.

By industry:

| Industry | Platforms |
|---|---|
| Medical, dental, therapy | ZnanyLekarz (dominant for doctor searches) |
| Beauty, hair, barber, spa | Booksy |
| Restaurants, food delivery | Pyszne.pl, Glovo, Wolt, Google Maps; TripAdvisor for tourist cities |
| Hotels, accommodation | Booking.com, Google Hotels, nocowanie.pl |
| Lawyers, accountants | Industry chambers' registers, Panorama Firm, Aleo |
| Cars | Otomoto (dealers) |
| Real estate | Otodom, Morizon, Gratka |
| Weddings | wesele-, ślub- portals (check which rank for "[usługa] [miasto]") |
| Employers (reputation) | GoWork (employee reviews show up in brand searches) |
| Shops | Ceneo, Opineo, Trusted Shops, Google customer reviews (see `pl-ecommerce.md`) |

**How to check presence:** search Google for `"Nazwa firmy" site:panoramafirm.pl`
(and so on), or the brand name with the city. Record the URL of each listing
found and whether its NAP matches. Listings behind a login go under
"Do potwierdzenia".

**Which ones matter for this client:** search the client's two or three main
queries ("[usługa] w [mieście]") and note which directories appear on page
one. Those are the priority listings; skip the rest.

## 4. Location pages

For businesses serving several cities or districts:

- One page per real location or service area, at `/[usluga]-[miasto]/` or `/lokalizacje/[miasto]/`.
- Correct city-name case in the title and H1 (`pl-morphology.md`).
- Unique content: address, map, local photos, local reviews, district names, directions. Pages that only swap the city name are thin content.
- `LocalBusiness` JSON-LD with `addressCountry: "PL"` and the city's address.
