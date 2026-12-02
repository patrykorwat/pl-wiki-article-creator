# Workflow tworzenia artykułu

## Kolejność kroków

1. **Badanie tematu** — zbierz źródła (web_search, web_fetch).
2. **Ocena encyklopedyczności** — czy temat ma szansę zostać na Wikipedii.
3. **Wybór infoboxu** — dopasuj do typu hasła.
4. **Szkic** — lead + sekcje + przypisy.
5. **Weryfikacja przypisów** — każdy URL, każdy autor, każda data.
6. **Formatowanie** — cudzysłowy, myślniki, linki, kategorie.
7. **Podgląd** — sprawdź renderowanie (opcjonalnie) oraz wszystkie przypisy/linki/kategorie w pliku.
8. **Deliver** — gotowy wikitekst zostaw w pliku w katalogu `wiki/` i pokaż użytkownikowi do ręcznego wklejenia i zapisania na Wikipedii.

## Główna przestrzeń robocza = plik lokalny

- Cała praca nad artykułem toczy się w **jednym pliku** w katalogu `wiki/` (np. `wiki/Bechtel.wiki`) — to jest główna przestrzeń robocza, a nie brudnopis na Wikipedii (`Wikipedysta:Nazwa/brudnopis`).
- NIE używaj brudnopisów Wikipedii ani edytora WWW do pracy nad treścią. Plik lokalny jest źródłem prawdy (wersjonowanie, review, łatwy powrót).
- **Publikacja** = pokazanie gotowego pliku użytkownikowi. To użytkownik wkleja treść na Wikipedię i klika „Zapisz". Agent NIGDY nie edytuje Wikipedii przez przeglądarkę/API (hCaptcha, a przede wszystkim zasada: treść tylko do wglądu).

## Edycja istniejącego hasła (np. „aktualizuj X o to info")

Kolejność kroków, zanim cokolwiek napiszesz:

1. **Synchronizacja:** pobierz żywą wersję `action=parse&page=<Tytuł>&prop=wikitext&format=json`, NADPISUJ nią plik kanoniczny w `wiki/`. Nie edytuj starej lokalnej kopii.

Uwaga narzędziowa: `write_file` odmawia nadpisu pliku, który był czytany stronicowo (read_file z limitami — per-line truncation nie liczy się jako pełny odczyt, blokada nie znika). Obejście: zapisz nową treść przez write_file do pliku w podkatalogu `.tmp/`, potem atomowo `mv` na plik kanoniczny.
2. **Sprawdź historię zmian** przed dalszą pracą: `action=query&prop=revisions&titles=...&rvprop=timestamp|user|comment|size`. Między lokalną kopią a wersją żywą mogły wejść obce edycje (boty usuwające `link-interwiki`, poprawki interpunkcji) — dzięki temu nie odtworzysz ich przypadkiem w swojej wersji, a cudzych zmian nie uznasz za własne.
3. **Przeczytaj dostarczone źródło w całości**, potem **skrzyżuj tezę w co najmniej jednym źródłem niezależnym** (agregator i komunikat prasowy to jedno źródło powtarzane, nie dwa). Dodawaj tylko fakty zapisane w źródłach, które otworzyłeś.
4. **Nie przenoś mechaniki transakcji z PR-u jednej strony** (kwoty opcji wyjścia, pakiety akcji, warunki put/call), jeśli nie ma ich w źródle niezależnym i nie prosi o nie użytkownik. Zostaw je na żądanie.
5. **Weryfikuj linki, które dodajesz:** `curl -sL -o /dev/null -w '%{http_code}' https://pl.wikipedia.org/wiki/<Hasło>` → 200. Nowy akapit bez ani jednego `<ref>` jest gorszy niż brak akapitu.
6. Uruchom `scripts/verify_pl_wiki_article.py <plik>.wiki` i domknij zgłoszone problemy.
7. **Deliver:** wskaż ścieżkę pliku i zwięźle opisz, co doszło. Nigdy nie zapisuj na Wikipedii.

## Pozyskiwanie źródłowego wikitekstu z obcej Wikipedii

