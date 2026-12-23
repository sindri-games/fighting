"""Draws the interface: slanted plates and bars, the logo, every shout, and the
fighters' portraits.

    python3 tools/ui_art.py [project-capture]

Given the engine's `project-capture`, it photographs the portraits again from
the models; without it the portraits already drawn are kept.
"""
import json
import math
import pathlib
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "textures"
FONT = ROOT / "assets" / "fonts" / "LilitaOne-Regular.ttf"
INK = (34, 18, 66)
PINK, PINK_D = (255, 92, 150), (214, 36, 108)
BLUE, BLUE_D = (92, 158, 255), (36, 84, 214)
SUN, SUN_D = (255, 226, 92), (255, 158, 40)
CREAM, CREAM_D = (255, 250, 236), (246, 214, 190)
SLANT = 0.32
SS = 3


def rgba(c, a=255):
    return (*c[:3], a)


def gradient(size, top, bottom):
    image = Image.new("RGBA", (1, size[1]))
    for y in range(size[1]):
        t = y / max(1, size[1] - 1)
        image.putpixel((0, y), tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3)) + (255,))
    return image.resize(size)


def slanted(box, slant, lean=1):
    """The corners of a parallelogram filling `box`, its sides leaning."""
    x0, y0, x1, y1 = box
    d = (y1 - y0) * slant
    if lean > 0:
        return [(x0 + d, y0), (x1, y0), (x1 - d, y1), (x0, y1)]
    return [(x0, y0), (x1 - d, y0), (x1, y1), (x0 + d, y1)]


def rounded(size, points, radius):
    """A mask of a polygon with its corners rounded off."""
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).polygon(points, fill=255)
    if radius:
        mask = mask.filter(ImageFilter.GaussianBlur(radius)).point(lambda v: 255 if v > 127 else 0)
        mask = mask.filter(ImageFilter.GaussianBlur(1.2))
    return mask


def sheet(name, size, border):
    (OUT / f"{name}.sheet").write_text(json.dumps({
        "format_version": 1, "size": list(size), "grid": {"columns": 1, "rows": 1, "names": [name]},
        "borders": {"": list(border)}}) + "\n")


