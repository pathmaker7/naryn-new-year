# /// script
# dependencies = ["pillow", "pillow-heif"]
# ///
"""Puts photos on the site. Drop them into photo-inbox/kids and photo-inbox/families, then: uv run photos.py
Each photo is turned upright, made smaller and saved without its hidden data (a phone writes the GPS place into it).
Every head in the kinds named in COVER gets a sticker, painted into the file: the families yes, the kids event no (Aruzhan and Manu, 2026-12-27). The places are in stickers.json: "kind/file name": [[x, y, size], ...],
all as a part of the photo's width. A photo that is not in that list stops the run, so no face goes online by accident.
To take a photo off the site, delete it from the inbox and run this again."""
import json, math, pathlib, random, re, shutil, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageStat
from pillow_heif import register_heif_opener

register_heif_opener()
here = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else __file__).resolve()
here = here if here.is_dir() else here.parent
ALT = {"kids": "The New Year celebration for the kids at UCA", "families": "New Year help for the families",
       "prep": "Getting ready for the celebration", "shop": "Food shopping for the families"}
CAPTIONS = {  # inbox file name: what a visitor reads under the photo
    "01-market": "The presents from the market in Bishkek", "02-tales": "Fairy tales in Russian and Kyrgyz", "03-puzzles": "3D puzzles",
    "04-headbands": "Choosing the headbands", "05-shop": "The New Year shop", "06-costume": "Manu tries on the costume",
    "07-bags": "The gift bags are ready", "08-dedmoroz": "Ded Moroz with the gift bags", "09-beard": "A beard made by hand",
    "10-lift": "Snegurochka and Ded Moroz in the lift", "01-globus": "Packing at the Globus store", "02-bags": "Flour, oil and full bags",
    "03-cart": "Food for the bags", "04-carts": "Three full carts"}
TYPES = {".jpg", ".jpeg", ".png", ".heic", ".webp"}
shown = {}

def brighten(im):
    """Lifts a dark photo a little, never darkens one."""
    mean = ImageStat.Stat(im.convert("L")).mean[0]
    gamma = min(1, max(.72, math.log(115 / 255) / math.log(max(mean, 1) / 255)))
    return im.point([round(255 * (v / 255) ** gamma) for v in range(256)] * 3)

COVER = {"families", "shop"}
STICKERS = json.loads((here / "stickers.json").read_text())
FACES = "😊😄🥰😇🤗🌞🌻"  # only kind ones: no animals, some are an insult
FONT = ImageFont.truetype("/System/Library/Fonts/Apple Color Emoji.ttc", 160)

def sticker(face, size):
    im = Image.new("RGBA", (200, 200))
    ImageDraw.Draw(im).text((100, 100), face, font=FONT, embedded_color=True, anchor="mm")
    solid = im.getchannel("A").point(lambda v: 255 * (v > 128)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(11))
    im.putalpha(ImageChops.darker(im.getchannel("A"), solid))  # the font draws a stray dot next to some emojis
    im = im.crop(im.getbbox()).resize((size, size), Image.LANCZOS)
    edge = max(2, size // 28)
    big = Image.new("RGBA", (size + 4 * edge,) * 2)
    big.paste(im, (2 * edge, 2 * edge))
    border = big.getchannel("A").filter(ImageFilter.MaxFilter(2 * edge + 1))
    out = Image.new("RGBA", big.size, "white")
    out.putalpha(border)
    return Image.alpha_composite(out, big)

def cover(im, name):
    if name.split("/")[0] not in COVER:
        return im
    if name not in STICKERS:
        sys.exit(f"{name}: not in stickers.json. Add its heads there, or [] when nobody is in the photo")
    pick = random.Random(name).sample(FACES, len(FACES))
    for i, (x, y, d) in enumerate(sorted(STICKERS[name], key=lambda s: s[2])):
        s = sticker(pick[i % len(pick)], max(24, round(d * im.width * 1.3)))
        im.paste(s, (round(x * im.width - s.width / 2), round((y - d * .04) * im.width - s.height / 2)), s)
    return im

for kind in ALT:
    inbox, out = here / "photo-inbox" / kind, here / "photos" / kind
    inbox.mkdir(parents=True, exist_ok=True)
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    shown[kind] = []
    for i, f in enumerate(sorted(x for x in inbox.iterdir() if x.suffix.lower() in TYPES), 1):
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        im.thumbnail((1600, 1600))
        im = cover(brighten(im), f"{kind}/{f.stem}")
        clean = Image.new("RGB", im.size)
        clean.paste(im)
        clean.save(out / f"{i:02}.jpg", quality=82)
        shown[kind].append((f"photos/{kind}/{i:02}.jpg", *im.size, CAPTIONS.get(f.stem, "")))
    skipped = [x.name for x in inbox.iterdir() if x.suffix.lower() not in TYPES and not x.name.startswith(".")]
    print(kind, len(shown[kind]), "photos", f"(skipped, not a photo: {skipped})" if skipped else "")

def block(m):
    kind, limit = m[1], int(m[2])
    pics = shown[kind][: limit or None]
    body = '<p class="soon">Photos are coming soon</p>'
    if pics:
        tall = " tall" if any(h > w for _, w, h, _ in pics) else ""
        body = f'<div class="photos{tall}">' + "".join(
            f'<a href="{p}"{' class="land"' if tall and w > h else ''}><img src="{p}" width="{w}" height="{h}" loading="lazy" alt="{ALT[kind]}, photo {i}">{f"<span>{c}</span>" if c else ""}</a>'
            for i, (p, w, h, c) in enumerate(pics, 1)) + "</div>"
    return f"<!-- photos:{kind}:{limit} -->{body}<!-- /photos -->"

for name in ("index.html", "kids.html", "families.html"):
    page = here / name
    text, n = re.subn(r"<!-- photos:(\w+):(\d+) -->.*?<!-- /photos -->", block, page.read_text(), flags=re.S)
    assert n, f"no photo place in {name}"
    page.write_text(text)

subprocess.run([sys.executable, str(here / "languages.py")], check=True)  # the Russian and German pages show the same photos
