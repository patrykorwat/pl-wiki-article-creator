# Utrzymanie bazy strategicznej (strategia-ai-europa-2026.md i podobne)

Wewnętrzna baza pod przyszłe artykuły — nie encyklopedia. Struktura: Część A (fakty: wymagane źródło pierwotne + wtórne), Część B (stanowisko autora — nie przenosić do Wikipedii), rejestr źródeł Sxx, KPI/punkty kontrolne, changelog z wersją per sesja.

## Wpinanie materiału z wywiadu/podcastu

1. Transkrybuj audio (skill `audio-transcription-cpu`); transkrypt zapisz jako `wiki/zrodla/<data>-<audycja>-<gosć>.md` z timestampami. Timestamp staje się jednostką cytowania jak strona publikacji.
2. Sekcja B-per-źródło: nowa numerowana sekcja B pod wzorem istniejących — tezy gościa + timestampy + status wiarygodności. Jedna audycja = jedna sekcja, nie rozbijaj na wiele sekcji per teza.
3. Status wiarygodności: wypowiedzi gościa są źródłem pierwotnym *samych tez*, ale twierdzenia faktograficzne o własnych projektach gościa (pozycje benchmarkowe, liczby zasobów, zainteresowanie podmiotów trzecich) to MEMO-ONLY do czasu niezależnego potwierdzenia. Cytuj tezę — nie przenoś faktu o własnym produkcie.
4. Nazwy własne z ASR: nie koryguj bez pewności. W rejestrze źródeł wypisz formy wg ASR z przypuszczalną poprawną: „X” (ASR; prawd. Y). Omyłkowa „poprawka” nazwy jest gorsza niż oznaczona forma surowa.
5. Rejestr źródeł: nowy wpis Sxx z pełną metryką (audycja, data, nadawca, gość, link audio + link strony, ścieżka transkryptu). Zasada „cytować akt, nie komunikat” działa też w stronę firm: deklaracja strony zainteresowanej ≠ fakt.
6. Changelog + data nagłówka: każda sesja dopisuje wpis zmian z numerem wersji i zakresem; data „aktualizacji” w nagłówku = data ostatniej sesji, nie data powstania.
7. Krzyżuj z istniejącymi sekcjami: konwergencja dwóch niezależnych głosów (ta sama teza u różnych ekspertów) wzmacnia istniejące KPI — w starych sekcjach odnotuj „patrz Bx.y” zamiast duplikować tezę. Napięcie między tezą bazy a głosem eksperta odnotuj w OBÓJ miejscach (raz jako odnotowane napięcie, raz jako głos).
8. Z każdej nowej sekcji B wyprowadź testowalny KPI (miernik wdrażalny), nie sam wniosek interpretacyjny.
9. **Klasyfikuj interes gościa przed ważeniem tez** — trzy klasy głosów wymagają różnych traktowań: producent/najemca (sprzedaje swoją kategorię — tezy o rynku tak, fakty o sobie MEMO-ONLY), praktyk ekosystemu (buduje swoją niszę — tezy o niszy silne, fakty o własnych wynikach MEMO-ONLY), teoretyk/akademik (bez interesu — wiarygodność wyższa, ale to interpretacja teoretyczna: wchodzi jako scenariusz ostrzegawczy z własnym KPI testującym, nie jako prognoza robocza).
10. **Lustrzane czytanie tego samego wydarzenia przez dwóch świadków** to wartość, nie konflikt do rozstrzygnięcia: odnotuj oba odczytania w swoich sekcjach („ten sam szczyt X czyta jako impuls, Y jako dowód próżni”) i stwórz KPI rozstrzygające ex post.
11. **Rejestr źródeł dziel na podsekcje tematyczne, gdy przekracza ~15 wpisów** — każda z dopiskiem „(dodano <data>)”; oś A0 przyjmuje też wiersze-zapowiedzi („zapowiedziane”, „planowane”) i wiersze zmian terminów, nie tylko rozstrzygnięcia. Data nagłówka bazy może być złożona: „stan na X (dodatki Y — Z.11.2026)”.

## Rodzina dokumentów strategicznych: baza → towarzyszące → aneksy

Gdy teza bazy dorasta do własnego dokumentu, trzymaj w `wiki/` hierarchię: dokument bazowy (analiza) → dokument towarzyszący (wykonawcze rozwinięcie jednej sekcji) → aneks researchowy (weryfikacje liczbowe). Każdy dokument w nagłówku wskazuje dokumenty nadrzędne i sekcję, z której wyrasta. Aneks researchowy NIE trafia na pl.wiki (własne obliczenia = OR) — kondensat encyklopedyczny wychodzi wyłącznie z faktów już opublikowanych w dokumentach źródłowych. Linkuj obustronnie (sekcja w bazie → dokument towarzyszący; dokument → sekcja nadrzędna), by przy zmianie tezy w bazie wiedzieć, które dokumenty zsynchronizować.