def plate(name, size, top, bottom, border=None, lean=1, slant=SLANT, rim=INK, width=5, shadow=True, shine=True, alpha=255):
    """A slanted slab with a dark rim, a lit upper edge and a hard shadow."""
    w, h = size[0] * SS, size[1] * SS
    out = Image.new("RGBA", (w, h))
    drop = 5 * SS if shadow else 0
    box = (SS * 2, SS * 2, w - SS * 2 - drop, h - SS * 2 - drop)
    outer = rounded((w, h), slanted(box, slant, lean), 5 * SS)
    if shadow:
        out.paste(rgba(INK, 150), (0, 0), ImageChops.offset(outer, drop, drop))
    out.paste(rgba(rim), (0, 0), outer)
    k = width * SS
    inner = rounded((w, h), slanted((box[0] + k * 1.2, box[1] + k, box[2] - k * 1.2, box[3] - k), slant, lean), 4 * SS)
    fill = gradient((w, h), top, bottom)
    if alpha < 255:
        clear = inner.point(lambda v: v * alpha // 255)
        out.paste((0, 0, 0, 0), (0, 0), inner)
        layer = Image.new("RGBA", (w, h))
        layer.paste(fill, (0, 0), clear)
        out = Image.alpha_composite(out, layer)
    else:
        out.paste(fill, (0, 0), inner)
    if shine:
        lit = ImageChops.subtract(inner, ImageChops.offset(inner, 0, 3 * SS))
        out.paste((255, 255, 255, 255), (0, 0), lit.point(lambda v: v * 150 // 255))
    out.resize(size, Image.LANCZOS).save(OUT / f"{name}.png")
    if border:
        sheet(name, size, border)


def lettering(words, size, top, bottom, rim=INK, edge=(255, 255, 255), stroke=0.09, lean=0.16, tracking=0.0):
    """Big leaning words: a gradient face, a white line, a thick dark rim and
    a hard shadow under it all."""
    font = ImageFont.truetype(str(FONT), size)
    widths = [font.getlength(c) + tracking * size for c in words]
    pad = int(size * 0.42)
    w, h = int(sum(widths)) + pad * 2, int(size * 1.02) + pad * 2
    faces = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(faces)
    x = pad
    for c, step in zip(words, widths):
        d.text((x, pad - size * 0.08), c, font=font, fill=255)
        x += step
    faces = faces.transform((w, h), Image.AFFINE, (1, lean, -lean * h / 2, 0, 1, 0), Image.BICUBIC)

    def grow(mask, by):
        # Blur and threshold is a round brush, near enough, and quick.
        r = by / 1.55
        big = mask.filter(ImageFilter.GaussianBlur(r))
        return big.point(lambda v: max(0, min(255, (v - 16) * 34)))

    dark = grow(faces, size * stroke * 1.9)
    line = grow(faces, size * stroke * 0.62)
    out = Image.new("RGBA", (w, h))
    drop = int(size * 0.075)
    out.paste(rgba(INK), (0, 0), ImageChops.lighter(ImageChops.offset(dark, 0, drop), dark))
    out.paste(rgba(rim), (0, 0), dark)
    out.paste(rgba(edge), (0, 0), line)
    face = gradient((w, int(size * 0.8)), top, bottom)
    full = Image.new("RGBA", (w, h), rgba(bottom))
    full.paste(gradient((w, pad), top, top), (0, 0))
    full.paste(face, (0, pad))
    out.paste(full, (0, 0), faces)
    # A band of light across the top half of each letter.
    band = Image.new("L", (w, h), 0)
    ImageDraw.Draw(band).rectangle((0, 0, w, pad + size * 0.36), fill=70)
    out.paste((255, 255, 255, 255), (0, 0), ImageChops.multiply(faces, band))
    return out.crop(out.getbbox())


def save(name, image, height):
    image.resize((round(image.width * height / image.height), height), Image.LANCZOS).save(OUT / f"{name}.png")


def words():
    top, low = lettering("FAMILY", 200, SUN, SUN_D), lettering("FIGHTER", 262, (255, 150, 190), PINK_D)
    lap = 74
    logo = Image.new("RGBA", (low.width, top.height + low.height - lap))
    logo.alpha_composite(low, (0, top.height - lap))
    logo.alpha_composite(top, (40, 0))
    save("logo", logo, 460)
    print("logo", logo.size)
    calls = {"round-1": ("ROUND 1", CREAM, (170, 200, 255)), "round-2": ("ROUND 2", CREAM, (170, 200, 255)),
             "round-3": ("LAST ROUND", CREAM, (255, 170, 190)), "fight": ("FIGHT!", SUN, (255, 96, 60)),
             "lights-out": ("LIGHTS OUT!", (190, 200, 255), (112, 92, 240)), "perfect": ("PERFECT!", SUN, SUN_D),
             "time-up": ("TIME UP!", CREAM, (255, 170, 120)), "draw": ("DRAW!", CREAM, (180, 190, 230)),
             "versus": ("VS", SUN, (255, 96, 60))}
    for name, (text, top, bottom) in calls.items():
        save(f"call-{name}", lettering(text, 240, top, bottom, tracking=0.01), 260)
    save("wins", lettering("WINS!", 200, SUN, SUN_D), 170)
    save("good-night", lettering("GOOD NIGHT!", 230, (190, 200, 255), (112, 92, 240)), 260)


def bars():
    # A bar's fill is one slanted picture, cropped as it empties. Both sides
    # lean the same way as everything else.
    for name, top, bottom in (("fill-health", (255, 238, 120), (255, 150, 44)), ("fill-weak", (255, 150, 130), (232, 40, 60)),
                              ("fill-trail", (255, 255, 255), (255, 214, 214)), ("fill-giggle", (190, 150, 255), (120, 70, 236)),
                              ("fill-full", (255, 240, 130), (255, 110, 180)), ("fill-stat", (255, 236, 120), (255, 150, 60))):
        for side, lean in ((1, -1), (2, 1)):
            w, h = 512, 32
            mask = rounded((w * SS, h * SS), slanted((0, 0, w * SS - 1, h * SS - 1), 0.55, lean), 0)
            image = Image.new("RGBA", (w * SS, h * SS))
            image.paste(gradient((w * SS, h * SS), top, bottom), (0, 0), mask)
            lit = Image.new("L", mask.size, 0)
            ImageDraw.Draw(lit).rectangle((0, h * SS * 0.12, w * SS, h * SS * 0.36), fill=90)
            image.paste((255, 255, 255, 255), (0, 0), ImageChops.multiply(lit, mask))
            image.resize((w, h), Image.LANCZOS).save(OUT / f"{name}-{side}.png")
    for side, lean in ((1, -1), (2, 1)):
        plate(f"bar-{side}", (160, 46), (62, 34, 104), (40, 20, 76), (40, 12, 40, 12), lean, 0.55, (255, 255, 255), 3, True, False)
        plate(f"tag-{side}", (160, 60), *((PINK, PINK_D) if side == 1 else (BLUE, BLUE_D)), (40, 12, 40, 16), lean)
    plate("row", (200, 64), (74, 44, 130), (50, 28, 98), (44, 14, 44, 18))
    plate("row-on", (200, 64), SUN, SUN_D, (44, 14, 44, 18), rim=INK)
    plate("panel", (220, 160), (66, 38, 120), (38, 20, 78), (60, 20, 60, 24), slant=0.12, alpha=236)
    plate("chip", (100, 48), CREAM, CREAM_D, (30, 12, 30, 16))
    plate("ribbon", (240, 84), (54, 30, 104), (34, 18, 70), (50, 16, 50, 20))
    plate("pip", (44, 34), (84, 58, 140), (58, 36, 108), None, slant=0.4, width=4, shine=False)
    plate("pip-won", (44, 34), SUN, SUN_D, None, slant=0.4, width=4)

    # The clock: a round badge.
    s = 132 * SS
    clock = Image.new("RGBA", (s, s))
    d = ImageDraw.Draw(clock)
    d.ellipse((4 * SS, 8 * SS, s - 4 * SS, s - 1), fill=rgba(INK, 150))
    d.ellipse((4 * SS, 2 * SS, s - 4 * SS, s - 7 * SS), fill=rgba(INK))
    d.ellipse((9 * SS, 7 * SS, s - 9 * SS, s - 12 * SS), fill=rgba(CREAM))
    d.ellipse((16 * SS, 14 * SS, s - 16 * SS, s - 19 * SS), fill=rgba((66, 38, 120)))
    clock.resize((132, 132), Image.LANCZOS).save(OUT / "clock.png")

    # The touch buttons.
    for name, top, bottom in (("light", (150, 235, 190), (52, 180, 130)), ("heavy", PINK, PINK_D), ("special", BLUE, BLUE_D),
                              ("super", SUN, SUN_D), ("jump", CREAM, CREAM_D)):
        s = 128 * SS
        image = Image.new("RGBA", (s, s))
        ImageDraw.Draw(image).ellipse((2 * SS, 4 * SS, s - 2 * SS, s - 1), fill=rgba(INK, 200))
        mask = Image.new("L", (s, s), 0)
        ImageDraw.Draw(mask).ellipse((7 * SS, 6 * SS, s - 7 * SS, s - 11 * SS), fill=235)
        image.paste(gradient((s, s), top, bottom), (0, 0), mask)
        image.resize((128, 128), Image.LANCZOS).save(OUT / f"touch-{name}.png")

    # The slab that sweeps across between screens, and shades for the edges. A
    # shade's last row is clear: the picture wraps, and would show on the far side.
    w, h = 1024, 256
    wipe = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(wipe)
    lean = 150
    for inset, paint in ((0, PINK), (34, SUN), (68, INK)):
        d.polygon([(lean + inset, 0), (w - inset, 0), (w - lean - inset, h), (inset, h)], fill=rgba(paint))
    wipe.save(OUT / "wipe.png")
    for name, turn in (("shade-up", 0), ("shade-down", 180), ("shade-side", 270)):
        shade = Image.new("RGBA", (8, 128))
        for y in range(128):
            for x in range(8):
                shade.putpixel((x, y), rgba((22, 10, 48), round(235 * (y / 126) ** 1.5) if y < 127 else 0))
        shade.rotate(turn, expand=True).save(OUT / f"{name}.png")
    Image.new("RGBA", (4, 4), (255, 255, 255, 255)).save(OUT / "white.png")


CARDS = {"agnes": ((255, 170, 205), (232, 60, 128)), "dad": ((150, 196, 255), (44, 92, 214)),
         "alma": ((255, 206, 150), (238, 98, 66)),
         "mom": ((168, 236, 226), (24, 148, 150)),
         "amund": ((190, 240, 170), (52, 160, 96)),
         "teddy": ((255, 214, 140), (226, 128, 52)), "rex": ((196, 160, 255), (104, 64, 208)),
         "random": ((120, 96, 176), (62, 40, 116))}


def photograph(capture):
    """Each fighter's head and shoulders, cut out by drawing it on black and
    on white: what differs is what can be seen through."""
    sys.path.insert(0, str(ROOT / "tools"))
    import scene
    from poses import pose
    framing = {"agnes": (0.93, 0.92, 0.04), "amund": (1.13, 0.98, 0.04), "alma": (1.32, 1.0, 0.04), "mom": (1.99, 1.08, 0.02), "dad": (1.96, 0.98, 0.02), "teddy": (1.2, 1.08, 0.04), "rex": (1.42, 1.12, 0.12)}
    shots = {}
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        shutil.copytree(ROOT / "assets" / "models", folder / "assets" / "models")
        (folder / "sindri.toml").write_text('format_version = 1\n[project]\nname = "P"\nmain_scene = "assets/main.scene.json"\n')
        for who, (y, tall, x) in framing.items():
            pair = []
            for ground in (0.0, 1.0):
                e = scene.lights()[:2]
                env = e[0]["components"]["sindri.environment"]
                env["background"] = [ground, ground, ground, 1.0]
                env["ambient_intensity"] = 0.75
                env["bloom"]["enabled"] = False
                env["ambient_occlusion"]["enabled"] = False
                env["post_process"] = {"exposure": 0.25, "contrast": 1.05, "saturation": 1.12, "tone_mapping": "none", "vignette": 0.0}
                p = pose("Show")
                p.update(ar=-10, are=50, aro=20, head=2, turn=4, twist=0)
                e += scene.fighter("s", who, "", (0, 0, 0), -52, p)
                e = [i for i in e if not i["id"].endswith("-pillow")]
                e.append(scene.entity("world-camera", {"sindri.camera": {"projection": "orthographic", "vertical_size": tall,
                                                                         "near": 0.1, "far": 60}}, (x, y, 20)))
                (folder / "assets" / "main.scene.json").write_text(json.dumps(
                    {"format_version": 10, "metadata": {"name": "P"}, "entities": e}))
                target = folder / f"{who}-{ground}.png"
                subprocess.run([capture, ".", str(target), "768", "768", "wait:0.1"], cwd=folder, check=True,
                               capture_output=True)
                pair.append(Image.open(target).convert("RGB"))
            black, white = pair
            seen = ImageChops.invert(ImageChops.subtract(white, black).convert("L"))
            seen = seen.point(lambda v: 0 if v < 10 else v)
            cut = black.convert("RGBA")
            cut.putalpha(seen)
            shots[who] = cut
    return shots


def cards(shots):
    size = 220
    big = size * SS
    corners = slanted((SS * 3, SS * 3, big - SS * 3, big - SS * 3), 0.14)
    mask = rounded((big, big), corners, 10 * SS)
    k = 8 * SS
    inner = rounded((big, big), slanted((k, k, big - k, big - k), 0.14), 8 * SS)
    for who, (top, bottom) in CARDS.items():
        card = Image.new("RGBA", (big, big))
        card.paste(rgba(INK), (0, 0), mask)
        ground = gradient((big, big), top, bottom)
        stripes = Image.new("RGBA", (big, big))
        d = ImageDraw.Draw(stripes)
        for i in range(-3, 9):
            x = i * big // 7
            d.polygon([(x, 0), (x + big // 14, 0), (x + big // 14 - big // 3, big), (x - big // 3, big)], fill=(255, 255, 255, 30))
        ground.alpha_composite(stripes)
        if who == "random":
            q = lettering("?", 420, SUN, SUN_D)
            ground.alpha_composite(q, ((big - q.width) // 2, (big - q.height) // 2))
        else:
            shot = shots[who].resize((big, big), Image.LANCZOS)
            shade = Image.new("RGBA", (big, big), rgba(INK, 0))
            shade.putalpha(ImageChops.offset(shot.getchannel("A"), 6 * SS, 5 * SS).point(lambda v: v * 90 // 255))
            ground.alpha_composite(shade)
            ground.alpha_composite(shot)
        card.paste(ground, (0, 0), inner)
        card.resize((size, size), Image.LANCZOS).save(OUT / f"card-{who}.png")
    # The cursors: a thick frame each, and a tab with the player's number.
    for side, (top, bottom), tab in ((1, (PINK, PINK_D), "1P"), (2, (BLUE, BLUE_D), "2P")):
        room = 40 * SS
        w = big + room
        frame = Image.new("RGBA", (w, w))
        half = room // 2
        shape = rounded((w, w), [(x + half, y + half) for x, y in slanted((-6 * SS, -6 * SS, big + 6 * SS, big + 6 * SS), 0.14)], 12 * SS)
        hole = rounded((w, w), [(x + half, y + half) for x, y in slanted((7 * SS, 7 * SS, big - 7 * SS, big - 7 * SS), 0.14)], 8 * SS)
        rim = rounded((w, w), [(x + half, y + half) for x, y in slanted((-10 * SS, -10 * SS, big + 10 * SS, big + 10 * SS), 0.14)], 14 * SS)
        frame.paste(rgba(INK), (0, 0), ImageChops.subtract(rim, hole))
        frame.paste(gradient((w, w), (255, 190, 215) if side == 1 else (170, 210, 255), bottom), (0, 0), ImageChops.subtract(shape, hole))
        tag = lettering(tab, 42 * SS, (255, 255, 255), (255, 255, 255), rim=bottom, edge=bottom, lean=0.0)
        tag = tag.resize((round(tag.width * 46 * SS / tag.height), 46 * SS), Image.LANCZOS)
        frame.alpha_composite(tag, (half + 14 * SS if side == 1 else w - half - tag.width - 14 * SS, 0))
        frame.resize((w // SS, w // SS), Image.LANCZOS).save(OUT / f"cursor-{side}.png")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    words()
    bars()
    if len(sys.argv) > 1:
        cards(photograph(sys.argv[1]))


if __name__ == "__main__":
    main()
