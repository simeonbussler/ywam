"""Baut index.html aus content.py + den geprüften Quelldaten. Bricht bei jeder unbelegten Referenz ab."""
import json, re, sys, urllib.request, urllib.parse, html
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from content import TOPICS, CORE
from check import CHECK
from apply import APPLY
from words import WORDS, MORE

here = Path(__file__).parent
if not (here/"schlachter.json").exists():
    (here/"schlachter.json").write_bytes(urllib.request.urlopen(urllib.request.Request("https://api.getbible.net/v2/schlachter.json", headers={"User-Agent": "curl/8"}), timeout=120).read())
bible = json.loads((here/"schlachter.json").read_text())
books = {b["name"]: {c["chapter"]: {v["verse"]: v["text"].strip() for v in c["verses"]} for c in b["chapters"]} for b in bible["books"]}

def passage(ref):
    jesus = ref.startswith("*"); ref = ref.lstrip("*")
    m = re.fullmatch(r"(.+) (\d+):(\d+)(?:-(\d+))?", ref)
    book, ch, a, b = m[1], int(m[2]), int(m[3]), int(m[4] or m[3])
    verses = [[n, books[book][ch][n]] for n in range(a, b+1)]
    label = f"{book} {ch},{a}" + (f"–{b}" if b != a else "")
    return dict(ref=label, v=verses, j=jesus)

# Videos: nur IDs aus den gespeicherten Suchergebnissen, zusätzlich per oEmbed bestätigt
found = {}
for f in ("yt.json", "yt2.json"):
    for res in json.loads((here/f).read_text()).values():
        for vid, title, ch, views, length in res:
            found[vid] = dict(id=vid, t=title, c=ch, n=views.replace(" Aufrufe", ""), l=length)
used = sorted({v for t in TOPICS for q in t["questions"] for v in q["vids"]})
missing = [v for v in used if v not in found]
assert not missing, f"Video-ID nicht in Suchergebnissen: {missing}"

def oembed(v):
    u = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(f"https://www.youtube.com/watch?v={v}")
    try:
        d = json.load(urllib.request.urlopen(u, timeout=30)); return v, d["author_name"], d["title"]
    except urllib.error.HTTPError as e:
        # 401 = Video existiert, nur Einbetten ist gesperrt: Daten aus der Suche behalten
        if e.code == 401:
            found[v]["noembed"] = True; return v, found[v]["c"], found[v]["t"]
        return v, None, str(e)
    except Exception as e:
        return v, None, str(e)
with ThreadPoolExecutor(8) as ex:
    checked = list(ex.map(oembed, used))
bad = [c for c in checked if c[1] is None]
assert not bad, f"Video nicht abrufbar: {bad}"
for v, author, title in checked:
    found[v]["c"] = author; found[v]["t"] = title

feeds = json.loads((here/"feeds.json").read_text())
SHOWS = {
 "gebetshaus": ("Vorträge aus dem Gebetshaus", "de", ""),
 "hartl": ("Johannes Hartl Podcast", "de", "https://open.spotify.com/show/6fKFOWrTxDdP0CuOKcjXCX"),
 "keller": ("Timothy Keller Sermons (Gospel in Life)", "en", "https://open.spotify.com/show/5hYDVSeY9KWSpkI4YlSzKF"),
 "comer": ("Practicing the Way – John Mark Comer", "en", "https://open.spotify.com/show/7dHIByUQ588Li9pUtv0TDn"),
 "bp": ("BibleProject-Deutsch Blogcast", "de", "https://open.spotify.com/show/28fSJHZOrWGFupAnHeAyO6"),
 "icf": ("ICF München Podcast", "de", ""),
}
# direkt gefundene Spotify-Folgenseiten
DIRECT = {"Wachstum durch gesunde Beziehungen": "https://open.spotify.com/episode/2E7hHatVz8XwmttkXSAvQN",
          "Der Feind des Menschen": "https://open.spotify.com/episode/1viQp7XNm2uMVeJ4iVo3sF"}

def episode(key, needle):
    hits = [(t, l, a) for t, l, *a in feeds[key] if needle.lower() in t.lower()]
    assert hits, f"Folge nicht im Feed: {key} / {needle}"
    title, link, rest = hits[0]
    audio = rest[0] if rest else ""
    show, lang, show_url = SHOWS[key]
    spotify = DIRECT.get(needle, "")
    if not spotify and "podcasters.spotify.com" in link:
        spotify = link
    search = "https://open.spotify.com/search/" + urllib.parse.quote(title.split("|")[0].strip() if key != "comer" else needle + " John Mark Comer")
    return dict(t=title, audio=audio, show=show, lang=lang, url=spotify, search=search, showUrl=show_url, page=link if link.startswith("http") else "")

def checks(t):
    out = []
    assert len(CHECK[t["id"]]) == len(t["open"]), t["id"]
    for points in CHECK[t["id"]]:
        ps = []
        for ref, phrase in points:
            p = passage(ref)
            assert phrase in " ".join(v[1] for v in p["v"]), f"Ausschnitt steht nicht in {ref}: {phrase}"
            ps.append(dict(x=phrase, p=p))
        out.append(sorted(ps, key=lambda c: not c["p"]["j"]))
    return out

topics = []
for t in TOPICS:
    assert len(APPLY[t["id"]]) == len(t["questions"]), t["id"]
    qs = []
    for k, q in enumerate(t["questions"]):
        qs.append(dict(q=q["q"], a=q["a"], note=q["note"], p=sorted((passage(r) for r in q["refs"]), key=lambda p: not p["j"]), vids=[found[v] for v in q["vids"]], apply=APPLY[t["id"]][k]))
    quiz = [dict(q=q, o=o, p=passage(r)) for q, o, r in t["quiz"]]
    topics.append(dict(id=t["id"], title=t["title"], questions=qs, pods=[episode(*p) for p in t["pods"]], quiz=quiz, open=t["open"], check=checks(t)))
core = [dict(q=q, p=passage(r), topic=i) for q, r, i in CORE]

wikt = json.loads((here/"wiktionary.json").read_text())
words = []
for wid, term, pattern, text, ref, phrase in WORDS:
    defs = []
    for r, x in [(ref, phrase)] + MORE[wid]:
        p = passage(r)
        assert x in " ".join(v[1] for v in p["v"]), f"Ausschnitt steht nicht in {r}: {x}"
        defs.append(dict(x=x, p=p))
    words.append(dict(id=wid, t=term, re=pattern, a=text, d=defs, w=wikt.get(wid)))

data = json.dumps(dict(topics=topics, core=core, words=words), ensure_ascii=False).replace("</", "<\\/")
page = (here/"template.html").read_text().replace("/*DATA*/null", data).replace("/*CONFIG*/null", (here/"config.json").read_text().strip())
out = Path(sys.argv[1]); out.write_text(page)
print(f"{sum(len(t['questions']) for t in topics)} Fragen, {len(used)} Videos geprüft, {sum(len(t['pods']) for t in topics)} Podcastfolgen, {len(page)//1024} KB")
(here/"review.txt").write_text("\n".join(
    f"\n## {q['q']}\n" + "\n".join(f"{'[J] ' if p['j'] else ''}{p['ref']}: " + " ".join(v[1] for v in p['v']) for p in q['p'])
    for t in topics for q in t["questions"]) + "\n\n## QUIZ/CORE\n" + "\n".join(
    f"{q['q']} => {q['o'][0]} || {q['p']['ref']}: {q['p']['v'][0][1]}" for t in topics for q in t['quiz']) + "\n" + "\n".join(
    f"{c['q']} || {c['p']['v'][0][1]}" for c in core))
