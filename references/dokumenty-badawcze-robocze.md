# Dokumenty badawcze robocze (research-*.md, analizy-*.md)

Samodzielne pliki `.md` w katalogu `wiki/`, obok haseł `.wiki` — fundament merytoryczny dla klastra haseł i dokumentów strategicznych. NIE są publikowane w Wikipedii i nie podlegają jej konwencjom ({{cytuj}}, kategorie), ale podlegają rygorowi źródłowemu. Wyzwalacze: „zrób badania fundamentalne”, „zrób reverse-engineering X”, „natura mechanizmu X”. Uzupełniają dokument bazy strategicznej (`strategia-baza-maintenance.md`) — tam rejestr tez strategicznych, tu fundamentalna fizyka/technika pod klaster haseł.

## Format pliku

- Na górze: **konkluzja nadrzędna** (1–3 zdania) i **rejestr luk** G1, G2, … — iteruj po kolei; domknięta luka znika z rejestru, nowa przybywa.
- **Każda liczba**: albo z cytowanego źródła (z datą dostępu), albo obliczona własnoręcznie — oznaczona `[ob.]` z pokazaną metodą i danymi wejściowymi. Nie ma trzeciej opcji; liczba „z pamięci” nie wchodzi do pliku.
- Twierdzenia rozgraniczaj na trzy statusy: model naukowy / dokumentacja przemysłowa / deklaracja firmy (najczestsze-bledy.md §64) — mieszanie daje fałszywą precyzję. Hipotezy historyczne podawaj z atrybucją („hipoteza X wg Y”), nie jako fakt.
- Styl: pełne zdania, nagłówki tematyczne, sekcja źródeł na końcu z datami weryfikacji. Teza bez pokrycia = usuń albo zweryfikuj przed iteracją — plik badawczy nie może zawierać większej niepewności niż hasło, które z niego wyrośnie.

## Metodologia

- **Dedukcja ponad eksperyment:** preferuj obliczenia z pierwszych zasad na danych literaturowych; propozycję eksperymentu/pomiaru składaj tylko, gdy brakującej wielkości nie da się wydedukować. User oczekuje wyliczenia, nie protokołu badań — „dane optymalnego urządzenia można wydedukować”.
- **Walidacja domknięciem:** kluczową wielkość policz niezależnie dwiema drogami (np. z kinetyki i z bilansu energetycznego). Zgodność = „model domknięty” (uzasadnia kolejne liczby); rozjazd = zidentyfikowana luka i temat kolejnej iteracji.
- **Jawny obraz to podłoga, nie sufit:** tajność mechanizmu nie zamyka analizy — z danych publicznych wydedukuj osiągalny zakres; brak danych jawnych odnotowuj jako fakt o jawności („brak publikacji X” ze źródłem), nigdy jako wniosek o niemożliwości.
- **„Niepewne/brak danych” to zadanie tej samej iteracji, nie notatka:** zanim napiszesz (w pliku badawczym albo w haśle), że „istnienie X jest niepewne”, zrób w tym samym cyklu web_search po realnych publikacjach i wpisz wynik z rokiem i autorami — user oczekuje znalezionych prac, nie stwierdzenia niepewności.

## Iteracja i utrzymanie

- Pliki żyją między turami jak pliki `.wiki`: odczyt od nowa przed każdą iteracją; po zmianie podbij licznik wersji i datę w nagłówku pliku.
- Nowe ustalenia po opublikowaniu pliku dopisuj jako datowane addenda (`## Addendum <data> — <temat>`) na końcu, nie przerabiając pierwotnych sekcji po cichu: ślad iteracji zostaje, a grep po nagłówku addendum pokazuje w sekundę, co i kiedy ustalono.
- Iterację seryjną prowadź cronem (`cronjob_manage`): `continuity=true`, `deliver=local`, `workdir=katalog wiki/`, `repeat` w odstępach 1–2 h. Zadanie iteracji: odczytaj pliki od nowa, znajdź tezy bez pokrycia, zweryfikuj web_searchem, dopisz, podbij wersję, krótki raport na koniec. Jedna iteracja domyka JEDNĄ lukę — nie „kosmetyka”.
- Ustalenia przechodzą do haseł przez `eksport-analiz-do-wiki.md`; zmiany w hasłach zawsze przez plik `.wiki` kanoniczny (SKILL.md), nigdy przez wklejanie z pliku badawczego.
