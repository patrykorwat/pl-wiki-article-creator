# Eksport analiz wewnętrznych do haseł pl.wiki (dokument → hasło)

Procedura dla sytuacji odwrotnej niż spin-off z hasła (do tego `pl-wiki-spinoff-hasla.md`): temat wyciągamy z WŁASNEGO dokumentu analitycznego w `wiki/` (analiza strategiczna, strategia towarzysząca, program) i zamieniamy na hasło encyklopedyczne.

## Gate: co wchodzi do hasła, co zostaje w dokumencie

- Do hasła wchodzą wyłącznie fakty z własnym źródłem zewnętrznym na każdą tezę. Dokument bazowy jest mapą wątków i źródłem kolejności, NIE przypisem.
- Rekomendacje, warianty, szacunki kosztów, macierze priorytetów i horyzonty zostają w dokumencie — przeniesione do hasła są WP:OR/NPOV.
- Zdania bez przypisu w oryginale (en.wiki) nie przepisuj — to niescytowana synteza autorów tamtego hasła.

## Audyt OR/SYNTH przed oddaniem (obowiązkowy)

1. **Uniwersalia tylko ze źródła wprost.** Zdania typu „X wymaga Y” albo „jedyne X, które Y, to Z” pisz wyłącznie, gdy źródło wprost stwierdza wymóg/unikat; jeśli masz tylko przykład (jedno państwo wybrało dany system z podanego powodu), przeformułuj na to, co źródło mówi o konkretnym przypadku. To najczęstsza forma SYNTH w hasłach o polityce i technice.
2. **Atrybucja do aktora, nie do państwa.** Jeśli źródło cytuje osobę (prezydenta, ministra), napisz „prezydent oświadczył”, nie „Polska ogłosiła/zadeklarowała”. Przypisanie wypowiedzi osoby państwu jako całości to zniekształcenie źródła i standardowy punkt krytyki.
3. **Skanuj draft w całości pod tym kątem przed oddaniem** — obie wpadki wyglądają poprawnie w prozie i wychodzą dopiero przy recenzji.

## Klaster haseł z rodziny tematycznej

- Buduj w spójnej kolejności: status → konstrukcja → technologia → precedens państwowy (przykład: status państwa wobec broni → konstrukcja głowicy → wirówka/SWU → program RPA).
- Linki krzyżowe „Zobacz też” w obie strony między hasłami klastra.
- Zanim uznasz lukę, sprawdź warianty tytułów: odmiany, Układ/Traktat/Konwencja, forma osobowa, kwalifikator. Brak pod jednym tytułem nie dowodzi braku hasła.

## QID i domknięcie

- Po adaptacji z en.wiki pobierz QID przez `action=query&prop=pageprops` (pole `wikibase_item`) i przekaż użytkownikowi do RĘCZNEGO dowiązania sitelink pl — użytkownik robi Wikidane ręcznie, nie twórz encji.
- verify_render.py po każdej serii edycji; przy przepisywaniu zdań przez patch sprawdź, czy nie wycinasz pełnej definicji refa (patrz reguły w najczestsze-bledy.md).
- Dokumenty towarzyszące (strategia/program rozwijające dokument bazowy) pisz w konwencji dokumentu macierzystego: streszczenie → ścieżki/horyzonty → macierz priorytetów → źródła z datą weryfikacji; wszystkie kwoty jako szacunki.
