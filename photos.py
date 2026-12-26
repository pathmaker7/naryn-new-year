# /// script
# dependencies = ["pillow", "pillow-heif"]
# ///
"""Puts photos on the site. Drop them into photo-inbox/kids and photo-inbox/families, then: uv run photos.py
Each photo is turned upright, made smaller and saved without its hidden data (a phone writes the GPS place into it).
To take a photo off the site, delete it from the inbox and run this again."""
import math, pathlib, re, shutil, sys
from PIL import Image, ImageOps, ImageStat
from pillow_heif import register_heif_opener

register_heif_opener()
here = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else __file__).resolve()
here = here if here.is_dir() else here.parent
ALT = {"kids": "The New Year celebration for the kids at UCA", "families": "New Year help for the families"}
TYPES = {".jpg", ".jpeg", ".png", ".heic", ".webp"}
shown = {}

def brighten(im):
    """Lifts a dark photo a little, never darkens one."""
    mean = ImageStat.Stat(im.convert("L")).mean[0]
    gamma = min(1, max(.72, math.log(115 / 255) / math.log(max(mean, 1) / 255)))
    return im.point([round(255 * (v / 255) ** gamma) for v in range(256)] * 3)

for kind in ALT:
    inbox, out = here / "photo-inbox" / kind, here / "photos" / kind
    inbox.mkdir(parents=True, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    shown[kind] = []
    for i, f in enumerate(sorted(x for x in inbox.iterdir() if x.suffix.lower() in TYPES), 1):
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        im.thumbnail((1600, 1600))
        im = brighten(im)
        clean = Image.new("RGB", im.size)
        clean.paste(im)
        clean.save(out / f"{i:02}.jpg", quality=82)
        shown[kind].append((f"photos/{kind}/{i:02}.jpg", *im.size))
    skipped = [x.name for x in inbox.iterdir() if x.suffix.lower() not in TYPES and not x.name.startswith(".")]
    print(kind, len(shown[kind]), "photos", f"(skipped, not a photo: {skipped})" if skipped else "")

def block(m):
    kind, limit = m[1], int(m[2])
    pics = shown[kind][: limit or None]
    body = '<p class="soon">Photos are coming soon</p>'
    if pics:
        tall = " tall" if any(h > w for _, w, h in pics) else ""
        body = f'<div class="photos{tall}">' + "".join(
            f'<a href="{p}"{' class="land"' if tall and w > h else ''}><img src="{p}" width="{w}" height="{h}" loading="lazy" alt="{ALT[kind]}, photo {i}"></a>'
            for i, (p, w, h) in enumerate(pics, 1)) + "</div>"
    return f"<!-- photos:{kind}:{limit} -->{body}<!-- /photos -->"

for name in ("index.html", "kids.html", "families.html"):
    page = here / name
    text, n = re.subn(r"<!-- photos:(\w+):(\d+) -->.*?<!-- /photos -->", block, page.read_text(), flags=re.S)
    assert n, f"no photo place in {name}"
    page.write_text(text)
