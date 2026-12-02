# Barometr anty-slop — jak pisać rozbudowy i aktualizacje haseł

Dotyczy WSZYSTKICH aktualizacji żywych haseł i nowych szkiców. Problem powtarzający się w praktyce: treść faktograficznie poprawna, ale forma to changelog/release notes — akapit-dopisek na końcu sekcji, oś chronologiczna „premiera X.11, dodano funkcję Y, benchmark +N pp wg twórców". Takie dopiski brzmią jak komunikat prasowy wklejony do encyklopedii i są pierwszym celem usunięcia przez innych edytorów.

## Reguły twarde

1. **Stan rzeczy, nie delta.** Opisz obecny stan (obowiązujący harmonogram, aktualna wersja, obecne funkcje). Zmianę historyczną nazywaj tylko wtedy, gdy ma znaczenie encyklopedyczne — i jedną frazą („harmonogram zmieniło rozporządzenie X"), nie narracją „wcześniej było A, teraz jest B, ponadto dodano C, odsunięto D".
2. **Zakaz słownika changelogu** w prozie: „dodano", „udostępniono", „zapowiedziano", „odbyła się premiera", „ponadto", „aktualizacja wprowadziła". Wersję produktu podaj w infoboxie i jednym zdaniu opisującym stan, nie listę premier.
3. **Integracja strukturalna.** Nowa treść trafia do właściwej (często nowej, podtytułowanej) sekcji i jest redagowana razem z istniejącą prozą. Nigdy: akapit doklejony na końcu sekcji „bo tam pasowało chronologicznie". Jeśli sekcja ma listę harmonogramu — popraw elementy listy, nie dopisuj prozy, która je duplikuje.
4. **Proporcja zdania.** Jedno zdanie = jedna teza; maks. 1 nawias wyjaśniający na zdanie. Akapit >5 zdań z 3 datami i 2 nawiasami to sygnał rozdziału na podsekcje.
5. **Benchmarki i superlatywy producenta** („+16–45 pp wg twórców", „największa runda", „ekstremalnie szybki") tylko z niezależnym źródłem wtórnym, które samo podaje liczbę; inaczej pomiń. „Wg twórców" w tekście = reklama.
6. **Off-topic z akta źródłowego.** Jeśli akt/komunikat zmienia też inne instrumenty (np. omnibus zmieniający MiFIR), nie przepisuj tego do hasła o AI — czytelnik hasła A nie potrzebuje wykazu załączników B.
7. **Self-review przed verify_render:** przeczytaj TYLKO nowy fragment, bez refów. Jeśli brzmi jak news, release notes albo notka prasowa — przeredaguj zanim uruchomisz skrypty. Test: czy zdania mają sens po 2 latach bez znajomości tego, „co się właśnie stało"?
8. **Usuwaj nieaktualne tezy całkowicie** (z poprawnym zapisem w edit summary), zamiast zostawiać obok siebie stary i nowy stan bez struktury. Treść usuniętego zdania, która jest osobnym faktem (np. „państwa członkowskie wdrażają przepisy o karach"), wraca do hasła tylko z własnym zweryfikowanym źródłem — nie „przy okazji".

## Test wzorcowy

Dobry wzorzec (AI Act, podsekcja „Nowelizacja z 2026 roku (cyfrowy omnibus)"): 4 zdania opisujące obecny harmonogram stosowania z refami EUR-Lex+EPRS, podsekcja zamiast ściany tekstu na końcu sekcji Harmonogram. Zły wzorzec: jeden akapit-changelog „opóźniło… dodała ponadto… został odsunięty… zmieniono z… na…" z off-topikowym zdaniem o MiFIR.