- **Nie fetchuj zwykłego URL artykułu** (renderowana strona): przy wersjach niełacińskich (zh, ja, ko, ru) ekstrakcja potrafi zwrócić wyłącznie nawigację/menu zamiast treści.
- **Pobierz surowy wikitekst przez `action=raw`**: `web_extract` na `https://<lang>.wikipedia.org/w/index.php?title=<Tytuł_URL-encoded>&action=raw` — zwraca cały wikitekst z przypisami w jednym kawałku; zapisz do pliku w scratch i czytaj stronicowanie.
- **Przypisy oryginału są gotowym materiałem źródłowym.** Zamiast szukać nowych źródeł dla przetłumaczonych tez, przenieś URL/wydawcę/datę/język z przypisów oryginału do formatu pl.wiki (inline refs, patrz references/przypisy-cytowanie.md §3.1). Zachowaj `data dostępu` z oryginału lub własną bieżącą datę po sprawdzeniu, że link żyje. Przy >10 refach wyciągnij najpierw mapę refname→metadane do `_en_<Tytuł>_refmap.json` (regex na `{{cite ...}}` przy `<ref name="...">` z RAW-a) — mapa jest kompaktowym zadaniem dla delegowanej weryfikacji (wzorzec „Scaling” w skillu wikipedia-source-verification) i trwałym artefaktem wznowienia.
- Tytuły źródeł w alfabetach niełacińskich (chińskie, rosyjskie, japońskie) zostawiaj w oryginale w przypisie — to normalna praktyka na pl.wiki.

## Obca wiki jako porównanie, nie źródło („porównaj i dopisz, czego brakuje”)

Gdy użytkownik podaje artykuł obcojęzycznej wiki do porównania z PL (lub z ustaleniami w research-*.md):

1. **Pracuj na raw wikitekście obu wersji** (patrz wyżej) i klasyfikuj każdą tezę obcego artykułu trójstopniowo: (a) już w PL (grep), (b) obecna u źródła pierwotnego → dopisz, (c) nieweryfikowalna → nie przenoś. Tłumaczenie obcej wiki nie jest źródłem — powiela artefakty oryginału i dokłada własne (przekręcone zdania, liczby spoza źródeł).
2. **Każdą liczbę z obcej wiki greppuj w zapisanych pełnych tekstach źródeł pierwotnych** zanim ją przeniesiesz. Pułapka: grep nie trafia przy przecinku dziesiętnym w tekstach niemieckich („628,3” nie pasuje do „628.3”) i przy wariantach transliteracji nazwisk (Fuß/Fuss) — szukaj kilku zapisów; brak trafień przy jednym wariancie nie dowodzi braku liczby w źródle.
3. **Sprzecznymi wartościami u dwóch źródeł podaj obie z atrybucją**, nie wybieraj po cichu (najczęstszy przypadek: wynik modelu vs ocena krytyczna) — patrz najczestsze-bledy.md §64.
4. **Odrzuty (nieweryfikowalne) odnotuj w pliku research** jako „nie przenosić bez weryfikacji” z powodem — bez zapisu następna sesja znowu potraktuje obcą wiki jako źródło.

## Gap-analysis klastra artykułów („co jeszcze brakuje na pl.wiki”)

Gdy projekt obejmuje kilka haseł wokół jednej tezy/strategii, a user pyta „co jeszcze brakuje”:

