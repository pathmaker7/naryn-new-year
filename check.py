"""Fails when the report's tables stop adding up, or the card comes back to the site. Run: python3 check.py"""
import re, pathlib
from decimal import Decimal as D
here = pathlib.Path(__file__).parent
page = (here / "index.html").read_text()

def rows(chunk):
    return [D(x.replace(",", "").replace("−", "-").replace("about ", "")) for x in re.findall(r'<td class="n">([^<]+)</td>', chunk)]

def table(i):
    return re.search(rf'<table id="{i}">.*?</table>', page, re.S).group(0)

*spent, spent_total = rows(table("out"))
*raised, raised_total = rows(table("in"))
kids, fam = (sum(rows(re.search(rf'<tbody class="{c}">.*?</tbody>', page, re.S).group(0))) for c in ("kids", "fam"))
assert sum(spent) == spent_total == D("130444.28"), spent
assert sum(raised) == raised_total == D("130444.28"), raised
assert (kids, fam) == (D("70856.14"), D("59588.14")), (kids, fam)
assert spent_total == raised_total
who = [D(x.replace(",", "")) for x in re.findall(r'<td class="n">(?:about |\+ )?([\d,.]+)</td>', table("who"))]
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
        left = re.findall(r"\b(?:and|the|with|for|from|of|to|our)\b", re.sub(r"<[^>]*>", " ", t.split("<body>")[1]).replace("University of Central Asia", ""))
        assert not left, f"English left in {q}{lang}.html: {left}"
        assert cells(f"{p}.html") == cells(f"{q}{lang}.html"), f"numbers differ in {q}{lang}.html"
        assert not re.search("[\u2013\u2014]", t) and t.count("<img") == (here / f"{p}.html").read_text().count("<img"), f"dash or missing photo in {q}{lang}.html"
faces = re.search(r'^FACES = "([^"]*)"', (here / "photos.py").read_text(), re.M).group(1)
assert faces and set(faces) <= set("😊😄😃🥰😇🤗🌞🌻🌸🌟"), f"only kind emojis go on people, never animals: {faces}"
print("ok: tables add up, the same in 3 languages, no card details")
