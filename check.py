"""Fails when the report's tables stop adding up, or the card comes back to the site. Run: python3 check.py"""
import re, pathlib
from decimal import Decimal as D
here = pathlib.Path(__file__).parent
page = (here / "index.html").read_text()

def rows(chunk):
    return [D(x.replace(",", "").replace("−", "-").replace("about ", "").replace(" KGS", "")) for x in re.findall(r'<td class="n">([^<]+)(?:<small>[^<]*</small>)?</td>', chunk)]

def table(i):
    return re.search(rf'<table id="{i}">.*?</table>', page, re.S).group(0)

*spent, spent_total = rows(table("out"))
*raised, raised_total = rows(table("in"))
kids, fam = (sum(rows(re.search(rf'<tbody class="{c}">.*?</tbody>', page, re.S).group(0))) for c in ("kids", "fam"))
assert sum(spent) == spent_total == D("130444.28"), spent
assert sum(raised) == raised_total == D("130444.28"), raised
assert (kids, fam) == (D("70856.14"), D("59588.14")), (kids, fam)
assert spent_total == raised_total
who = [D(x.replace(",", "")) for x in re.findall(r'<td class="n">(?:about |\+ )?([\d,.]+)<small>', table("who"))]
assert who[-1] == raised_total and abs(sum(who[:-1]) - raised_total) < 10, who
assert not any(old in (here / f).read_text() for f in ("index.html", "kids.html", "families.html") for old in ("118,867", "preview-after")), "old total left"
for f in ("index.html", "kids.html", "families.html", "style.css"):
    t = (here / f).read_text()
    assert not re.search(r"4169|6403|optima", t, re.I), f"card details in {f}"
    assert not re.search("[\u2013\u2014]", t), f"dash in {f}"
assert not (here / "optima-qr.png").exists()
for f, i, want in (("kids.html", "kids-cost", kids), ("families.html", "fam-cost", fam)):
    *parts, total = rows(re.search(rf'<table id="{i}">.*?</table>', (here / f).read_text(), re.S).group(0))
    assert sum(parts) == total == want, (f, parts)
for f in ("index.html", "kids.html", "families.html"):
    t = (here / f).read_text()
    assert "docs.google.com" not in t and not re.search(r"\+?996|\b0[57]\d{8}", t), f"sheet link or phone number in {f}"
    assert not re.search("[\u0400-\u04ff]", re.sub("<nav.*?</nav>", "", t)), f"a name in Cyrillic in {f}"
for part in (r"<title>(.*?)</title>", r"<h1>(.*?)</h1>", r'og:title" content="(.*?)"'):
    head = re.search(part, page).group(1)
    assert "25 kids" in head and "17 families" in head, f"only one group in: {head}"
RATE = D("87.41")  # AGENTS.inc: 150 USD came in as 13,111 KGS on Dec 17
num = lambda x: D(x.replace(",", ""))
seen = 0
for f in ("index.html", "kids.html", "families.html"):  # every USD amount next to a KGS one is that KGS amount at one rate
    t = (here / f).read_text()
    pairs = re.findall(r"([\d,]+(?:\.\d\d)?)(?: KGS)?<small>−?([\d,]+) USD</small>", t) + re.findall(r"([\d,]+(?:\.\d\d)?) KGS(?:,| \()\s?([\d,]+) USD", t)
    seen += len(pairs)
    for k, u in pairs:
        assert abs(num(k) / RATE - num(u)) <= D("0.5"), f"{f}: {k} KGS is not {u} USD"
    assert "1 USD = 87.41 KGS" in t, f"no rate in {f}"
    for tab in ("sum", "out", "who", "in", "kids-cost", "fam-cost"):
        for block in re.findall(rf'<table id="{tab}">.*?</table>', t, re.S):
            assert not re.search(r'<td class="n">[^<]*[1-9][^<]*</td>', block), f"{f} {tab}: an amount with no USD"
assert seen > 60, seen
assert all(x in page for x in ("<strong>Daniel</strong>", "<strong>Shokhrukh</strong>", "<strong>Daniil</strong>", "Thank You, UCA!"))
for f in ("index", "kids", "ru", "kids-ru", "de", "kids-de"):  # APA asked for this credit on 2026-12-29
    assert "(APA)" in (here / f"{f}.html").read_text(), f"no APA credit in {f}.html"
def cells(f):  # every number in every table, written the English way
    out = []
    for x in re.findall(r'<td class="n">(.*?)</td>', (here / f).read_text(), re.S):
        x = re.sub(r"[^\d,.−\u00a0]", "", x)
        if f.endswith(("ru.html", "de.html")):
            x = x.replace("\u00a0", "").replace(".", "").replace(",", ".")
        out.append(x.replace(",", "").strip("\u00a0. "))
    return out
for p, q in (("index", ""), ("kids", "kids-"), ("families", "families-")):
    for lang in ("ru", "de"):
        t = (here / f"{q}{lang}.html").read_text()
        left = re.findall(r"\b(?:and|the|with|for|from|of|to|our)\b", re.sub(r"<[^>]*>", " ", t.split("<body>")[1]).replace("University of Central Asia", "").replace("School of Arts and Sciences", ""))
        assert not left, f"English left in {q}{lang}.html: {left}"
        assert cells(f"{p}.html") == cells(f"{q}{lang}.html"), f"numbers differ in {q}{lang}.html"
        assert not re.search("[\u2013\u2014]", t) and t.count("<img") == (here / f"{p}.html").read_text().count("<img"), f"dash or missing photo in {q}{lang}.html"
for f in ("index.html", "ru.html", "de.html"):  # the total and the goal are two facts: two lines, and the USD bracket never breaks
    lines = re.findall(r"<p[ >].*?</p>", re.search(r'<div class="raised">.*?</div>', (here / f).read_text(), re.S).group(0), re.S)
    assert len(lines) == 4 and re.search(r'<p class="goal">[^<]*<span>\([^<]*USD\)</span></p>', lines[3]), f"the goal needs its own line in {f}"
assert ".goal span{white-space:nowrap}" in (here / "style.css").read_text(), "the USD bracket can break"
faces = re.search(r'^FACES = "([^"]*)"', (here / "photos.py").read_text(), re.M).group(1)
assert faces and set(faces) <= set("😊😄😃🥰😇🤗🌞🌻🌸🌟"), f"only kind emojis go on people, never animals: {faces}"
print("ok: tables add up, the same in 3 languages, no card details")
