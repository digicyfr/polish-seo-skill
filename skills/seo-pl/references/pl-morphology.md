# Polish language and keywords

## Why this matters

Polish nouns, adjectives and city names change form by case (przypadek): seven
cases, singular and plural. People search in whatever form fits their sentence,
so one topic produces many keyword strings:

| Nominative (base) | Common search forms |
|---|---|
| buty damskie | butów damskich, buty damskie na zimę, butach damskich |
| fryzjer Kraków | fryzjer w Krakowie, fryzjer Kraków Podgórze, fryzjerzy Kraków |
| kwiaciarnia Warszawa | kwiaciarnia w Warszawie, kwiaciarnie Warszawa, kwiaty z dostawą Warszawa |

Google understands that these are related, but not perfectly, and it still
rewards a page whose title, H1 and text use the forms people actually type.
A generic tool counts each form as a separate keyword and either inflates the
keyword list or misses that the page already covers the topic.

## What to check

1. **Group before you count.** Run `"${CLAUDE_PLUGIN_ROOT}/scripts/seo-pl" run pl_keyword_forms.py` on any keyword
   list. Report topics (groups), not raw strings. One page per topic group,
   not one page per inflected form; separate pages for "buty damskie" and
   "butów damskich" compete with each other (cannibalisation).
2. **Natural forms on the page.** The title and H1 can use the base form, but
   the body text, subheadings and image alt texts should include the
   inflected forms that GSC shows people use, written naturally. Forcing
   "fryzjer Kraków" into a sentence instead of "fryzjer w Krakowie" reads as
   spam to Polish readers and to Google.
3. **City-name cases on location pages.** Location pages and local titles
   should use the locative case for "in" (w Krakowie) and the genitive case for
   "from / near" (z Krakowa, okolice Krakowa). Check the table below. Wrong
   forms ("w Kraków") are a visible quality problem.
4. **Diacritics in URLs.** Slugs should transliterate Polish letters
   (ą→a, ć→c, ę→e, ł→l, ń→n, ó→o, ś→s, ź→z, ż→z): `/kwiaty-na-slub/`, not
   `/kwiaty-na-ślub/` (which becomes `%C5%9B` when shared) and not `/kwiaty-na-b/`
   (letters dropped by a bad plugin). Use hyphens and lowercase. The script
   flags non-ASCII, uppercase and underscores in the slug.
5. **Diacritics in content.** Text must keep its diacritics. A page written
   without them ("kwiaty na slub z dostawa") looks careless to Polish readers;
   searchers often type without diacritics, but Google maps those to the
   correct forms.
6. **Polish intent words.** Use them to classify queries and plan content:

| Intent | Words |
|---|---|
| Informational | jak, co to jest, dlaczego, ile (as "how many"), poradnik, sposób na, czy warto |
| Commercial | najlepszy, ranking, opinie, porównanie, ile kosztuje, cena, cennik, tani |
| Transactional | kup, sklep, zamów, dostawa, z dostawą, promocja, kod rabatowy, na raty |
| Local | w + city (locative), blisko mnie, w pobliżu, dzielnica name, otwarte teraz |

## City-name cases (most searched cities)

| City | Locative ("w …", "in") | Genitive ("z …", "from") |
|---|---|---|
| Warszawa | w Warszawie | z Warszawy |
| Kraków | w Krakowie | z Krakowa |
| Łódź | w Łodzi | z Łodzi |
| Wrocław | we Wrocławiu | z Wrocławia |
| Poznań | w Poznaniu | z Poznania |
| Gdańsk | w Gdańsku | z Gdańska |
| Szczecin | w Szczecinie | ze Szczecina |
| Bydgoszcz | w Bydgoszczy | z Bydgoszczy |
| Lublin | w Lublinie | z Lublina |
| Białystok | w Białymstoku | z Białegostoku |
| Katowice | w Katowicach | z Katowic |
| Gdynia | w Gdyni | z Gdyni |
| Częstochowa | w Częstochowie | z Częstochowy |
| Radom | w Radomiu | z Radomia |
| Toruń | w Toruniu | z Torunia |
| Rzeszów | w Rzeszowie | z Rzeszowa |
| Kielce | w Kielcach | z Kielc |
| Gliwice | w Gliwicach | z Gliwic |
| Olsztyn | w Olsztynie | z Olsztyna |
| Opole | w Opolu | z Opola |
| Sopot | w Sopocie | z Sopotu |
| Zielona Góra | w Zielonej Górze | z Zielonej Góry |

For a city not listed, check the form in a dictionary (sjp.pwn.pl) rather than
guessing; plural city names (Katowice, Kielce, Gliwice) and adjective-noun
names (Zielona Góra) inflect in ways that are easy to get wrong.

## Ready-to-paste fix pattern

When a location page uses the wrong form, give the corrected title, H1 and a
first paragraph:

```
Title: Kwiaciarnia w Krakowie – kwiaty z dostawą tego samego dnia | Nazwa
H1:    Kwiaciarnia w Krakowie
Intro: Dostarczamy kwiaty w całym Krakowie i okolicach Krakowa: …
```
