# Reguły tekstu polskiego i terminologia

## Reguły tekstu polskiego

- **Cudzysłów:** „..." (polskie zamknięte), NIE "..." (angielskie proste)
- **Zamykający cudzysłów zawsze drukarski (”).** Proste zamknięcie przy drukarskim otwarciu („X") to częsta resztka z wklejania z angielskich stron — po napisaniu cytatów grepnij wzorcem `„[^”]*"` i zamień na „”.
- **Nie cytuj w tłumaczeniu:** cudzysłów przypisuje mówiącemu dosłowne słowa — streszczenie obcojęzycznej wypowiedzi zapisuj bez cudzysłowu („cytat w tłumaczeniu” to przypisanie słów, których autor nie wypowiedział).
- **Masowa konwersja cudzysłowów programowo — tylko proza.** Regex `"`→`„`/`”` odpalony na całym pliku trafia też w atrybuty (`<ref name="x">`, `{{...|name="x"}}`) i rozłącza definicje refów („Brak tekstu w przypisie”). Po konwersji przywróć `name="…"` do prostych cudzysłowów i sprawdź bilans definicji refów vs skrótów, zanim uznasz konwersję za skończoną.
- **Myślniki (en-dash, U+2013):**
  - **DOZWOLONE w:** definicji w leadzie (`'''Termin''' – definicja`), podpisach grafik, punktach list wypunktowanych `* tekst – opis`, zakresach lat (1981–2011), tytułach cytowanych źródeł.
  - **ZABRONIONE w:** łączeniu zdań/zdań składowych w tekście głównym. Zamiast myślnika między klauzulami używaj kropki (nowe zdanie) lub przecinka (średnik też jest zabroniony – patrz reguła o średnikach). Źle: `technologii – czego przykładami są...`. Dobrze: `technologii. Ich przykładami są...`.
  - **Wtrącenia w zdaniu składaj półpauzą ze spacjami ` – ` (U+2013); długiej pauzy ` — ` (U+2014) nie używaj w prozie.** Em-dash to kalka z angielskiej typografii, którą recenzenci pl.wiki wyłapują jako błąd językowy. Powyższe „ZABRONIONE” dotyczy łączenia klauzul głównych, nie wtrąceń.
  - **NIE myl z hyphenem (-)** – en-dash jest dłuższy.
- **Lead:** `'''Termin''' – definicja` – to JEDYNY wyjątek, myślnik w leadzie jest dozwolony i standardowy.
- **Pogrubienie w leadzie: tylko tytułowy termin.** `'''Termin''' – definicja` to jedyne pogrubienie w leadzie. Nie wyróżniaj '''boldem''' fraz w środku zdań leadu (osie podziału, nazwy kategorii, kluczowe pojęcia) — emfaza nieencyklopedyczna; akcentowanie realizuje składnia zdania, nie czcionka. W listach wypunktowanych pogrubienie nazwy pozycji na początku punktu jest dopuszczalne.
- **Pogrubienie w wikitekście to `'''tekst'''`, nie `**tekst**`.** Markdownowe gwiazdki przeniesione z draftów `.md` (lub z odpowiedzi asystenta) renderują się na pl.wiki DOSŁOWNIE — user widzi „rozwalone pogrubienie”. Treść przenoszoną z markdownu konwertuj do wikitekstu (`**x**` → `'''x'''`, `*x*` → `''x''`), a przed oddaniem pliku `.wiki` grepnij go pod kątem `**` i nagłówków `#` — w wikitekście istnieją tylko `==`/`===`.
- **Tytuły sekcji:** muszą brzmieć naturalnie po polsku. Unikaj dosłownych kalk z angielskiego, zwłaszcza z użyciem „wielokrotnego użytku" jako przydawki przed rzeczownikiem:
  - Źle: `=== W pełni wielokrotnego użytku ===` (brzmi jak tłumaczenie „Fully reusable")
  - Dobrze: `=== Pełna odzyskiwalność ===` 
  - Źle: `=== Częściowo wielokrotnego użytku ===` (brzmi sztucznie)
  - Dobrze: `=== Odzyskiwalność częściowa ===`
  - W treści zdań „wielokrotnego użytku" jest OK jako określnik po rzeczowniku, np. „rakieta nośna wielokrotnego użytku" – ale nie jako przydawka przed nim w nagłówku sekcji.
- **Średniki:** NIGDY nie używaj średnika (;) w tekście encyklopedycznym – łącz zdania kropką lub spójnikiem („X; Y” → „X. Y”). Wyjątek: „;” jako separator parametrów wewnątrz szablonów (np. w `{{cytuj}}`). To twarda reguła użytkownika — przed publikacją sprawdź średniki w prozie: najpierw wyciąj wszystkie `{{...}}` (regexem `\{\{[^{}]*\}\}`), bo parametry szablonów legalnie zawierają „;” — grep po surowym pliku daje same fałszywe alarmy, po których przestajesz patrzeć.
- **Autorzy w cytowaniach:** oddzielaj przecinkiem, NIE średnikiem
  - Poprawnie: `autor=Jan Kowalski, Anna Nowak`
  - Niepoprawnie: `autor=Jan Kowalski; Anna Nowak`
- **"i inni" w cytowaniach:** unikaj. Używaj tylko nazwiska pierwszego autora (np. `autor=Heribert Kuczera`, a nie `autor=Heribert Kuczera i in.`). {{cytuj}} automatycznie doda „i in." jeśli podasz więcej niż 5 autorów średnikami – ale w przypadku 2-3 autorów wypisz ich wszystkich.
- **Każde zdanie z faktem wymaga przypisu.** Nie wystarczy, że akapit ma jeden przypis na końcu – każde twierdzenie merytoryczne musi mieć własny `<ref>`. Zdania bez przypisu odbierane są jako nieencyklopedyczne, a o firmach jako promocyjne („reklama").
- **Wzory i wyrażenia matematyczne w artykułach naukowo-technicznych wstawiaj jako wydzielone bloki wcięte** (linia zaczynająca się od `: `), nie wplecione w prozę — jedno równanie na linię, w kolejności wyprowadzenia; inline w prozie tylko pojedyncze symbole (P(Y\|X), w<sup>T</sup>φ). Zbiory i przestrzenie definiuj przy pierwszym użyciu wzoru (np. `D = {(xᵢ; yᵢ)}, xᵢ ∈ Rⁿ, yᵢ ∈ Y`).
## Precyzja terminologiczna — pułapki przy tłumaczeniu haseł technicznych

Przy tłumaczeniu artykułów technicznych z en.wiki na pl.wiki: pełna tabela fałszywych odpowiedników (astronautyka/inżynieria) w `references/terminologia-techniczna.md` — kluczowe: wahadłowiec to system orbitalny, nie rakieta nośna; booster → dopalacz; stopień → człon; reusability → odzyskiwalność.

**Zasada ogólna:** jeśli tytuł sekcji lub zdanie brzmi jakby było przetłumaczone słowo w słowo z angielskiego (zwłaszcza z długą przydawką przed rzeczownikiem: „w pełni wielokrotnego użytku rakieta”), to znaczy że jest niepoprawne po polsku. Przepisz je tak, by brzmiało naturalnie.

### Nazwiska i terminy obce
- **Nazwiska obce zostaw w oryginalnej pisowni, nie polonizuj „z ucha”** — niemieckie ß to „ss” (Fuß, nie „Fuś”); jeśli polska transkrypcja jest konieczna, bierz ustaloną konwencję, nie fonetykę.
- **Przed użyciem terminu technicznego sprawdź polski odpowiednik** — *tunable* to **przestrajalny** (nie „strojny” = „ozdobny”); pełna tabela fałszywych odpowiedników: terminologia-techniczna.md.
## Naturalny szyk polski i spójność terminologiczna

### Szyk wyrazów: unikaj kalk rosyjskich i angielskich

Polski ma elastyczny, ale nie dowolny szyk. Przy tłumaczeniu nazw pojęć złożonych pilnuj naturalnej kolejności: rzeczownik wiodący + przydawka/dopełniacz.

Realne poprawki z sesji (tworzenie hasła o „liberal international order"):
- **ŹLE:** „Liberalny międzynarodowy ład" — brzmi jak kalka (szyk dwóch przymiotników przed rzeczownikiem).
- **DOBRZE:** „Liberalny ład międzynarodowy" (Liberalny + ład + międzynarodowy).
- Analogicznie: „atlantyzm", nie „atlantycyzm".

Zasadę tę stosuj też do nazw artykułów i tytułów sekcji — jeśli szyk brzmi nie po polsku, przestaw wyrazy.

### Terminologia zgodna z istniejącymi hasłami pl.wiki

Zanim wybierzesz polski odpowiednik terminu-klucz, sprawdź, jak nazywa się istniejące hasło na pl.wiki, i bądź z nim spójny. Przykład z sesji:
- en. „international order" ma na pl.wiki hasło **„Ład międzynarodowy"** — więc w hasłach pochodnych używaj **„ład"** („liberalny ład międzynarodowy"), NIE „porządek".
- Ale rozróżnij terminy techniczne, gdzie „porządek" jest właściwe: „porządek polityczny", „porządek konstytucyjny" (terminologia Ikenberry'ego), „porządek westfalski", „porządek przymusowy". Użyj hasła-nadrzędnego („ład") dla pojęcia wiodącego, a „porządek" dla konkretnych terminów technicznych/cudzych definicji.

Zasada: **dopasuj nomenklaturę do istniejącej struktury kategorii i haseł pl.wiki; nie wymyślaj własnego odpowiednika, jeśli istnieje już przyjęty.**

Dla prawa UE terminologię bierz z polskiej wersji językowej aktu na EUR-Lex (celex + `/PL/`): oficjalne tłumaczenie stoi w treści dokumentu, a chrome strony bywa po angielsku (tytuł „- EN”) — to nie jest brak wersji PL. Kalkę medialną (np. „28. reżim” wobec oficjalnego „28. system prawny”) podawaj jako wariant, nie termin wiodący.