1. **Istnienie haseł — live API:** batch-check tytułów (`action=query&formatversion=2&redirects=1&titles=A|B|C`, partie po ~10–20, sleep 2 s między wywołaniami). Wypisz EXISTS/MISSING jawnie — to mapa luk, nie domysł.
2. **Rozjazd lokal vs live:** pobierz żywe wersje (`prop=revisions&rvprop=content&rvslots=main`), porównaj z plikami roboczymi (rozmiar + `difflib.unified_diff` z `n=0`), obejrzyj historię (`rvprop=timestamp|user|size|comment`). User często publikuje i redaguje na żywo między sesjami — lokalny plik bywa TYLLEJSZY niż żywy. Przed nową edycją nadpisz plik żywą wersją.
3. **Stan Wikidaty:** dla każdej encji `wbgetentities` (claims + sitelinks), dla tytułów `wbgetentities&sites=plwiki&titles=...` (filtruj klucze-placeholdery zaczynające się od `-`). Stare `.qs` w workspace sprawdź wobec stanu żywego: odpalony/przestarzały batch = usuń plik, nie regeneruj.
4. **Plan z historii sesji:** przeszukaj przeszłe sesje (session_search / state.db po wzmiankach o projekcie) — plan działania z tamtej rozmowy daje listę kandydatów na hasła. KAŻDY kandydat zweryfikuj u żywego źródła zanim go zaproponujesz — zasady higieny źródeł obowiązują też dla propozycji, nie tylko gotowych przypisów.
5. **Kolejność wg twardych terminów:** hasło z datą graniczną (wejście w życie aktu, deadline przetargu) przed hasłem „kiedyś”; terminy podaj userowi w tabeli.
6. **Follow-upy linkowe:** po publikacji nowego hasła w klastrze hasła-sąsiadzi, które wspomniały temat gołym tekstem, stają się kandydatami do wikilinka — dopisuj przy następnej edycji danego hasła, nie w spinanej serii.
7. **Kolejność publikacji w klastrze — zależnościowo:** publikuj najpierw hasło będące CELEM odsyłaczy ({{Osobny artykuł}}, „Zobacz też”), dopiero potem hasło, które je zawiera — świeży artykuł z czerwonym {{Osobny artykuł}} wygląda w przestrzeni głównej jak nieukończony i ściąga uwagi recenzentów na czerwony link zamiast na treść. Przy każdym klastrze podaj userowi jawną kolejność; przy zależności wzajemnej publikuj pierwsze hasło z mniejszą liczbą wychodzących czerwonych zależności, a czerwone linki w opublikowanym wcześniej haśle zgasną same po publikacji pozostałych — nie naprawiaj ich edycją i nie usuwaj odsyłaczy „na czas braku”.

## Wznowienie przerwanego zadania z dawnej sesji

Gdy user każe dokończyć pracę wskazując identyfikator dawnej sesji (albo sam sygnalizuje „kontynuuj”):

1. **Stan pracy = pliki robocze na dysku (`wiki/`), nie transkrypt.** Raw-y obcych artykułów (`_en_<Tytuł>.wikitext`, `_pl_<tytuł>_raw.wiki`), mapy refów (`_en_<tytuł>_refmap.json`), memo researchowe i gotowe drafty — z nich odtwórz plan, zanim cokolwiek napiszesz; plik draftu nie istnieje = przerwanie nastąpiło przed pisaniem.
2. Transkrypt dawnej sesji czytaj punktowo po ostatnie decyzje/plan (session_search po identyfikatorze sesji), nie w całości — pełny odczyt zalewa kontekst, a stan i tak leży na dysku.
3. Działaj na różnicy, nie od zera: sprawdź, które artefakty już istnieją i które etapy (raw-y, weryfikacje, QID-y, Commons) są zrobione.

## Synchronizacja repo skilla z GitHubem

Katalog skilla (`/opt/data/skills/<kategoria>/<skill>/`) jest gitem z remote `patrykorwat/*`. Gdy użytkownik prosi o „commit i push” skilla, prowadź to jak zwykłe repo wg procedury `github-commit-push`: test auth `ssh -i /opt/data/workspace/.ssh/id_ecdsa -o IdentitiesOnly=yes -T git@github.com`, sekret-skan na `git diff --cached` (nie na całym katalogu), commit z krótkim opisem, push `GIT_SSH_COMMAND="ssh -i /opt/data/workspace/.ssh/id_ecdsa -o IdentitiesOnly=yes" git push origin main`, weryfikacja że `git rev-parse origin/main HEAD` wskazują ten sam commit. Treść edytuj najpierw przez skill_manage, a dopiero potem publikuj w gicie. SKILL.md trzymaj jako kompaktowy router (zasady zawsze-obowiązujące w całości + tabela „Routing po zadaniu” + pełny indeks): nową treść kieruj do właściwego pliku tematycznego w `references/` — nowy plik zakładaj tylko, gdy żaden istniejący temat nie pasuje — i zawsze dopisz go do indeksu w SKILL.md, bo plik nieobecny w indeksie jest martwy. Gdy którykolwiek plik znowu przerośnie, zastosuj przepis podziału niżej.

