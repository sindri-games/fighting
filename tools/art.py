"""Builds every model: the two fighters limb by limb, their pillows, the
bedroom and what lies about in it.

    python3 tools/art.py
"""
import math
import pathlib
import random

from glb import Material
from toy import Toy, ellipse, heart, star

MODELS = pathlib.Path(__file__).resolve().parents[1] / "assets" / "models"


def mat(color, rough=0.7, glow=None, strength=1.0):
    return Material(color, rough, 0.0, glow, strength)


PAINT = {
    "skin": mat("#f6bd95", 0.55), "skin-dad": mat("#eaa880", 0.6), "blush": mat("#f58f86", 0.7),
    "hair": mat("#eeb765", 0.6), "hair-d": mat("#d6954a", 0.65), "hair-l": mat("#f9d493", 0.55), "stubble": mat("#c98f6c", 0.8),
    "brown": mat("#6b3f24", 0.6), "eye": mat("#2a1a1e", 0.18), "white": mat("#fffaf2", 0.35),
    "shine": mat("#ffffff", 0.3, "#ffffff", 0.6), "mouth": mat("#8c2f3c", 0.6), "lip": mat("#d8606a", 0.6),
    "pink": mat("#f0407f", 0.7), "pink-d": mat("#c92764", 0.75), "pink-l": mat("#ffa3c4", 0.75),
    "shirt": mat("#fff1f0", 0.8), "gold": mat("#ffc63d", 0.35), "sole": mat("#fff6ea", 0.7),
    "jacket": mat("#5b6ea6", 0.75), "jacket-d": mat("#43538a", 0.8), "tee": mat("#f4efe6", 0.8),
    "jeans": mat("#4f7fc4", 0.8), "jeans-d": mat("#3a62a0", 0.8), "cap": mat("#5d6276", 0.85),
    "cap-d": mat("#474b5e", 0.85), "trainer": mat("#e9503f", 0.6),
    "case-a": mat("#ffc4d8", 0.85), "case-b": mat("#dcebfb", 0.85), "stripe": mat("#6a9fe0", 0.85),
    "wall": mat("#5a5aa6", 0.95), "wall-l": mat("#6464b2", 0.95), "skirting": mat("#e8d3cf", 0.7),
    "plank-0": mat("#b87a4c", 0.6), "plank-1": mat("#ad7045", 0.6), "plank-2": mat("#c08455", 0.6),
    "rug": mat("#f2a3bd", 1.0), "rug-l": mat("#fbdcdf", 1.0), "rug-h": mat("#e0527f", 1.0),
    "wood": mat("#c98552", 0.65), "wood-d": mat("#9c5f38", 0.7), "cream": mat("#f3e2cf", 0.65),
    "sheet": mat("#fff6f7", 0.9), "quilt": mat("#ff8fb4", 0.95), "quilt-h": mat("#ffd3e1", 0.95),
    "canopy": mat("#ff7fab", 0.95), "canopy-d": mat("#ec5f92", 0.95), "curtain": mat("#f58aa0", 0.95),
    "curtain-d": mat("#de6f8c", 0.95),
    "sky": mat("#f59a62", 1.0, "#f58a4e", 0.5), "sky-l": mat("#fff0c0", 1.0, "#ffd27a", 1.5),
    "hill": mat("#a5587a", 1.0, "#8a4470", 0.25),
    "bulb": mat("#fff0b0", 0.5, "#ffc85a", 2.6), "shade": mat("#ffe0a6", 0.8, "#ffb04d", 1.0),
    "mint": mat("#66d1b0", 0.7), "sun": mat("#ffcf4a", 0.6), "coral": mat("#ff7259", 0.65),
    "blue": mat("#4b9ae8", 0.6), "leaf": mat("#4fae62", 0.7), "leaf-d": mat("#348a50", 0.7),
    "plum": mat("#8a5bc7", 0.7), "teddy": mat("#b9793f", 0.95), "teddy-l": mat("#ecc391", 0.95),
    "paper": mat("#fffaf0", 0.9), "grey": mat("#cfc9e2", 0.95),
}


