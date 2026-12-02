# Redakcja i skracanie haseł — procedury (uzupełnienie SKILL.md)

## Skracanie z celem procentowym („skróć o X%”)
1. Zmierz prozę przed edycją: usuń `{{...}}` i `<ref...>` regexem, zsumuj znaki, wyznacz cel. Cel liczysz względem prozy sprzed PIERWSZEGO cięcia, nie wersji pośredniej.
2. Ściskaj prozę: zdania złożone → zagęszczone, dane do nawiasów, duplikaty między sekcjami usuwane. Zachowaj bezwzględnie liczby, wikilinki i definicje przypisów.
3. Gdy zagęszczanie nie domyka celu — usuwaj CAŁE tezy wraz z ich przypisami (nie gołe refy). Polecenie „skróć o X%” jest decyzją użytkownika o wycięciu tez; nie pytaj ponownie, ale wycięte fakty wylicz w meldunku.
4. Cel domykaj W JEDNYM PRZEBIEGU, ale celuj W PROG, nie pod nim: pierwszy wariant ma zostawić prozę na poziomie celu (tolerancja ok. +5 p.p.). Przestrzelenie w dół (np. −43% przy celu −30%) wymusza doklejanie tez z backupu w kilku iteracjach — kosztowniejsze niż dopięcie drugim, precyzyjnym cięciem. Wysyłanie łagodniejszego cięcia „na próbę” to strata tur, a każda pętla mnoży ryzyko osierocenia refów.
5. Po każdym cięciu rozdziel wystąpienia nazwanych refów na pełne definicje (`<ref name="x">…</ref>`) i skróty (`<ref name="x" />`): nazwa występująca TYLKO jako skrót, bez pełnej definicji w pliku, to osierocenie (błąd renderu). Pełna definicja użyta dokładnie raz jest CZYSTA. Sprawdzenie: zbiór skrótów minus zbiór pełnych definicji musi być pusty.
6. Zrób `cp`-backup wersji sprzed skrócenia (np. `/opt/data/cache/scratch/<hasło>_backup.wiki`) — cięcia bywają korygowane. Odpal verify script od nowa.
7. Zamelduj osobno % prozy i % całego pliku (aparat cytowań dominuje długość pliku).
8. Flagi „sprawdź ręcznie: interpunkcja po </ref>” w `verify_render.py` to fałszywe alarmy: skrypt flaguje każdą linię kończącą się `}}{{cytuj...}}</ref>.`, choć wzorzec `def</ref>.` (pełna definicja tuż przed kropką) jest poprawny. Autorytatywny check interpunkcji zrób regexem: `</ref>[.,;:!?]\s*<ref` (zdublowana interpunkcja między sąsiednimi refami) i ` [.,;:!?]<ref` (spacja + znak przed refem). Nie „poprawiaj” poprawnego wzorca na podstawie samej flagi.

## Poprawki dostarczone jako gotowy tekst całego artykułu
1. Porównaj wklejkę z żywą wersją (`difflib.unified_diff`). Liczba `<ref` i ogon pliku (navbox, kategorie) identyczne + różnice tylko w prozie = redakcja stylistyczna; przyjmuj bez ponownej weryfikacji każdego przypisu.
2. Każdą liczbę, przy której redaktor zmienił kontekst czasowy („do roku X” → „w roku X”), sprawdź u źródła pierwotnego.
3. Własna kontrola przed zapisem: wklejka potrafi gubić wikilinki (porównaj liczbę `[[` przed i po) i przywracać wady już naprawione (średniki w prozie — grep po stripie refów i szablonów).
4. Nadpisz plik i odpal verify script. Flagi „UNKNOWN (API flake, verify by hand)” przy QID-ach rozstrzygaj ręcznie przez `wbgetentities` (label + sitelinki) — to fałszywe alarmy sieciowe, nie błędy pliku.