## Pułapki

- Nie podawaj przyszłych głosowań/wyborów terminów jako faktów — artykuł/kandydatura pisana przed terminem wymaga natychmiastowej poprawki. Odnosi się to także do sugestii wiki: nie twórz hasła przed rozstrzygnięciem, jeśli nie przetrwa tygodnia.
- Nie nadpisuj sąsiednich dokumentów bazowych — edytuj tylko plik bazy.
- Kwoty i limity: gdy komunikat prasowy różni się od aktu prawnego, do cytowania bierz akt; rozbieżność flaguj w tekście bazy.

## Gap-check pl.wiki przed sugestią „czym się zająć”

Jeden batchowy call API (do 50 tytułów na raz):

```
https://pl.wikipedia.org/w/api.php?action=query&format=json&prop=info&inprop=url&redirects=1&titles=A|B|C
```

- `missing` = brak hasła; `length` + `touched` = rozmiar i świeżość istniejących (dotknięty niedawno = ktoś już pracuje, nie dubluj).
- `redirects=1` rozwiązuje przekierowania server-side — nie parsuj ich ręcznie.
- Rankuj sugestie: (a) rozbudowa żywego hasła ze zweryfikowanym materiałem — najwyższy stosunek pracy do efektu; (b) nowy artykuł na twardym, podwójnie źródłowanym materiale; (c) nowy artykuł czekający na wydarzenie — odłóż do rozstrzygnięcia; (d) biogram przy źródłach od strony zainteresowanej — WP:BAD + ryzyko COI, odłóż do niezależnego pokrycia.
- Rozróżnienia pojęciowe (np. Factory vs Gigafactory) porządkuj w istniejącym haśle-wieszaku, nie w osobnych stubach.
- Gdy PL istnieje jako kondensat hasła EN, którego wersję EN sam utrzymujesz: `references/pl-en-mirror-sync.md` (rozjazd przez API, kolejność poprawek, soft-404 na gov.pl, format dostarczenia).

## Tryb ekspansji (cron agent bazy)

Gdy cel crona jest ekspansywny („rozpychanie się”, budowa przyczółka pokrycia), projektuj prompt i ledger tak:

- **Każdy przebieg = mierzalny przyrost**: nowy szkic `.wiki` (verify exit 0) albo realna rozbudowa żywego hasła o zweryfikowany fakt. Wpis „brak zmian” = porażka przebiegu: zapisz w ledgerze przyczynę i popraw kolejkę, nie powtarzaj schematu.
- **Kolejka ekspansji w ledgerze, nigdy pusta**: rankingowe wiersze „tytuł | front | status (missing / szkic gotowy / żywe-do-rozbudowy / research-notability) | priorytet (widoczność × realność źródeł)”. Przebieg bierze 1–2 najwyższych; pusta kolejka wymusza gap-analysis (min. 5 pozycji) w tym samym przebiegu.
- **Fronty naprzemiennie**: np. front A (strategia UE/PL) i front B (ekosystem krajowy: biogramy, instytucje, modele) — w każdym przebiegu co najmniej jeden; nowy kandydat na biogram przechodzi check notability PRZED szkicem (biogram wywalony w PAF szkodzi całemu frontowi).
- **Agresywność = tempo i pokrycie, nie łamanie zasad**: rygor źródłowy i NPOV to zabezpieczenie zdobyczy (hasło usunięte w PAF = strata terenu i tempo w plecy), nie hamulec.
- **Pivot EN per temat, kryterium zysk**: hasło EN zakładaj/rozbuduj, gdy daje korzyść (widoczność międzynarodowa, backlink do pl, indeksowanie) — także dla tematów krajowych. Brak hasła EN przy ważnym temacie PL = luka do domknięcia, nie „poza zakresem”.
- **Redesign crona bez jego przebudowy**: agent czyta swój plik promptu (np. `cron-wiki-ai/PROMPT.md`) co przebieg — zmianę celów wprowadzasz edycją tego pliku + zaseedowaniem kolejki w ledgerze (`STATE.md`); nie trzeba przerejestrowywać joba. Lokalizację promptu i workdir joba znajdziesz przez list crona.
- **Publikacja poza agentem**: prompt trzyma twardy zakaz zapisów na wiki — publikuje user; agent dostarcza gotowe, zweryfikowane szkice do decyzji.
