# OSINT rocznej produkcji rosyjskiego przemysłu zbrojeniowego (en.wiki refresh)

Dla haseł en.wiki o rosyjskich biurach konstrukcyjnych i producentach broni, gdzie trzon odświeżenia stanowią liczby produkcji, użycie bojowe i sankcje. Karty techniczne wyrobów i komponenty: `diu-warsanctions-weapons-data.md` (War&Sanctions). Weryfikacja sankcji u źródła pierwotnego: skill `wikipedia-source-verification` → `references/sanctions-designation-sources.md`.

## Źródła liczb produkcji (każde z własnym zakresem, atrybucja obowiązkowa)

- **Dallas (dallas-park.com)** — wycieki dokumentów zakupowych TRV-Engineering: roczne plany i realizacja Kh-101, łańcuch komponentów z Białorusi/Chin. Liczby z kontraktów, nie z deklaracji.
- **InformNapalm** (wycieki Cyber Resistance) — roczne liczby produkcji + rozbudowa zakładu; zasięg CC BY, cytuj datę publikacji.
- **RBC-Ukraine** — wywiady zastępcy szefa DIU (Skibicki): plany miesięczne, redystrybucja między typami (zawieszenia produkcji), łączny wzrost ×1,2–1,5.
- **NV (english.nv.ua)** — tabele DIU: stany magazynowe i stawki miesięczne per typ ze stanem na miesiąc.
- **gur.gov.ua (DIU)** — komunikaty „arsenał/produkcja”; zawsze zapisuj „stan na <miesiąc>”, bo dane między komunikatami się różnią.
- **RUSI i IISS PDF-y** — liczby produkcyjne w analizach; pobierz PDF i grepuj frazę zanim cytujesz (figura z PDF-a ≠ figura z abstraktu).
- **dubnapress.ru** — lokalna prasa miasta zakładu: wywiady z CEO, daty założenia, ordery, zmiany kierownictwa. Ton oficjalny — atrybucja („według dyrektora X”) obowiązkowa.
- **Frontelligence Insight** — wycieki dokumentów zakładu (hale, maszyny zagraniczne) + analiza satelitarna; publikacje częściowo płatne — cytuj tylko to, co w czytelnej części.

## Format dostarczenia (preferencje usera przy tym typie zadań)

- Sekcja gęsta w liczby roczne → **tabela `wikitable`, ref w komórce**, proza tylko na kontekst bez liczb. Na życzenie skrócenia tnij prozę o ~60–70%, nie tabelę.
- Rozbieżne szacunki tego samego roku zostaw jako dwie wartości z osobnymi refami — nie uśredniaj i nie wybieraj „prawdziwej”.
- Sekcja-podsumowanie na życzenie „tylko niebieskie linki”: **zero refów**, linki wyłącznie zweryfikowane batch-API (`action=query&titles=...&redirects=1`), brak hasła = tekst goły (np. Executive Order 14024 nie ma artykułu na en.wiki). Refy, które straciły kotwicę, usuń łącznie z definicjami z bloku refs.
- Superlatywy z nagłówków („largest ever”) nie idą do prozy bez pokrycia w treści artykułu.

## Kolejność przy przepisywaniu sekcji

1. RAW (`index.php?title=...&action=raw`) → jeden plik kanoniczny; batch-check linków jednym call-em API.
2. Tezy → źródło pierwotne (EUR-Lex CELEX HTML / Federal Register API + PDF — patrz skill weryfikacji źródeł).
3. Draft: refy nazwane definiowane W `{{reflist|refs=}}` (en.wiki odpowiednik bloku `<references>`).
4. Po każdej operacji cięcia/wstawiania: spójność defined↔used W OBIE strony (oba kierunki dają Cite error) → popraw → render-check `action=parse` na en.wiki, grep `Cite error` + `redlink=1`.
