#!/usr/bin/env python3
"""Porównanie pliku .wiki z żywą wersją hasła (pl.wiki) — „pętla kompletności”.

Użycie: python3 compare_live_local.py Plik.wiki [Tytuł]
Tytuł domyślnie z nazwy pliku (podkreślenia -> spacje).

Sprawdza:
 1. zdania wersji żywej nieobecne lokalnie (utrata treści przy edycji — bloker)
    oraz zdania nowe lokalnie (intencjonalne zmiany — do przeglądu),
 2. pełne definicje <ref name> zdublowane albo używane bez definicji,
 3. pola nazwisko=/imię= (i warianty ponumerowane) w {{cytuj}} — żywy moduł Cytuj
    odrzuca je komunikatem „Nieznane pola”, choć verify_render przepuszcza.

Kod wyjścia: 0 = czysto; 1 = braki/duplikaty/nieznane pola.
Wymaga internetu (API pl.wikipedia.org).
"""
import json
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter

UA = {"User-Agent": "wiki-article-creator-skill/1.0"}


def api_get(params):
    url = "https://pl.wikipedia.org/w/api.php?format=json&" + params
    req = urllib.request.Request(url, headers=UA)
    return json.loads(urllib.request.urlopen(req, timeout=60).read().decode())


def live_wikitext(title):
    d = api_get("action=parse&prop=wikitext&page=" + urllib.parse.quote(title))
    if "error" in d:
        sys.exit(f"API: brak hasła „{title}”: {d['error'].get('info', '')}")
    return d["parse"]["wikitext"]["*"]


def strip_wikitext(txt):
    txt = re.sub(r"<ref\b[^>]*?/>", "", txt)
    while re.search(r"<ref\b[^>]*>.*?</ref>", txt, re.S):
        txt = re.sub(r"<ref\b[^>]*>.*?</ref>", "", txt, flags=re.S)
    while "{{" in txt:
        new = re.sub(r"\{\{[^{}]*\}\}", "", txt)
        if new == txt:
            break
        txt = new
    txt = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", txt)
    txt = txt.replace("\u00a0", " ").replace("''", "")
    txt = re.sub(r"</?su[bp]>", "", txt)
    return re.sub(r"[ \t]+", " ", txt)


def sentences(txt):
    out = []
    for para in strip_wikitext(txt).split("\n"):
        para = para.strip()
        if not para or para.startswith(("*", "#", "!", "|", "[[Plik", "{", "<")):
            continue
        for s in re.split(r"(?<=[.!?]) (?=[A-ZĄĆĘŁŃÓŚŹŻ0-9„'])", para):
            s = s.strip()
            if len(s) > 60:
                out.append(s)
    return out


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    if len(sys.argv) > 2:
        title = sys.argv[2]
    else:
        title = path.rsplit("/", 1)[-1].rsplit(".", 1)[0].replace("_", " ")
    local = open(path, encoding="utf-8").read()
    live = live_wikitext(title)

    sl, so = Counter(sentences(live)), Counter(sentences(local))
    missing = [s for s in sorted(sl) if sl[s] > so.get(s, 0)]
    extra = [s for s in sorted(so) if so[s] > sl.get(s, 0)]
    print(f"LIVE: {sum(sl.values())} zdań | LOCAL: {sum(so.values())} zdań | "
          f"brakujących lokalnie: {len(missing)} | nowych lokalnie: {len(extra)}")
    for s in missing[:15]:
        print("  ! BRAK ", s[:160])
    for s in extra[:15]:
        print("  + NOWE ", s[:160])

    problems = bool(missing)
    full = Counter(re.findall(r'<ref name="([^"]+)">', local))
    dup = {k: v for k, v in full.items() if v > 1}
    undef = set(re.findall(r'<ref name="([^"]+)" ?/>', local)) - set(full)
    if dup:
        print("DUPLIKATY definicji refów:", dup)
        problems = True
    if undef:
        print("REFY BEZ DEFINICJI:", sorted(undef))
        problems = True
    bad = re.findall(r"\|\s*(?:nazwisko\d*|imię\d*)\s*=", local)
    if bad:
        print(f"nazwisko=/imię= w {{cytuj}}: {len(bad)}x — żywy moduł zwróci „Nieznane pola”; "
              "zamień na autor=/autorzy=")
        problems = True
    if not problems:
        print("OK: kompletnie względem wersji żywej.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
