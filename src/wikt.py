"""Erzeugt wiktionary.json aus dem offiziellen Wiktionary-Gesamtdownload (CC BY-SA 4.0).
Aufruf: python3 src/wikt.py dewiktionary-latest-pages-articles.xml.bz2
Es wird nichts umformuliert, nur die Wiki-Auszeichnung entfernt."""
import bz2, json, re, sys, xml.etree.ElementTree as ET
from pathlib import Path
from words import WORDS

SPECIAL = {"rechtfertigung": "Rechtfertigung", "geist": "Heiliger Geist", "wiedergeburt": "Wiedergeburt", "ewigesleben": "ewiges Leben", "stolz": "Stolz", "zeugnis": "Zeugnis"}
TITLES = {w[0]: SPECIAL.get(w[0], w[1]) for w in WORDS}
LANG = {"goh": "althochdeutsch", "gmh": "mittelhochdeutsch", "gem": "germanisch", "got": "gotisch", "la": "lateinisch", "grc": "altgriechisch", "he": "hebräisch",
        "ie": "indogermanisch", "osx": "altsächsisch", "gml": "mittelniederdeutsch", "nl": "niederländisch", "en": "englisch", "ang": "altenglisch", "non": "altnordisch", "fro": "altfranzösisch", "gmw": "westgermanisch"}

def clean(t):
    t = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>|<!--.*?-->", "", t, flags=re.S)
    def tpl(m):
        p = [x.strip() for x in m[1].split("|")]; name, args = p[0], [a for a in p[1:] if "=" not in a]
        if name in ("K", "kontext"): return "(" + ", ".join(args) + ")" if args else ""
        if name.startswith("Üt"): return args[1] + (f" ({args[2]})" if len(args) > 2 else "")
        if name.startswith("Ü"): return args[1] if len(args) > 1 else ""
        if name == "geh.": return "(gehoben)"
        if ":" in args and name.rstrip(".") in LANG: return LANG[name.rstrip(".")] + ":"
        if name.rstrip(".") in LANG: return LANG[name.rstrip(".")] + (" " + args[0] if args else "")
        if name in ("f", "m", "n"): return name + "."
        if name.endswith(".") and name[:-1] in LANG: return LANG[name[:-1]]
        raise SystemExit("Unbekannte Vorlage, bitte ergänzen: " + m[0])
    while re.search(r"\{\{[^{}]*\}\}", t): t = re.sub(r"\{\{([^{}]*)\}\}", tpl, t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t).replace("'''", "").replace("''", "").replace("&nbsp;", " ")
    t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"\s+", " ", t).strip(" ,;")

def section(code, name):
    m = re.search(r"\{\{" + name + r"\}\}[ \t]*\n(.*?)(?=\n\{\{[A-ZÄÖÜ]|\n\n|\n=|\Z)", code, re.S)
    return m[1] if m else ""

def parse(text):
    german = next((s for s in re.split(r"\n(?=== [^=])", "\n" + text) if "{{Sprache|Deutsch}}" in s.split("\n")[0]), "")
    senses = [(n, clean(x)) for n, x in re.findall(r"^:+\[(\d+[a-z]?)\](.*)$", section(german, "Bedeutungen"), re.M)]
    senses = [x for n, x in senses if x]
    rank = lambda x: 0 if re.match(r"(\([^)]*)?(Theologie|Christentum|Bibel)", x) else 1 if re.match(r"\([^)]*Religion", x) else 2
    senses.sort(key=rank)   # christliche, dann allgemein religiöse Bedeutung zuerst
    origin = " ".join(clean(l.lstrip(":* ")) for l in section(german, "Herkunft").split("\n") if clean(l.lstrip(":* ")))
    return senses[:3], origin

if __name__ == "__main__":
    want = set(TITLES.values()); pages = {}; title = None
    with bz2.open(sys.argv[1]) as f:
        for _, el in ET.iterparse(f):
            tag = el.tag.rsplit("}", 1)[-1]
            if tag == "title": title = el.text
            elif tag == "revision" and title in want:
                pages[title] = {c.tag.rsplit("}", 1)[-1]: c.text for c in el}
            elif tag == "page": el.clear()
    out = {}
    for wid, title in TITLES.items():
        if title not in pages: continue
        senses, origin = parse(pages[title]["text"])
        out[wid] = dict(title=title, rev=pages[title]["id"], date=pages[title]["timestamp"][:10], senses=senses, origin=origin)
    (Path(__file__).parent / "wiktionary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    for k, v in out.items(): print("\n##", k, v["title"], *["\n - " + s for s in v["senses"]], "\n H:", v["origin"] or "–")