## Reorganizacja: podział przerośniętego pliku na references/

1. Zaplanuj pliki z mapy nagłówków i liczby linii (`grep -n "^#\{1,3\} "` + `wc -l`); każdy nowy plik = jeden spójny zakres tematyczny.
2. Treść wycinaj skryptem per zakres linii (`'\n'.join(lines[a-1:b])` po pełnym odczycie), nie parafrazą — reguły w skillu są destylatem realnych wpadek, a parafraza gubi kwalifikatory, za które zapłacono błędem.
3. Transformacje (podniesienie poziomu nagłówka, przepisanie wskaźnika) wykonuj jako jawne `.replace()`, a weryfikuj asercją `transformacja(slice) in zapisany_plik` — asercja na surowym wycinku daje fałszywe alarmy, bo przetransformowany nagłówek nie pasuje do wzorca.
4. Numerację sekcji (3.1–3.9), na którą chodzą odwołania z innych plików, zachowaj w nowym pliku i odnotuj to w jego nagłówku; pozostałe martwe wskaźniki znajdź greppem `references/` po odwołaniach do SKILL.md i przepisz na nowe ścieżki.
5. SKILL.md zapisz od nowa jako router i zamknij pętlę: `skill_view` potwierdza linked_files, każda ścieżka w indeksie istnieje na dysku, `git status` daje userowi podsumowanie zmian.

## Skracanie na żądanie („o X%”)

1. Mierz prozę, nie plik: usuń szablony i refy regexem, licz znaki i przelicz cel z wartości wyjściowej; w meldunku podaj obie liczby (proza i cały plik).
2. Tnij najpierw powtórzenia między sekcjami, potem zagęszczaj zdania; wszystkie liczby, wikilinki i definicje refów zostają.
3. **Zatrzymaj się, gdy dalej trzeba usuwać fakty merytoryczne.** Zamelduj osiągnięty procent, wymień po nazwie fakty pozostałe do wycięcia i zostaw decyzję użytkownikowi — nie tnij sam.

## Zewnętrzny walidator przed publikacją (kilka plików naraz)

Przy serii haseł z tego samego projektu (2+) wyślij osobnemu agentowi prompt walidacyjny zamiast samodzielnie „jeszcze raz sprawdzić”. Prompt musi zawierać: (1) listę plików z dokładnymi ścieżkami, (2) kontekst merytoryczny (daty, numery, kwoty) z adnotacją „zweryfikuj, nie kwestionuj”, (3) checklistę per plik z pułapkami tego pliku, (4) wymuszony format PASS / PASS-Z POPRAWKĄ / FAIL + „NIEWERYFIKOWALNE” zamiast zgadywania, (5) żądanie diffów, nie przepisywania plików. Walidator musi dostać pełną treść wszystkich plików — brak pliku = jego sekcja to NIEWERYFIKOWALNE (zwalidował więc tylko to, co wklejone; ustal w promptcie, co jest dostępne). Wynik traktuj jak pull request review: poprawiaj u źródła (EUR-Lex, Consilium, API), nie tylko w tekście, i zaktualizuj także to, co poprawka zmienia w dokumentach nadrzędnych (np. rejestr źródeł strategii).

Gdy batch delegacji zakończy się komunikatem „owner exited before recording a terminal result”, nie re-dispatchuj zadań od zera: `delegate_task(action='continue', subagent_id=...)` wznawia konwersację dziecka z zachowanym researchem; stan roboczy (pliki draftów, wyniki pośrednie) weryfikuj na dysku, nie na deklaracji dziecka.

## Narzędzia
- `web_search` — znajdź źródła
- `web_fetch` — pobierz treść i zweryfikuj URL
- `web_search site:commons.wikimedia.org` — sprawdź pliki graficzne
- `web_search site:pl.wikipedia.org` — sprawdź czy artykuł/kategoria istnieje
- `curl` + MediaWiki API (`action=parse`, `action=query&prop=revisions`) — wersja żywa i historia zmian
