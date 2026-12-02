# Struktura artykułu i kategorie

Kompozycja hasła: kolejność sekcji, typowe sekcje wg typu hasła, kategorie.

## Struktura artykułu

### Kolejność sekcji
```
{{Infobox dopasowany do typu hasła}}   <!-- opcjonalnie -->

[[Plik:Nazwa_pliku.jpg|mały|Opis]]    <!-- opcjonalne grafiki -->

'''Termin''' – definicja jednym-dwoma zdaniami<ref name="zr1">{{cytuj|...}}</ref>.

== [Sekcja tematyczna 1] ==
Treść z przypisami<ref name="zr1" />.

== [Sekcja tematyczna 2] ==
Treść z przypisami<ref name="zr2">{{cytuj|...}}</ref>.

== Zobacz też ==
* [[powiązane hasło]]

== Przypisy ==
{{Przypisy}}

== Bibliografia ==        <!-- tylko gdy używasz książek z wglądem -->
* ...

[[Kategoria:Istniejąca kategoria]]
```

### Typowe sekcje wg typu hasła
- **Osoba:** „Życiorys", „Działalność", „Twórczość", „Odznaczenia"
- **Instytucja/placówka:** „Historia", „Działalność", „Struktura", „Siedziba"
- **Wydarzenie:** „Tło", „Przebieg", „Następstwa", „Reakcje"
- **Pojęcie/teoria:** „Definicja", „Historia", „Charakterystyka", „Krytyka"
- **Produkt/technologia:** „Historia", „Budowa/Zasada działania", „Zastosowania", „Odbiór"
- **Miejscowość:** „Położenie", "Historia", „Demografia", „Zabytki"

### „Odbiór"/„Reakcje” jako sekcja top-level, nie podsekcja etapu chronologicznego
W haśle zbudowanym z sekcji chronologicznych (transze wydań, etapy programu, roczniki) oceny ogólne — rozgłos, reakcje polityczne, oceny naukowców i sceptyków, zarzuty o jakość materiału — trzymaj w JEDNEJ sekcji top-level („Odbiór”, „Reakcje”) umieszczonej PO sekcjach chronologicznych, przed tabelami zestawieniowymi. Nie wpinaj ocen ogólnych do sekcji pojedynczego etapu „bo tam się zdarzyły”: przy dwóch+ etapach zarzut się dubluje, a czytelnik sekcji etapowej dostaje ocenę całości zamiast faktów. Sekcja etapowa zostawia wyłącznie fakty i analizy dotyczące TEGO etapu; zdanie ogólne (typu „zaczernienie danych czyni materiał nieocenialnym”), które dotyczy kilku etapów, usuń z sekcji etapowej w tej samej turze, w której przenosisz je do „Odbioru” — sama przeniesienie bez skasowania źródła zostawia duplikat, który użytkownik wyłapie.

### Lead hasła-pojęcia: definiuj przez relację do sąsiednich klas

Przy hasłach pojęciowych z AI/ML nie zaczynaj od definicji abstrakcyjnej — najpierw zdefiniuj pojęcie **przez relację do sąsiednich, znanych klas** (od czego różni się, co ma wspólnego), a definicję formalną (wzory, oznaczenia) daj dopiero potem. Schemat dla „Model decyzyjny (AI)": (1) zdanie z definicją funkcjonalną, (2) „z modelami dyskryminacyjnymi łączy je modelowanie warunkowe P(Y|X), od generatywnych — brak generowania, od klasycznych klasyfikatorów — opcje deklarowane per zapytanie", (3) dopiero formalne odwzorowanie f_θ. Czytelnik przybywający z artykułu o klasie sąsiedniej odnajduje się od pierwszego zdania. Przy okazji sprawdź, czy pojęcie-sąsiad istnieje na pl.wiki — jeśli nie, to osobna luka do wypełnienia.

### Nowe sekcje w artykułach ze schematem okresów (dekady, kadencje, ramy)
W artykule zorganizowanym wokół powtarzającego się schematu okresów (dekady, kadencje, ramy budżetowe) NOWEGO okresu nie wyróżniaj sekcją top-level, dopóki nie jest przyjęty/zakończony — sekcja top-level sugeruje status równorzędny z historycznymi. Treść o trwającym okresie wstaw jako podsekcję lub akapit w sekcji okresu bieżącego (właśnie tam czytelnik szuka aktualności); sekcję top-level dodaj dopiero po przyjęciu/wydarzeniu. Zgodnie z tym samym schematem dobierz tytuł: „Negotiations on the X” pod sekcją bieżącą zamiast „X framework (proposed)” jako sekcja — tytuł sam powinien mówić, że to stan projektowy.

### Definicja pojęcia przed użyciem; wątki pokrewne = jedna sekcja z podsekcjami (preferencja użytkownika)

Pojęcie techniczne (jednostka, miara, termin specjalistyczny) wprowadzaj sekcją lub podsekcją PRZED pierwszym użyciem liczbowym — nie w tyłek. Wątki pokrewne łącz w jedną sekcję top-level z podsekcjami === === zamiast równoległych sekcji ==: blok „Sprawność i wydajność" z podsekcjami „Jednostka…", „Wydajność maszyn", „Porównanie z…", „Skala zakładów" daje czytelnikowi jedną ścieżkę tematyczną i jeden punkt wcięcia. Test: jeśli tytuły dwóch sąsiednich sekcji top-level pasują pod wspólny nagłówek, powinny być podsekcjami.

### Zero sekcji-wskaźników typu „Szczegóły:”

Nie twórz pseudo-sekcji ani akapitów-wskaźników w formie „Szczegóły: X” / „szczegóły omówiono w haśle Y” — treść należną tematowi omawia się w tytułowanej (pod)sekcji, nawet jeśli jednozdaniowo; odesłanie robi się szablonem `{{Osobny artykuł|X}}` pod nagłówkiem albo pozycją w „Zobacz też”. Nagłówki są rzeczowe („Układ implozyjny”), nie nawigacyjne — forma „Szczegóły:” jest na pl.wiki nieakceptowalna.

## Kategorie

- Na samym końcu artykułu
- Format: `[[Kategoria:Nazwa kategorii]]`
- **Przed dodaniem kategorii sprawdź, czy ISTNIEJE na pl.wiki — tym samym batch-checkiem API co linki (`titles=Kategoria:X`, ~20 tytułów na wywołanie), bo lokalny verify_render kategorii NIE wyłapie** (czerwona kategoria renderuje się z tytułu strony dopiero na żywo). Warianty z przyrostkiem („Broń jądrowa w Polsce", „Wojskowość Polski", „Wirówki") często nie istnieją — sprawdzone zamienniki bierz z kategorii haseł pokrewnych (np. „Broń jądrowa", „Aparatura chemiczna", „Układy kontroli zbrojeń", "Wojsko Polskie"). Nie twórz kategorii-ślepej uliczki.
- Sortowanie dla osób: `{{SORTUJ:Nazwisko, Imię}}`
- Dla biogramów: `{{Kontrola autorytatywna}}` przed kategoriami
