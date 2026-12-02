# Wikidata dla artykułów pl.wiki — opisy i batche QuickStatements

Zasada nadrzędna (preferencja użytkownika): agent NIE tworzy i NIE edytuje encji Wikidanych samodzielnie — przygotowuje pliki `.qs` do odpalenia przez użytkownika w QuickStatements (https://quickstatements.toolforge.org). Wszystkie QID-y weryfikuje się przed użyciem.

## Składnia QuickStatements — składnia pipe, NIE tab+link=

**Używaj wyłącznie składni pipe-delimited z właściwościami referencyjnymi w linii:**
```
CREATE
LAST|P31|Q75880299|S854|"https://www.gov.pl/web/..."|S813|+2026-10-16T00:00:00Z/11
LAST|P17|Q36|S854|"https://..."|S813|+2026-10-16T00:00:00Z/11
pl"Program polskiej energetyki jądrowej"|S854|"https://pl.wikipedia.org/wiki/..."
en"Polish Nuclear Power Programme"|S854|"https://en.wikipedia.org/wiki/..."
LAST|Len"Program polskiej energetyki jądrowej"|Den"rządowy program wieloletni ..."
LAST|Pen"rządowy program wieloletni i dokument strategiczny ..."|Den"rządowy program wieloletni ..."
```

**Pułapka (kosztowała błąd „Attribute value is missing"):** składnia tab-delimited z parametrem `link=` przy wartości-URL (np. `P856<TAB>https://...<TAB>link=...`) psuje parser — zwraca pusty value dla P856 i całego claimu. Składnia pipe z wartością w cudzysłowie przechodzi. Dotyczy też batchy „fix" dla istniejących encji.

- Każde twierdzenie musi mieć referencję: `S854|"<url źródła tezy>"|S813|+<RRRR-MM-DD>T00:00:00Z/11` (data dostępu).
- Daty: `+2014-01-28T00:00:00Z/11` (precision 11 = dzień), `/9` = miesiąc, `/7` = wiek? nie — `/9` lat lat... precyzje: 11=dzień, 10=miesiąc, 9=rok, 6=dziesięciolecie. Dla samego roku użyj `+2036T00:00:00Z/9`.
- Sitelinki: `pl"Tytuł artykułu"|S854|...`, `en"Title"|S854|...`.
- Usunięcie claimu: `Q12345<TAB>P101<TAB>Q11660` z prefiksem `-` w składni pipe: `-Q141740609|P101|Q11660`. (W składni pipe usuwanie: `-Q...|P...|Q...`.)

## Ograniczenie LAST — spinki idą do drugiego batcha

`LAST` działa jako **podmiot** wierszy po `CREATE` w tym samym batchu, ale NIE jest rozwiązywalny jako **wartość** claimu (np. `Q12345|P361|LAST` — „elektrownia jest częścią programu” — zwraca „No last item available”).

**Poważniejsza pułapka: batch z LAST bez CREATE w tej samej partii rozwiązuje LAST na OSTATNIO UTWORZONY element — dowolny, stary, niezwiązany.** Objaw: wszystkie etykiety, opisy, aliasy i claimy (w tym self-loop P361→self) lądują na obcej encji, a druga etykieta w tym samym języku **cicho nadpisuje** pierwszą. Zanim odpalisz batch z LAST, upewnij się, że (a) włączony jest tryb „Create entities” w QS (bez uprawnienia CREATE po cichu nie działa), (b) batch zawiera CREATE jako pierwszą linię, (c) partia „create” nie jest sklejona z partią „fix” na istniejącej encji. Po każdej partii sprawdź podgląd: czy LAST wskazuje nowy QID.

**Naprawa zanieczyszczonej encji — etapami, nie jednym batchem:** (1) usuń obce etykiety/opisy/claimy (`Q|Len|""`, `-Q...`), (2) przywróć wartości oryginalne, (3) dopiero potem CREATE nowego elementu we własnej partii, (4) sitelinki na końcu, po publikacji haseł. Przed pisaniem naprawy pobierz stan żywy encji (`Special:EntityData/Q....json`) i pisz batch wyłącznie na różnicę.

**Sprawdzaj etykietę każdego QID, zanim użyjesz go w claimie — nigdy z pamięci.** `Special:EntityData/<QID>.json` → labels/en. Przykład pułapki: Q2098205 to organizm, nie „language model”; klasa „legal form” nie nadaje się na klasę „klasa modeli”. Dla klasy nowego konceptu bierz dwie uzupełniające się klasy (np. machine learning model + language model) zamiast jednej zbyt ogólnej (software).

## P856 — tylko strona WŁASNA podmiotu, nie blog dla klasy

P856 (official website) łączysz z encją tylko wtedy, gdy strona należy do podmiotu opisywanego przez encję. Blog producenta jest źródłem faktów o JEGO produkcie (element konkretnego modelu: tak; element klasy/ramy: nie — „oficjalna strona” klasy nie istnieje). Procedura: nie dodawaj P856 do encji-klasy; P575 (data pierwszego wydania) z referencją zastępuje kategoryczne przypisanie strony.

Procedura:
1. Batch 1: `CREATE` + wszystkie twierdzenia, w których encja jest podmiotem.
2. Po odpaleniu batcha użytkownik dostaje QID nowej encji w podglądzie.
3. Batch 2 (spinki, reverse-linki na sąsiednie encje): napisz z placeholderem `QNEW`, przekaż użytkownikowi do podstawienia QID-u przed odpaleniem. Nie licz, że `LAST` z batcha 1 przejdzie.

## Modelowanie klasy (P31) nowego tematu

Dla wariantu/rozwinięcia istniejącego systemu (X → X+) dodaj `P1889` (different from) → encję wersji bazowej — rozgranicza encje przy późniejszych wyszukiwaniach i zapobiega scalaniu. Zanim encję wariantu stworzysz, grepnij encję bazową pod kątem tokenu wariantu: jeśli encja bazowa już go opisuje (alias lub claim), osobna encja jest niepotrzebna.

**P1889 tylko dla par wariant–baza; relacja część–całość to P361.** Zanim dodasz P1889, rozstrzygnij, czym nowa encja jest wobec nadrzędnej: wariantem (X+ wobec X — wtedy P1889 jest trafione) czy składnikiem/podukładem (wtedy P361, zwykle w batchu 2 z QNEW; P1889 byłby błędny, bo sugeruje pomylenie dwóch wariantów, a nie podległość). Sprawdź też stan encji nadrzędnej: jeśli nie ma P1889 i nie jest siostrą-wariantem, dodawanie P1889 w obie strony nic nie wnosi.

Nie wymyślaj klasy. Znajdź istniejącą encję tego samego typu (z sitelinkami) i skopiuj jej P31, albo przeszukaj analog: `action=wbgetclaims&entity=Q...&property=P31`. Przykłady zweryfikowane: narodowy program energetyczny → Q75880299 (*energy policy by country or territory*, wzór: National Energy Policy of Nigeria); artykuł typu „X w Polsce" (aspekt kraju) → Q74817647 (*aspect of a geographic region*, wzór: Science and technology in Germany). NIE używaj całkiem nowych klas bez sitelinków (np. Q130472575 government policy) — słabo się walidują. Akceptowalny stan to też BRAK P31: gdy żadna klasa nie pasuje (np. nazwana inicjatywa finansowa bez encji-rodzica), zostaw P31 pusty z komentarzem w batchu i uzupełnij po znalezieniu klasy — lepsze puste niż zmyślone. Zweryfikowane kształty linii (przechodzą w QS): `LAST|Lpl|"..."`, `LAST|Len|"..."`, `LAST|Dpl|"..."`, `LAST|Den|"..."`, sitelink `LAST|plwiki|"Tytuł hasła"`.

## P921 czy P971

- **P921 (main subject)** — dla artykułu o pojedynczym temacie / hasza opisowego. To domyślny wybór.
- **P971 (subject of the item)** — tylko gdy encja jest podtematem złożonego, wielowątkowego artykułu. Użycie P971 dla monolitycznego tematu to błąd (korygowany w sesji).
- P921 dodawaj z referencją S854 do dokumentu definiującego temat (np. przepis UE, statut).

## Fix batchy dla istniejących encji — najpierw stan żywy

Przed napisaniem batcha „fix" (usuń X, dodaj Y) pobierz aktualne twierdzenia encji: `action=wbgetclaims&entity=Q...&format=json`. Poprzedni batch mógł zadziałać częściowo (np. P279 weszło, P101 zostało, P921 nie doszło) — pisz batch wyłącznie na różnicę między stanem żywym a zamierzonym, nigdy nie regeneruj całego fixa „na wszelki wypadek". Stare pliki `.qs` z poprzednich sesji mogą być już częściowo odpalone.

## Opisy (PL i EN)

- Krótki, rzeczownikowy fragment, 5–12 słów, z małej litery, bez kropki, bez „jest to".
- PL opis ustawiany przez `Pen"..."` w QUICKSTATEMENTS, nie ręcznie na stronie.
- Nie stawiaj opisu w wikitekście artykułu (żaden komentarz HTML nie wpływa na Wikidane).

## Rate limit API Wikidanych

Sekwencyjne `wbsearchentities`/`wbgetentities` przy intensywnym grzebaniu dostają 429. Zaczynaj od sleep 8–10 s między wywołaniami i eskaluj do 12–15 s przy powtórnych 429 (6–8 s potrafi być za mało w serii); retry na 429, nie rezygnacja. Weryfikację dużej liczby QID-ów partuj po ~15 identyfikatorów na jedno `wbgetentities`.

**Do pełnych danych encji używaj `Special:EntityData/<QID>.json`, nie `action=wbgetentities&ids=...&props=claims`** — ta kombinacja parametrów potrafi zwrócić encję z pustą listą claimów, mimo że encja je ma (fałszywy wniosek „brak P31/P279”). Special:EntityData zwraca komplet zawsze; endpoint działa też dla nieistniejących QID-ów jako pusty `entities`.

## Weryfikacja braku encji przed CREATE

Zanim utworzysz encję, sprawdź przez `action=wbgetentities&sites=plwiki&titles=<Tytuł>&languages=pl|en|de|fr|cs&format=json`, czy artykuł ma już `wikibase_item`; dodatkowo przeszukaj Wikidata po nazwie (wbsearchentities) w kilku językach — encja mogła powstać niezależnie bez sitelinka pl.

Ta sama weryfikacja dotyczy STARYCH batchów: `.qs` leżący w workspace może być już odpalony (encja istnieje z sitelinkiem pl) albo nieaktualny wobec stanu żywego — przed każdym odpaleniem porównaj każdy CREATE-batch z `wbgetclaims`/`wbgetentities` i usuń przestarzały plik, zamiast go regenerować. Odpowiedź `wbgetentities` z `sites=`/`titles=` zwraca dla nieistniejących tytułów klucze-placeholdery (`-1`, `-Q...`) — filtruj klucze zaczynające się od `-`, inaczej pusty wynik odczytasz jako „brak encji” albo odwrotnie.

## Nowy artykuł na istniejącej encji — batch sitelinków dostarczany z draftem, odpalany PO publikacji

Gdy temat ma już encję (najczęściej przez en.wiki: `prop=pageprops` → `wikibase_item`, potem kontrola `wbgetentities`), NIE twórz nowej — przygotuj mały fix-batch dodający do istniejącej encji sitelink plwiki, etykietę `Lpl` i opis `Dpl`, każde z refem S854 na publikowany artykuł i S813 na datę dostępu:

```
Q12345678|plwiki|"Tytuł hasła"|S854|"https://pl.wikipedia.org/wiki/Tytuł_hasła"|S813|+2026-11-20T00:00:00Z/11
Q12345678|Lpl|"Tytuł hasła"|S854|"https://pl.wikipedia.org/wiki/Tytuł_hasła"|S813|+2026-11-20T00:00:00Z/11
Q12345678|Dpl|"opis rzeczownikowy 5–12 słów"|S854|"https://pl.wikipedia.org/wiki/Tytuł_hasła"|S813|+2026-11-20T00:00:00Z/11
```

- Konkretne QID zamiast `LAST` — encja istnieje, więc nie ma `CREATE` ani problemu z rozwiązaniem LAST.
- Sitelink plwiki jest poprawny dopiero po publikacji hasła — dostarczaj batch razem z draftem z wyraźną instrukcją „odpać po publikacji”; odpalany przed publikacją wygeneruje błąd (sitelink na nieistniejącą stronę).
- `Dpl` pisz według reguł opisów (rzeczownikowy fragment, 5–12 słów, mała litera, bez kropki); plik `.qs` nazywaj po haśle (`<Hasło>.qs`), nie po sesji.

## Pierwszy sitelink tworzy nagą encję — wzbogac ją ręcznie po publikacji

Opublikowanie nowego hasła i dodanie sitelinka tworzy encję AUTOMATYCZNIE — i jest ona pusta: zero claimów, zero etykiet, zero opisów (`wbgetentities` zwróci wyłącznie sitelink). Nie zakładaj, że „skoro encja istnieje, jest kompletna”. Po publikacji: QID nowej encji znajdź przez `action=query&prop=pageprops` na świeżo utworzonym artykule (pole `wikibase_item`), sprawdź stan (`wbgetentities&ids=Q...&props=claims|labels|descriptions`), po czym dostarcz użytkownikowi mini-batch wzbogacający: `Q...|Lpl|"..."`, `Q...|Dpl|"..."`, `Q...|P31|<klasa>|...`, `Q...|P921|<temat>|...` — każde z S854/S813. Klasę (P31) dla hasła-tematu bierz z pokrewnych istniejących encji (sprawdź P31 najbliższej siostry tematycznej i skopiuj wzorzec), nie wymyślaj nowej. Wariant alternatywny: zamiast nagiej encji — scalenie z istniejącą encją tematyczną przez przeniesienie sitelinka (wybór: nowa encja daje przestrzeń na przyszłe hasła-szczegóły, scalenie ładuje wszystkie claimy encji nadrzędnej).

## Dwa hasła PL do jednego tematu — dwie encje (limit sitelinków)

Jedna encja Wikidanych przenosi **tylko jeden sitelink z danej wersji językowej**. Jeśli planujesz hasło-szczegół i hasło nadrzędne (np. konkretny projekt prawa + kategoria koncepcji, do której należy), każdy z nich potrzebuje WŁASNEJ encji — nie da się podpiąć obu polskich artykułów pod jeden QID. Rozstrzygaj to PRZED pisaniem batchów: istniejąca encja tematyczna (np. koncepcja) bierze sitelink hasła nadrzędnego; nowy element dla projektu bierze P361 (part of) → encję nadrzędną i własny sitelink. Stary `.qs` przygotowany dla innego mapowania („EU Inc. = 28th regime”, bo tak brzmiały aliasy) trzeba przepisać po zmianie decyzji — alias na encji nadrzędnej nie zastępuje osobnej encji dla hasła-szczegółu.

## Aliasy potrafią pokrywać nazwę — sprawdzaj je, nie tylko etykiety

`wbsearchentities` po kilku wariantach pisowni (z kropką, bez, z łącznikiem) może nie pokazać encji, którą w rzeczywistości masz — nazwa potrafi siedzieć w **aliasach** (własność mul) zamiast w etykiecie. Zanim uznasz, że tematu nie ma, pobierz encję kandydującą i zgrepuj całość (`Special:EntityData/<QID>.json`) pod kątem nazwy w aliasach. Jeśli alias już pokrywa nazwę projektu, osobna encja zwykle nie jest potrzebna — chyba że masz dwa hasła (wtedy patrz sekcja wyżej: encja szczegółowa z P361 do nadrzędnej).
