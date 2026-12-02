# Lista kontrolna — przed publikacją

- [ ] Interwiki: termin bez polskiego hasła → `{{link-interwiki|termin|Q=QID|tekst=...}}` z QID zweryfikowanym przez en.wiki `prop=pageprops` (wikibase_item) + kontrola `wbgetentities` (label + sitelinki); brak QID = zwykły tekst (verified > guessed > plain); nigdy surowy `[[:xx:]]`, nigdy parametr `en=`, zero czerwonych linków. Jeśli pl-hasło istnieje (np. [[Sandworm]]) — zwykły link, nie interwiki.

- [ ] Temat jest encyklopedyczny (ma znaczenie poza lokalnym)
- [ ] Dostępne są co najmniej 2 źródła niezależne
- [ ] Infobox dopasowany do typu hasła i wypełniony
- [ ] Każde zdanie z twierdzeniem merytorycznym ma przypis (nie tylko akapit)
- [ ] Żaden przypis nie jest pusty (`<ref name="x" />` bez treści)
- [ ] Każdy nazwany przypis (`name="x"`) ma pełną definicję przy pierwszym użyciu
- [ ] Każdy przypis to szablon `{{cytuj}}` (preferencja użytkownika 2026-10-31; pola wyłącznie z tabeli 3.2 w `references/przypisy-cytowanie.md`, bez `strony=`/`rok=`/„i inni”)
- [ ] `<ref>` przed kropką i przecinkiem
- [ ] Cudzysłowy polskie „..."
- [ ] Autorzy oddzieleni przecinkiem, nie średnikiem
- [ ] URL-e zweryfikowane (web_fetch)
- [ ] Kategorie istnieją na pl.wiki
- [ ] `{{Przypisy}}`, nie `<references>`
- [ ] Linki wewnętrzne prowadzą do istniejących artykułów (lub użyto `{{link-interwiki}}`)
- [ ] `{{link-interwiki}}` używa `Q=` (NIE `en=`), nie jest na początku artykułu, a QID zweryfikowany, że wskazuje właściwą encję (otwarto QXXXXXXXX w Wikidanych)
- [ ] Kategorie — każda `[[Kategoria:...]]` istnieje na pl.wiki (sprawdzono przez pl.wikipedia.org/wiki/Kategoria:...)
- [ ] Sprawdzono HTTP 200 dla wszystkich linków wewnętrznych (`curl -sL -o /dev/null -w '%{http_code}' 'https://pl.wikipedia.org/wiki/Haslo'`)
- [ ] Opis w Wikidanych ustawiony
- [ ] Sekcja przypisów: nagłówek `== Przypisy ==` + `{{Przypisy}}` — bez nagłówka lista przypisów spada bez własnej sekcji; nigdy `<references>`
- [ ] Po publikacji: Wikidane tworzą goły element (bez etykiet i claimów) — najpierw sprawdź, czy encja tematu już nie istnieje (możliwe scalenie zamiast nowej encji), potem ręcznie: etykieta, opis, P31, P921 i sitelink
- [ ] Brak komentarzy HTML (`<!-- ... -->`) w treści artykułu — plik zawiera wyłącznie wikikod
- [ ] Styl neutralny i encyklopedyczny
- [ ] Nie cytowano źródeł bez dostępu do treści
- [ ] Przy adaptacji z innej Wikipedii: każde przetłumaczone zdanie ma oparcie w przypisie — zdania niescytowane w oryginale rozłożone na tezy atomowe z własnymi źródłami lub usunięte
- [ ] Myślnik w leadzie – tylko w definicji `'''Termin''' – definicja`
- [ ] Brak myślników łączących zdania w tekście głównym (zastąpione kropką lub przecinkiem)
- [ ] Brak średników (;) w tekście głównym – zdania łączone kropką lub spójnikiem (sprawdź przez `grep -n ";" plik.wiki`)
- [ ] Brak czerwonych linków – każde `[[link]]` prowadzi do istniejącego artykułu na pl.wiki
- [ ] Pola infoboxu zweryfikowane z rzeczywistym szablonem (API), żadnych pól `www`, `strona` itp.
- [ ] Nazwane przypisy użyte w infoboxie zdefiniowane w treści (leadzie)
- [ ] Doprecyzowane określenia relacyjne („spółka matka (Ito-Yokado)" a nie samo „spółka matka")
- [ ] Dla firm: `giełda` używa szablonu `{{tyo|numer}}`, nie ręcznego linku
- [ ] `commons` w infoboxie, nie osobny `{{Commons}}` na dole
- [ ] Dane finansowe: `rok` z przypisem, wartości w linijkach bez dat i przypisów
- [ ] Dla {{Instytucja państwowa infobox}}: brak pola `budżet` (przeniesiony do sekcji „Zarządzanie")
- [ ] Brak osobnej sekcji „Kierownictwo" (prezes/wiceprezes są w infoboxie)
- [ ] Lead: każdy akapit ma własny przypis inline
- [ ] Lead: brak oczywistości powielających infobox („Na czele agencji stoi prezes")
- [ ] Pokrewne tematy zgrupowane (siedziba + oddziały + struktura + lista prezesów → „Zarządzanie")
- [ ] Historia: faktyczne kamienie milowe, nie lista politycznych nominacji/dymisji
- [ ] Opis struktury: faktyczne departamenty, nie „trzy piony: prezes i wiceprezesi"
- [ ] Historia i Zadania/działania nie dublują się (Historia = chronologia, Zadania = funkcje)
- [ ] Kontrowersje: proporcjonalne (nie dominują artykułu), zarzuty jako zarzuty, bez szczegółowego wyliczania jednej strony


## Walidacja zewnętrzna przed publikacją batcha draftów

Przy kilku draftach na raz (lub jednym ryzykownym) przygotuj prompt walidacyjny dla niezależnego agenta zamiast samowalidacji: (1) każdy plik osobno z checklistą (PASS / PASS-Z POPRAWKĄ / FAIL + konkretne poprawki line-fragment → zmiana), (2) pytania strategiczne (tytuł, podział haseł, kolejność publikacji, race conditions), (3) wymóg weryfikacji każdej tezy u źródła przez przeglądarkę/curl, (4) kategoria NIEWERYFIKOWALNE zamiast zgadywania. Poprawki walidatora nanosisz patchami; pliki, których walidator nie widział, oznacz jako NIEWERYFIKOWALNE — nie przyjmuj jego PASS dla treści, której nie otworzył.

## Dodatkowe kontrole (scalone z dawnego checklist.md)

- [ ] ISBN książek zweryfikowany (cyfra kontrolna; Open Library / WorldCat).
- [ ] Daty pochodzą ze źródeł pierwotnych; nie stosuj dat „około” i „prawdopodobnie” — szukaj dokładnej daty.
- [ ] Render-check wykonany: `python3 scripts/verify_pl_wiki_article.py <Plik>.wiki` + batch-check linków (patrz workflow.md).

## Pętla kompletności po edycji żywego hasła (dopisanie/rewrite)

- [ ] Balans refów: liczba otwierających `<ref` (bez samozamykających `/>`) = liczba `</ref>`; każdy skrót `name="x" />` ma pełną definicję gdziekolwiek w pliku.
- [ ] Porównanie zdań żywa wersja (raw z API) ↔ plik lokalny, po TEJ SAMEJ normalizacji obu stron: usuń refy i skróty ref, iteracyjnie zagnieżdżone szablony, wikilinki (`[[a|b]]`→`b`), `<sub>/<sup>`, NBSP, wytłuszczenia; pomiń tabele i podpisy grafik. Każde zdanie z żywej nieobecne lokalnie musi należeć do listy intencjonalnych przepisań — brak na liście = utrata treści, napraw przed publikacją.
- [ ] Druga pętla po naniesieniu poprawek: grepy unikalnej frazy KAŻDEJ poprawki → balans refów → verify_render. Plik między turami bywa cofnięty do starszego stanu (zapis ze starego bufora edytora) — grepy wykryją cofnięcie, zamiast pozwolić opublikować starą treść.
