# {{Przedsiębiorstwo infobox}} — pola i pułapki

Na podstawie rzeczywistego szablonu pl.wiki (zweryfikowane przez API).

## Pola DOZWOLONE

| Pole | Typ wartości | Uwagi |
|---|---|---|
| `nazwa` | string | Nazwa firmy |
| `nazwa oryginalna` | string | w oryginalnym języku |
| `logo` | string | `Nazwa_pliku.png` (bez `[[Plik:]]`) |
| `grafika` | string | Zdjęcie siedziby itp. |
| `opis grafiki` | string | Podpis pod grafiką |
| `państwo` | kod ISO | `POL`, `JPN`, `USA` – szablon {{państwo}} sam generuje flagę |
| `siedziba` | string | Miasto, można linkować |
| `adres` | string | Pełny adres |
| `data założenia` | string | Data |
| `data likwidacji` | string | Data |
| `forma prawna` | string | np. `[[spółka akcyjna]]` |
| `prezes` | string | Imię i nazwisko |
| `dyrektor` | string | Jeśli dotyczy |
| `przewodniczący RN` | string | Przewodniczący rady nadzorczej |
| `udziałowcy` | string | Główni akcjonariusze |
| `numer rejestru` | string | KRS lub podobny |
| `zatrudnienie` | string | Liczba, bez daty |
| `giełda` | string | **UŻYWAJ szablonu** `{{tyo|numer}}`, NIE ręcznego linku |
| `ISIN` | string | Kod ISIN |
| `symbol akcji` | string | Symbol na giełdzie |
| `rok` | string | Rok finansowy w headerze „Dane finansowe". **Tu daj przypis** `<ref name=X />` |
| `przychody` | string | Sama wartość, **bez roku i przypisu** |
| `wynik operacyjny` | string | EBIT, bez roku i przypisu |
| `wynik netto` | string | Zysk netto, bez roku i przypisu |
| `aktywa` | string | Aktywa, bez roku i przypisu |
| `kapitał własny` | string | Kapitał własny, bez roku i przypisu |
| `kapitał zakładowy` | string | Kapitał zakładowy (istnieje osobno od `kapitał własny`!) |
| `commons` | string | `Nazwa_kategorii` – wstawia link do Commons **w infoboxie** |
| `wariant flagi` | string | Wariant flagi państwowej |
| `kod mapy` | string | Do lokalizacji na mapie |
| `opis miejsca` | string | Opis punktu na mapie |
| `współrzędne` | string | Współrzędne geograficzne |

## Pola NIEISTNIEJĄCE (powodują błąd)

- `strona` / `strona internetowa` → **nie istnieją** (poprawne jest `www` — potwierdzone TemplateData 28.11.2026)
- `logo_size` → **nie istnieje**
- `image` / `caption` → **nie istnieją** (to en.wiki)
- `type` / `traded_as` → **nie istnieją**

## Wzorzec danych finansowych

```
 |rok               = 2023<ref name=Financials />
 |przychody         = 80,125 mld [[Dolar amerykański|USD]]
 |wynik netto       = 1,569 mld USD
 |kapitał zakładowy = 20,290 mld USD
 |zatrudnienie      = 117 540
```

Rok i przypis TYLKO w `|rok=`. Reszta: czyste wartości. Nazwany przypis zdefiniowany w leadzie.

## Szablony giełdowe

- Tokio: `{{tyo|numer}}` (np. `{{tyo|3382}}`)
- Nowy Jork: `{{nyse|symbol}}`
- Londyn: `{{lse|symbol}}`
- Warszawa: `{{gpw|symbol}}`

Zamiast ręcznych linków typu `[[Giełda Papierów Wartościowych w Tokio|TYO]]: 3382`.

## `commons` w infoboxie vs osobny szablon

ZAMIAST:
```
{{Commons|Seven & i Holdings}}
```

RÓB:
```
 |commons           = Seven & i Holdings
```
(w polu infoboxu)

## Spółki notowane w USA: SEC jako źródło pierwotne finansów

1. **Dokumenty: `sec.gov/Archives/edgar/data/<CIK>/…`** — 10-K (roczne), 10-Q (kwartalne, segmenty government/commercial), press release wyników jako exhibit 8-K (przychody kwartalne + prognoza FY). To źródło pierwotne, silniejsze niż Britannica/agregatory; podpinaj do sekcji finansowej i do infoboxu.
2. **Każdą kwotę zweryfikuj w XBRL API zanim wstawisz:** `https://data.sec.gov/api/xbrl/companyconcept/CIK<10-cyfrowy-CIK>/us-gaap/NetIncomeLoss.json` (albo `Revenues`, `RevenueFromContractWithCustomerExcludingAssessedTax`) — zwraca wartości per okres z formularzem; filtry: `form == '10-K'`, `end[5:7] == '12'` dla roku finansowego. Ochrona przed wpisaniem wartości z poprzedniego roku pod nowym rokiem.
3. **Przy odświeżeniu sekcji finansowej na rok X podmień infobox w TYM SAMYM edycji** (`|rok=`, `|przychody=`, `|wynik netto=`, ewentualnie `|zatrudnienie=`) — infobox renderuje się z nagłówkiem roku i stare kwoty pod nowym rokiem to błąd faktograficzny, który przechodzi przez render-check.
4. **Prognozę (guidance) zawsze formułuj jako prognozę spółki** („podniosła prognozę… do X, co odpowiadałoby wzrostowi o Y%”), nigdy jako fakt o wyniku roku.
5. Nie mieszaj okresów w jednym porównaniu (dane roczne roku X + kapitalizacja z listopada roku X+2 bez rozdzielenia zdaniami i refami).

## Znane pułapki

1. **Puste nazwane przypisy** – jeśli infobox używa `<ref name=Financials />`, definicja musi być wcześniej w tekście (leadzie). Inaczej parser zgłasza „Brak tekstu w przypisie".
2. **Duplikaty pól** – nie daj `zatrudnienie` dwa razy.
3. **Red linki** – każde `[[hasło]]` sprawdź HTTP 200. Jeśli 404 → usuń nawiasy, zostaw zwykły tekst.
4. **Relacje** – „słabnąca spółka matka" → doprecyzuj „(Ito-Yokado)".
5. **Dane finansowe w leadzie** – nie powtarzaj danych z infoboxu w tekście.
