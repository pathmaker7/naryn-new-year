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
assert sum(raised) == raised_total == D("118867.52"), raised
assert (kids, fam) == (D("70856.14"), D("59588.14")), (kids, fam)
assert spent_total - raised_total == D("11576.76")
who = [D(x.replace(",", "")) for x in re.findall(r'<td class="n">(?:about )?([\d,.]+)</td>', table("who"))]
assert who[-1] == raised_total and abs(sum(who[:-1]) - raised_total) < 5, who
for f in ("index.html", "style.css"):
    t = (here / f).read_text()
    assert not re.search(r"4169|6403|optima", t, re.I), f"card details in {f}"
    assert not re.search("[\u2013\u2014]", t), f"dash in {f}"
assert not (here / "optima-qr.png").exists()
print("ok: tables add up, no card details")
