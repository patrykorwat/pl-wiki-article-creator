# Przegląd jakościowy żywego artykułu („przejrzyj i popraw”)

Gdy użytkownik podaje URL żywego hasła z poleceniem typu „przejrzyj, popraw” bez wklejonej recenzji, zadaniem jest audyt jakości istniejącej prozy i faktów, NIE dopisywanie treści. Wyjątek: gdy user wprost zleci przepisanie z nową sekcją tematyczną („popraw/przepisz, żeby była instrukcja jak…”), dokładki SĄ zadaniem — bez zmian pozostaje rygor źródłowy: każda nowa teza z otwartego i zweryfikowanego źródła. Kolejność:

1. Pobierz wikitekst przez API do pliku kanonicznego (`action=parse&page=<Tytuł>&prop=wikitext`) i pracuj wyłącznie na nim; wklejka @url służy tylko orientacyjnie.
2. Zanim cokolwiek „naprawisz” w wklejce, sprawdź artefakty ekstrakcji: spacje po nawiasie otwierającym przy terminach w italice („( black box)”) i osamotnione słowa („ blue team”) pochodzą z ukrytych spanów renderu, nie z wikitekstu — surowy wikitekst bywa w tych miejscach poprawny.
3. Przeskanuj prozę pod kątem klas wad i popraw klasą, nie pojedynczym przykładem: zdania-monstra (>300–400 znaków z wyliczeniem wyłącznie przecinkami → rozbij na zdania tematyczne); zdania bez orzeczenia („będące kompromisem…” → „są kompromisem…”); ta sama treść w dwóch akapitach (scal przykłady w akapit definicyjny, ref zostaw przy akapicie z zachowanymi tezami); tytuł sekcji szerszy niż jej treść (sekcja tylko o jednym dokumencie nie może nosić ogólnego tytułu — precyzuj tytuł, nie dosypuj treści).
4. Zaudytuj fakty „aktualne” u źródła pierwotnego: wersje standardów przez API wydawnictwa (np. GitHub Releases), DOI przez API repozytorium (Zenodo/Crossref), format i limity egzaminów przez FAQ producenta. Liczby i wersje kopiowane między wersjami językowymi bywają po prostu przestarzałe — obecność w en.wiki nie jest weryfikacją.
5. Znormalizuj wielkość liter szablonów przypisów do {{cytuj}} (także {{Cytuj}}/{{Cytuj stronę}}), nie zmieniając pól ani name-ów.
6. Zamknij verify_pl_wiki_article.py + batch-check linków przed meldunkiem.
7. **Flagi „suspicious red links” z render-checku sprawdź, czy nie pochodzą z transkludowanego szablonu nawigacyjnego** (typu {{Części składowe samolotu}}): serwerowy render zlicza czerwone linki także wewnątrz szablonów wstawionych do hasła, choć nie należą one do prozy — zanim cokolwiek naprawisz, wygrepuj flagowany tytuł w wikitekście pliku; nieobecny w prozie = fałszywy alarm, zostaw w spokoju. Surowy output skryptu (linie `!!`) filtruj `grep -vE '^\s+!!'`, żeby widzieć podsumowanie.

Przegląd nie dokłada nowych sekcji ani źródeł; dokładki tylko, gdy poprawka ich wymaga (sprostowany fakt → ref) albo do „Linków zewnętrznych” trafia zweryfikowany, stabilny URL.

## Recenzja AI wklejona przez użytkownika = lista robocza, nie werdykt

Gdy user wkleja ocenę AI (tabela kryteriów, priorytety), traktuje ją jak zlecenie: każdy punkt zaadresuj i zamelduj osobno, punkt po punkcie. Reguły:

1. **Twarde fakty recenzji weryfikuj u źródła pierwotnego przed przyjęciem** — recenzent plausybilnie twierdzi bzdury (przypisał wypowiedź CEO innemu generałowi, widział „obniżenie wyceny” tam, gdzie źródło mówi „now values at”). Wzór poprawki bierz z recenzji, fakt ustalaj sam.
2. **Punkty wymagające nowej treści** (nowa sekcja „model biznesowy”, „konkurencja”, „struktura akcjonariatu”) nie są poprawkami warsztatowymi — wylicz je osobno jako decyzję do podjęcia, nie wnosisz bez polecenia.
3. **Zanim zaczniesz, sprawdź stan żywej wersji** — między Twoim ostatnim plikiem a recenzją hasło mogło być publikowane; pracuj na świeżym RAW.

## Redakcja akapitu a inline-definicje nazwanych refów

**Przy przepisywaniu/przycinaniu CAŁEGO akapitu wygrepuj definicje nazwanych refów siedzące inline w tym akapicie przed zapisem** — pełna definicja (`<ref name="x">…</ref>`) potrafi być wciśnięta między refy w przepisywanym tekście; wycięcie akapitu zostawia użycia `<ref name="x" />` bez definicji i render pada z „Brak tekstu w przypisie”. Ratunek: definicję wstaw ponownie inline przy pierwszym użyciu (nie do bloku `<references>`, jeśli reszta hasła definiuje inline). Verify_render to łapie — uruchom go po każdej operacji cięcia akapitu.

## Atrybucja wypowiedzi i nie-doklejanie gloss

1. **Zanim napiszesz „X powiedział/określił”, zweryfikuj mówcę w źródle** — w relacjach z uroczystości kilka osób mówi po kolei i wypowiedź CEO bywa przypisywana wojskowemu i odwrotnie; błędna atrybucja kwoty czy określenia („battle-proven”) to błąd faktograficzny, nie stylistyczny.
2. **Nie doklejaj do zdania z refem własnego wyjaśniającego ogonka** („— Palantir dostarcza wyłącznie oprogramowanie”), którego nie ma w źródle; wygląda jak wniosek encyklopedyczny, a jest syntezą — user tnie takie glossi na miejscu. To samo z przenoszeniem charakterystyki źródłowej („okrojona wersja”) bez sprawdzenia, czy nie sugeruje czegoś fałszywego o modelu biznesowym.
3. **Przytnij opisy „przez dwa lata” typu czas-nieznany do tego, co źródło pokazuje** — nie dopisuj daty końca, której body nie podaje.