def face(m, skin, eye, x, y, spread, size, brow=None):
    """Eyes on the front of a head whose front is at `x`: tall, dark and shining."""
    for s in (-1, 1):
        m.ball("eye", (x, y, s * spread), (size * 0.35, size * 1.3, size))
        m.ball("shine", (x + size * 0.14, y + size * 0.3, s * spread + size * 0.18), size * 0.3, n=3)


# --- Agnes -----------------------------------------------------------------------

def agnes():
    hips = Toy()
    hips.ball("pink", (0, 0.0, 0), (0.33, 0.28, 0.37))

    body = Toy()
    body.lathe("pink", (0, 0, 0), [(0.0, 0.3), (0.12, 0.295), (0.155, 0.26), (0.172, 0.18), (0.18, 0.06),
                                   (0.17, -0.03), (0.0, -0.06)], scale=(0.92, 1.05))
    body.lathe("shirt", (0, 0, 0), [(0.0, 0.4), (0.075, 0.395), (0.13, 0.36), (0.166, 0.29), (0.176, 0.2),
                                    (0.0, 0.18)], scale=(0.9, 1.02))
    body.soft("pink", (0.132, 0.245, 0), (0.06, 0.18, 0.2), 0.028, turn=(0, 0, 12))
    for s in (-1, 1):
        body.limb("pink-d", (0.135, 0.31, s * 0.08), (0.02, 0.41, s * 0.09), 0.02)
        body.limb("pink-d", (0.02, 0.41, s * 0.09), (-0.14, 0.27, s * 0.06), 0.02)
        body.ball("gold", (0.158, 0.305, s * 0.08), 0.042, n=4)
    body.cutout("white", heart(0.1), 0.02, (0.166, 0.235, 0), (0, 90, 0))

    head = Toy()
    head.ball("skin", (0.01, 0.27, 0), (0.55, 0.52, 0.58), n=9)
    for s in (-1, 1):
        head.ball("skin", (-0.01, 0.24, s * 0.285), (0.09, 0.12, 0.07))
        head.ball("blush", (0.222, 0.185, s * 0.15), (0.05, 0.055, 0.09))
    face(head, "skin", "eye", 0.262, 0.262, 0.098, 0.085)
    head.ball("skin", (0.29, 0.21, 0), (0.05, 0.04, 0.05))
    # An open, delighted mouth with one tooth showing.
    head.ball("mouth", (0.253, 0.143, 0), (0.05, 0.075, 0.12))
    head.ball("lip", (0.266, 0.122, 0), (0.03, 0.03, 0.06))
    head.soft("white", (0.272, 0.168, 0), (0.025, 0.025, 0.06), 0.01)
    # Hair: a soft cap of it, a parted fringe swept to one side, feathery ends
    # that flick out at the neck, and the topknot.
    head.ball("hair", (-0.045, 0.325, 0), (0.6, 0.53, 0.64), n=10,
              warp=lambda p: (min(p[0], 0.1 + max(0, p[1]) * 0.62), p[1] * (1 if p[1] > 0 else 0.8), p[2]))
    for z, y, w, tilt, shade in ((0.2, 0.42, 0.24, -38, "hair"), (0.06, 0.475, 0.3, -14, "hair-l"),
                                 (-0.14, 0.445, 0.28, 26, "hair")):
        head.ball(shade, (0.185, y, z), (0.17, 0.085, w), turn=(tilt, 0, -32), n=8)
    for k in range(9):
        t = (k / 8 - 0.5) * 2.7
        x, z = -math.cos(t) * 0.29, math.sin(t) * 0.3
        out = 1.24 if k % 2 else 1.12
        head.limb(("hair", "hair-l")[k % 2], (x * 0.86 - 0.02, 0.22, z * 0.9),
                  (x * out - 0.02, 0.055 + 0.03 * (k % 2), z * out), 0.075, 0.008, n=12)
    for s in (-1, 1):
        head.limb("hair-l", (0.06, 0.33, s * 0.285), (0.085, 0.16, s * 0.312), 0.04, 0.006, n=10)
    head.ball("pink", (-0.03, 0.6, 0), (0.13, 0.07, 0.13))
    for a in range(5):
        t = math.tau * a / 5 + 0.3
        head.limb("hair-l" if a % 2 else "hair", (-0.03, 0.62, 0),
                  (-0.03 + math.cos(t) * 0.17, 0.72 + 0.025 * (a % 2), math.sin(t) * 0.17), 0.05, 0.008, n=10)
    head.limb("hair-l", (-0.03, 0.62, 0), (-0.05, 0.8, 0.01), 0.055, 0.008, n=10)

    arm, hand = Toy(), Toy()
    arm.limb("shirt", (0, 0, 0), (0, -0.15, 0), 0.075, 0.066)
    for i, (x, y, z) in enumerate(((0.07, -0.03, 0.02), (0.05, -0.1, 0.045), (-0.02, -0.06, 0.068),
                                   (-0.05, -0.12, 0.045), (-0.02, -0.06, -0.068), (0.045, -0.09, -0.05))):
        arm.ball("pink-l", (x * 0.96, y, z * 0.96), 0.03, n=3)
    hand.limb("shirt", (0, 0, 0), (0, -0.1, 0), 0.066, 0.06)
    hand.limb("pink-l", (0, -0.115, 0), (0, -0.125, 0), 0.066)
    hand.ball("skin", (0, -0.185, 0), (0.115, 0.125, 0.105))
    hand.limb("skin", (0.03, -0.17, 0), (0.07, -0.19, 0.0), 0.027, 0.022)

    thigh, foot = Toy(), Toy()
    thigh.limb("pink", (0, 0, 0), (0, -0.11, 0), 0.105, 0.095)
    foot.limb("pink", (0, 0, 0), (0, -0.06, 0), 0.095, 0.1)
    foot.limb("pink-d", (0, -0.075, 0), (0, -0.078, 0), 0.104)
    foot.soft("sole", (0.045, -0.178, 0), (0.25, 0.045, 0.155), (0.075, 0.02, 0.075))
    foot.ball("pink-l", (0.045, -0.135, 0), (0.24, 0.12, 0.15))
    foot.ball("white", (0.135, -0.145, 0), (0.08, 0.075, 0.12))
    return {"hips": hips, "body": body, "head": head, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


# --- Dad ---------------------------------------------------------------------------

def dad():
    hips = Toy()
    hips.soft("jeans", (0, 0.0, 0), (0.42, 0.34, 0.54), 0.15)
    hips.soft("wood-d", (0, 0.14, 0), (0.44, 0.07, 0.55), (0.17, 0.03, 0.17))
    hips.soft("gold", (0.215, 0.14, 0), (0.03, 0.07, 0.09), 0.012)

    body = Toy()
    # The bomber jacket, round over a little belly, open on a tee.
    body.lathe("jacket", (0, 0, 0), [(0.0, 0.76), (0.13, 0.755), (0.26, 0.7), (0.335, 0.58), (0.352, 0.4),
                                     (0.335, 0.2), (0.315, 0.12), (0.0, 0.1)], scale=(0.82, 1.08), n=28)
    body.lathe("jacket-d", (0, 0, 0), [(0.0, 0.17), (0.305, 0.165), (0.33, 0.12), (0.315, 0.05), (0.0, 0.03)],
               scale=(0.84, 1.06), n=28)
    body.lathe("jacket-d", (0.02, 0.76, 0), [(0.13, 0.07), (0.165, 0.05), (0.175, 0.0), (0.16, -0.05), (0.0, -0.07)],
               turn=(0, 0, -8), scale=(1, 1.1))
    body.ball("tee", (0.16, 0.655, 0), (0.24, 0.27, 0.23), turn=(0, 0, 32))
    body.limb("gold", (0.262, 0.14, 0), (0.291, 0.4, 0), 0.014, n=6)
    body.limb("gold", (0.291, 0.4, 0), (0.274, 0.55, 0), 0.014, n=6)
    for s in (-1, 1):
        body.limb("jacket-d", (0.275, 0.55, s * 0.02), (0.13, 0.78, s * 0.14), 0.035, 0.045, n=10)
        body.limb("jacket-d", (0.245, 0.24, s * 0.19), (0.262, 0.34, s * 0.21), 0.02, n=8)
    body.limb("skin-dad", (0.0, 0.7, 0), (0.01, 0.86, 0), 0.115)

    head = Toy()
    head.soft("skin-dad", (0.015, 0.27, 0), (0.54, 0.56, 0.54), (0.25, 0.26, 0.25), n=8)
    head.ball("stubble", (0.035, 0.145, 0), (0.525, 0.33, 0.525), n=8)
    head.ball("skin-dad", (0.225, 0.165, 0), (0.14, 0.2, 0.27))
    for s in (-1, 1):
        head.ball("skin-dad", (0.0, 0.25, s * 0.28), (0.1, 0.15, 0.08))
        head.soft("brown", (0.0, 0.32, s * 0.262), (0.13, 0.2, 0.04), 0.018)
        head.ball("blush", (0.245, 0.2, s * 0.15), (0.05, 0.05, 0.085))
    face(head, "skin-dad", "eye", 0.274, 0.3, 0.092, 0.07)
    # Brows up, one higher: he is acting at least half of this.
    head.limb("brown", (0.277, 0.385, 0.05), (0.262, 0.41, 0.145), 0.021, 0.015)
    head.limb("brown", (0.277, 0.372, -0.05), (0.262, 0.376, -0.145), 0.021, 0.015)
    head.ball("skin-dad", (0.315, 0.245, 0), (0.12, 0.1, 0.11))
    for s in (-1, 1):
        head.limb("brown", (0.318, 0.182, s * 0.02), (0.272, 0.16, s * 0.13), 0.04, 0.02)
        head.limb("brown", (0.272, 0.16, s * 0.13), (0.252, 0.188, s * 0.165), 0.02, 0.01)
    head.ball("mouth", (0.283, 0.118, 0), (0.045, 0.04, 0.1))
    # The flat cap.
    head.ball("brown", (-0.05, 0.36, 0), (0.52, 0.36, 0.565), n=7,
              warp=lambda p: (min(p[0], 0.12), p[1], p[2]))
    head.ball("cap", (-0.015, 0.5, 0), (0.69, 0.27, 0.68), turn=(0, 0, -7), n=8)
    head.ball("cap", (0.09, 0.505, 0), (0.56, 0.22, 0.58), turn=(0, 0, -10), n=7)
    head.soft("cap-d", (0.29, 0.425, 0), (0.29, 0.05, 0.42), (0.14, 0.024, 0.2), turn=(0, 0, -14))
    head.ball("cap-d", (-0.01, 0.637, 0), (0.07, 0.04, 0.07))

    arm, hand = Toy(), Toy()
    arm.limb("jacket", (0, 0, 0), (0, -0.3, 0), 0.128, 0.108)
    hand.limb("jacket", (0, 0, 0), (0, -0.23, 0), 0.108, 0.095)
    hand.limb("jacket-d", (0, -0.25, 0), (0, -0.275, 0), 0.1)
    hand.ball("skin-dad", (0, -0.4, 0), (0.18, 0.2, 0.165))
    hand.limb("skin-dad", (0.05, -0.37, 0.02), (0.105, -0.41, 0.02), 0.042, 0.034)

    thigh, foot = Toy(), Toy()
    thigh.limb("jeans", (0, 0, 0), (0, -0.36, 0), 0.148, 0.122)
    foot.limb("jeans", (0, 0, 0), (0, -0.27, 0), 0.122, 0.118)
    foot.limb("jeans-d", (0, -0.3, 0), (0, -0.315, 0), 0.127)
    foot.soft("sole", (0.075, -0.462, 0), (0.42, 0.065, 0.22), (0.11, 0.03, 0.11))
    foot.ball("trainer", (0.055, -0.4, 0), (0.37, 0.19, 0.205))
    foot.ball("white", (0.22, -0.415, 0), (0.13, 0.11, 0.18))
    foot.limb("white", (0.1, -0.325, -0.05), (0.1, -0.325, 0.05), 0.012, n=6)
    foot.limb("white", (0.145, -0.345, -0.05), (0.145, -0.345, 0.05), 0.012, n=6)
    return {"hips": hips, "body": body, "head": head, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


def pillows():
    a = Toy()
    a.pillow("case-a", (0, 0, 0), (0.72, 0.5, 0.27))
    for s, turn in ((1, (0, 0, 0)), (-1, (0, 180, 0))):
        a.cutout("rug-h", heart(0.2), 0.03, (0, 0.01, s * 0.128), turn)
    b = Toy()
    b.pillow("case-b", (0, 0, 0), (0.98, 0.64, 0.33))
    for x in (-0.27, 0, 0.27):
        b.soft("stripe", (x, 0, 0), (0.07, 0.56 - abs(x) * 0.1, 0.348 - abs(x) * 0.09), (0.03, 0.27, 0.17))
    f = Toy()
    f.soft("white", (0, 0, 0), (0.17, 0.012, 0.07), (0.08, 0.006, 0.034), warp=lambda p: (p[0], p[1] + p[0] * p[0] * 3, p[2]))
    return {"pillow-agnes": a, "pillow-dad": b, "feather": f}


# --- The bedroom ---------------------------------------------------------------------

def room():
    m, rng = Toy(), random.Random(4)
    # Floorboards, each its own shade, running into the room.
    for i in range(34):
        x = -8.4 + i * 0.52
        z = 6.4
        while z > -3.0:
            length = rng.uniform(1.6, 3.0)
            end = max(-3.0, z - length)
            m.box(f"plank-{rng.randrange(3)}", (x, -0.05, (z + end) / 2), (0.5, 0.1, z - end - 0.02), bevel=0.012)
            z = end
    m.box("wood-d", (0, -0.12, 1.7), (18, 0.1, 9.6))
    for i in range(24):
        m.box("wall" if i % 2 else "wall-l", (-8.6 + i * 0.75, 2.6, -3.1), (0.75, 5.4, 0.2))
    m.soft("skirting", (0, 0.16, -2.96), (18, 0.34, 0.12), 0.04)
    m.soft("skirting", (0, 4.35, -2.98), (18, 0.12, 0.1), 0.04)
    # The rug they fight on.
    m.cutout("rug-l", ellipse(8.7, 3.5, 64), 0.05, (0, 0.02, 0.25), (-90, 0, 0))
    m.cutout("rug", ellipse(8.2, 3.1, 64), 0.06, (0, 0.03, 0.25), (-90, 0, 0))
    m.cutout("rug-l", ellipse(6.6, 2.3, 64), 0.062, (0, 0.034, 0.25), (-90, 0, 0))
    m.cutout("rug", ellipse(6.3, 2.05, 64), 0.064, (0, 0.038, 0.25), (-90, 0, 0))
    m.cutout("rug-h", heart(1.9), 0.066, (0, 0.042, 0.1), (-90, 0, 0))
    window(m)
    bed(m)
    shelves(m)
    tipi(m)
    basket(m, rng)
    nightstand(m)
    # Fairy lights, looped under the bunting.
    for i in range(49):
        t = i / 48
        x, y = -7.4 + t * 14.8, 3.86 - 0.3 * abs(math.sin(t * math.pi * 6))
        if abs(x) > 2.1:
            m.ball("bulb", (x, y, -2.86), 0.085, n=3)
    # Drawings on the wall, and bunting.
    for x, y, shape, paint, tilt in ((-2.42, 2.35, "heart", "coral", 4), (-2.46, 3.15, "star", "sun", -5),
                                     (2.36, 1.9, "sun", "sun", 5), (2.4, 2.8, "heart", "pink", -3)):
        m.box("paper", (x, y, -2.97), (0.62, 0.7, 0.03), (0, 0, tilt))
        outline = {"heart": heart(0.36), "star": star(0.44), "sun": star(0.46, 0.72, 10)}[shape]
        m.cutout(paint, outline, 0.03, (x, y, -2.945), (0, 0, tilt))
    colours = ("coral", "sun", "mint", "pink", "blue")
    for i in range(31):
        t = i / 30
        x = -7.4 + t * 14.8
        y = 4.2 - 0.34 * abs(math.sin(t * math.pi * 4))
        m.cutout(colours[i % 5], [(-0.16, 0.1), (0, -0.24), (0.16, 0.1)], 0.03, (x, y, -2.9))
    return m


def window(m):
    m.box("sky", (0, 2.45, -2.99), (2.5, 2.1, 0.04))
    m.cutout("sky-l", ellipse(0.75, 0.75), 0.03, (0.35, 2.35, -2.96))
    m.cutout("hill", ellipse(2.2, 1.1), 0.03, (-0.55, 1.45, -2.955))
    m.cutout("hill", ellipse(1.7, 0.7), 0.03, (0.75, 1.42, -2.95))
    for x in (-1.3, 0, 1.3):
        m.soft("cream", (x, 2.45, -2.92), (0.12 if x else 0.08, 2.3, 0.14), 0.03)
    for y in (1.4, 2.6, 3.52):
        m.soft("cream", (0, y, -2.92), (2.7, 0.12 if y != 2.6 else 0.07, 0.14), 0.03)
    m.soft("cream", (0, 1.34, -2.78), (3.0, 0.1, 0.42), 0.04)
    for s in (-1, 1):
        for k in range(5):
            x = s * (1.25 + k * 0.13)
            m.limb("curtain" if k % 2 else "curtain-d", (x, 3.7, -2.78), (x + s * 0.1, 1.0, -2.76), 0.09, 0.11, n=10)
        m.ball("sun", (s * 1.95, 3.75, -2.76), 0.16)
    m.limb("wood-d", (-1.95, 3.75, -2.76), (1.95, 3.75, -2.76), 0.045)
    for x, leaf in ((-0.8, "leaf"), (0.95, "leaf-d")):
        m.lathe("coral", (x, 1.39, -2.72), [(0.0, 0.2), (0.14, 0.2), (0.13, 0.12), (0.095, 0.0), (0, 0)])
        for a in range(6):
            t = math.tau * a / 6
            m.ball(leaf, (x + math.cos(t) * 0.11, 1.72 + 0.05 * (a % 3), -2.72 + math.sin(t) * 0.08),
                   (0.12, 0.28, 0.08), turn=(0, 0, -math.cos(t) * 38))


def bed(m):
    x, z = -4.85, -1.35
    for px in (-1.3, 1.3):
        for pz in (-1.2, 1.2):
            m.soft("cream", (x + px, 0.5, z + pz), (0.16, 1.0, 0.16), 0.06)
            m.ball("sun", (x + px, 1.06, z + pz), 0.2)
    m.soft("cream", (x, 0.42, z), (2.7, 0.3, 2.4), 0.08)
    m.soft("cream", (x - 1.3, 0.95, z), (0.12, 1.1, 2.3), (0.05, 0.4, 0.4))
    m.cutout("pink", heart(0.5), 0.05, (x - 1.22, 1.05, z), (0, 90, 0))
    m.soft("sheet", (x, 0.66, z), (2.55, 0.34, 2.3), 0.14)
    m.soft("quilt", (x + 0.35, 0.72, z), (1.95, 0.36, 2.44), 0.16)
    for i in range(3):
        for j in range(3):
            m.cutout("quilt-h", heart(0.3), 0.03, (x - 0.25 + i * 0.58, 0.9, z - 0.7 + j * 0.7), (-90, 0, 0))
    m.soft("quilt-h", (x - 0.62, 0.78, z), (0.32, 0.32, 2.42), 0.13)
    for dz, paint in ((-0.55, "case-a"), (0.5, "case-b")):
        m.pillow(paint, (x - 0.98, 1.05, z + dz), (0.85, 0.6, 0.32), (0, 90, 0))
    # The canopy, gathered to a ring over the headboard.
    m.ball("sun", (x - 0.9, 4.0, z - 0.6), 0.2)
    for k in range(11):
        t = k / 10
        bx, bz = x - 1.5 + 0.35 * math.sin(t * math.pi) + t * 0.1, z - 1.35 + t * 2.6
        m.limb("canopy" if k % 2 else "canopy-d", (x - 0.9, 3.95, z - 0.6), (bx, 0.5, bz), 0.1, 0.16, n=10)
    for k in range(9):
        t = k / 8
        px, py, pz = x - 0.85 - 0.45 * t, 3.75 - 2.5 * t, z - 0.45 + 1.7 * t
        m.ball("bulb", (px + 0.08, py + 0.04 * math.sin(k * 2.1), pz + 0.06), 0.1, n=4)
    plush(m, (x - 0.35, 1.02, z + 0.1), "grey", "white", 0.95, 35, "cat")


def plush(m, at, fur, light, size, yaw, kind):
    """A sitting cuddly toy, facing the room."""
    part = Toy()
    part.ball(fur, (0, 0.2, 0), (0.36, 0.42, 0.4))
    part.ball(light, (0.07, 0.19, 0), (0.28, 0.32, 0.3))
    part.ball(fur, (0.03, 0.53, 0), (0.38, 0.36, 0.42))
    part.ball(light, (0.18, 0.48, 0), (0.14, 0.13, 0.18))
    part.ball("eye", (0.245, 0.51, 0), (0.05, 0.04, 0.06))
    for s in (-1, 1):
        part.ball("eye", (0.2, 0.57, s * 0.09), 0.05, n=4)
        part.ball(fur, (0.16, 0.08, s * 0.17), (0.26, 0.16, 0.16))
        part.ball(light, (0.285, 0.09, s * 0.17), (0.04, 0.1, 0.1))
        part.limb(fur, (0.04, 0.33, s * 0.17), (0.14, 0.2, s * 0.24), 0.065)
        if kind == "bear":
            part.ball(fur, (0.0, 0.7, s * 0.15), 0.15)
            part.ball(light, (0.04, 0.7, s * 0.15), 0.09)
        elif kind == "bunny":
            part.limb(fur, (0, 0.66, s * 0.08), (-0.04, 0.98, s * 0.13), 0.055, 0.045)
        elif kind == "cat":
            part.cone(fur, (0.0, 0.73, s * 0.13), 0.09, 0.17, 8)
    for name, (ps, ns, idx) in part.groups.items():
        m.skin(name, [tuple(v * size for v in p) for p in ps],
               [tuple(idx[i:i + 3]) for i in range(0, len(idx), 3)], at, (0, -yaw, 0), ns)


def shelves(m):
    x, z = 3.45, -2.5
    m.box("cream", (x, 1.35, z - 0.3), (1.7, 2.7, 0.06))
    for s in (-1, 1):
        m.soft("cream", (x + s * 0.85, 1.35, z), (0.1, 2.7, 0.66), 0.03)
    for y in (0.08, 0.75, 1.42, 2.09):
        m.soft("cream", (x, y, z), (1.75, 0.09, 0.66), 0.03)
    m.wedge("pink", (x, 3.12, z), (2.0, 0.85, 0.72))
    m.cutout("cream", heart(0.36), 0.05, (x, 3.0, z + 0.37))
    rng = random.Random(9)
    paints = ("coral", "blue", "sun", "mint", "plum", "pink", "leaf")
    for y in (0.8, 1.47):
        bx = x - 0.74
        while bx < x + (0.05 if y < 1 else 0.6):
            w, h = rng.uniform(0.07, 0.13), rng.uniform(0.36, 0.52)
            m.box(rng.choice(paints), (bx + w / 2, y + h / 2, z + 0.02), (w, h, 0.4), bevel=0.012)
            bx += w + 0.008
    plush(m, (x + 0.42, 0.79, z + 0.05), "mint", "white", 0.62, 90, "bunny")
    m.ball("coral", (x - 0.45, 2.33, z), 0.38)
    m.ball("sun", (x - 0.45, 2.33, z), (0.39, 0.1, 0.39))
    plush(m, (x + 0.35, 2.13, z), "plum", "case-a", 0.7, 80, "cat")
    m.soft("sun", (x - 0.4, 0.33, z + 0.05), (0.7, 0.4, 0.5), 0.05)
    m.soft("blue", (x + 0.4, 0.33, z + 0.05), (0.7, 0.4, 0.5), 0.05)


def tipi(m):
    x, z = 5.65, -1.6
    top = (x, 3.1, z)
    n = 7
    feet = [(x + math.cos(math.tau * i / n + 0.25) * 1.45, 0, z + math.sin(math.tau * i / n + 0.25) * 1.3) for i in range(n)]
    for i in range(n):
        a, b = feet[i], feet[(i + 1) % n]
        paint = "cream" if i % 2 else "canopy"
        front = i == 2
        if not front:
            m.polygon(paint, [a, b, top], (x, 0.6, z))
        else:
            mid = tuple(top[k] * 0.42 + (a[k] + b[k]) / 2 * 0.58 for k in range(3))
            m.polygon("cream", [a, tuple(a[k] * 0.72 + b[k] * 0.28 for k in range(3)), mid, top], (x, 0.6, z))
            m.polygon("cream", [tuple(a[k] * 0.28 + b[k] * 0.72 for k in range(3)), b, top, mid], (x, 0.6, z))
        past = tuple(top[k] + (top[k] - a[k]) * 0.14 for k in range(3))
        m.limb("wood", a, past, 0.045, 0.035, n=8)
    m.pillow("sun", (x - 1.3, 0.25, z + 1.35), (0.7, 0.5, 0.26), (-60, 20, 0))


def basket(m, rng):
    x, z = -2.0, -2.2
    m.lathe("wood", (x, 0, z), [(0.0, 0.5), (0.56, 0.5), (0.6, 0.62), (0.66, 0.62), (0.64, 0.5), (0.52, 0.0), (0, 0)], n=24)
    for y in (0.12, 0.27, 0.42):
        m.lathe("wood-d", (x, y, z), [(0.5 + y * 0.24, 0.03), (0.565 + y * 0.24, 0.0), (0.5 + y * 0.24, -0.03)], n=24)
    plush(m, (x - 0.25, 0.42, z + 0.05), "teddy", "teddy-l", 0.95, 70, "bear")
    plush(m, (x + 0.27, 0.45, z + 0.02), "white", "case-a", 0.85, 105, "bunny")
    m.ball("coral", (1.75, 0.29, -2.1), 0.58, n=8)
    m.ball("white", (1.75, 0.29, -2.1), (0.587, 0.2, 0.587), turn=(20, 0, 25), n=8)
    paints = ("coral", "blue", "sun", "mint", "plum")
    for bx, bz, y, yaw in ((-2.95, -1.75, 0.13, 20), (-2.65, -1.55, 0.13, 50), (-2.8, -1.68, 0.39, 5),
                           (2.4, -1.5, 0.13, 30)):
        m.soft(rng.choice(paints), (bx, y, bz), (0.26, 0.26, 0.26), 0.035, (0, yaw, 0))


def nightstand(m):
    x, z = -3.05, -2.5
    m.soft("cream", (x, 0.45, z), (0.75, 0.8, 0.6), 0.05)
    for y in (0.3, 0.62):
        m.soft("pink-l", (x, y, z + 0.29), (0.6, 0.25, 0.05), 0.02)
        m.ball("gold", (x, y, z + 0.33), 0.07, n=4)
    m.lathe("mint", (x, 0.86, z), [(0.0, 0.3), (0.05, 0.3), (0.06, 0.2), (0.15, 0.1), (0.13, 0.0), (0, 0)])
    m.lathe("shade", (x, 1.15, z), [(0.0, 0.42), (0.17, 0.42), (0.32, 0.0), (0.0, 0.02)])


def main():
    MODELS.mkdir(parents=True, exist_ok=True)
    out = {"room": room(), **pillows()}
    for who, parts in (("agnes", agnes()), ("dad", dad())):
        out.update({f"{who}-{name}": part for name, part in parts.items()})
    for name, mesh in out.items():
        mesh.write(MODELS / f"{name}.glb", PAINT, name)
    print(f"{len(out)} models, {sum(len(g[2]) // 3 for m in out.values() for g in m.groups.values())} triangles")


if __name__ == "__main__":
    main()
