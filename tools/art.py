"""Builds every model: the two fighters limb by limb, their pillows, the
bedroom and what lies about in it.

    python3 tools/art.py
"""
import math
import pathlib
import random

import alma
import costumes
import mom
from glb import Material
from toy import Toy, ellipse, heart, star

MODELS = pathlib.Path(__file__).resolve().parents[1] / "assets" / "models"


def mat(color, rough=0.7, glow=None, strength=1.0):
    return Material(color, rough, 0.0, glow, strength)


PAINT = {
    "skin": mat("#f6bd95", 0.55), "skin-dad": mat("#f2b793", 0.58), "blush": mat("#f58f86", 0.7),
    "hair": mat("#eeb765", 0.6), "hair-d": mat("#d6954a", 0.65), "hair-l": mat("#f9d493", 0.55),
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
    "patch": mat("#d8a5e8", 0.9), "teddy-d": mat("#7d4c26", 0.95),
    "rex": mat("#5cbf6a", 0.7), "rex-l": mat("#eef0b0", 0.8), "rex-d": mat("#2f7d4a", 0.7), "spike": mat("#ff9d3c", 0.65),
    "case-t": mat("#bfe8d4", 0.85), "case-r": mat("#6c62c8", 0.85),
    "sandy": mat("#b88d58", 0.75), "sandy-l": mat("#d3aa70", 0.75), "rosy": mat("#f27f78", 0.75),
    "sweat": mat("#e07a3c", 0.9), "sweat-d": mat("#bf5f28", 0.9), "band": mat("#e07a3c", 0.9), "band-l": mat("#e07a3c", 0.9),
    "print": mat("#fff3dc", 0.85), "print-d": mat("#262230", 0.85), "jogger": mat("#4a4f66", 0.9), "jogger-d": mat("#363a4e", 0.9),
    "creeper": mat("#49b85a", 0.7), "case-c": mat("#fff6ea", 0.85), "pine": mat("#2f8a55", 0.85),
    "flash": mat("#ffcf3a", 1.0, "#ffb020", 1.3), "flash-c": mat("#ffffff", 1.0, "#fff6d8", 1.3),
    "guard": mat("#5cb8ff", 1.0, "#3c9cff", 1.2), "puff": mat("#fff4e6", 1.0),
    "show-a": mat("#e0457f", 1.0, "#d83a78", 0.42), "show-a2": mat("#ff6a9d", 1.0, "#ff5c96", 0.42),
    "show-b": mat("#3a6fd8", 1.0, "#2f62d0", 0.42), "show-b2": mat("#5a90f2", 1.0, "#4a80ee", 0.42),
    "paper": mat("#fffaf0", 0.9), "grey": mat("#cfc9e2", 0.95), **costumes.PAINT, **alma.PAINT, **mom.PAINT,
}


MOODS = ("", "-hurt", "-sleep")


def face(m, mood, x, y, spread, size):
    """Eyes on the front of a head whose front is at `x`: tall, dark and
    shining; screwed shut when hurt; two soft curves asleep."""
    for s in (-1, 1):
        z = s * spread
        if mood == "-hurt":
            for up in (-1, 1):
                m.limb("eye", (x + 0.014, y, z - s * size * 0.45), (x + 0.004, y + up * size * 0.5, z + s * size * 0.5),
                       size * 0.17, n=8)
        elif mood == "-sleep":
            last = None
            for k in range(6):
                t = math.pi * k / 5
                here = (x + 0.012 - abs(k - 2.5) * 0.002, y - math.sin(t) * size * 0.42, z + math.cos(t) * size * 0.62)
                if last:
                    m.limb("eye", last, here, size * 0.14, n=8)
                last = here
        else:
            m.ball("eye", (x, y, z), (size * 0.35, size * 1.3, size))
            m.ball("shine", (x + size * 0.14, y + size * 0.3, z + size * 0.18), size * 0.3, n=3)


def grin(m, mood, x, y, w, h, mouth="mouth"):
    if mood == "-sleep":
        m.ball(mouth, (x, y, 0), (0.03, h * 0.35, w * 0.3))
    elif mood == "-hurt":
        m.ball(mouth, (x, y - h * 0.15, 0), (0.05, h * 1.25, w * 0.75))
    else:
        m.ball(mouth, (x, y, 0), (0.05, h, w))


# --- Agnes -----------------------------------------------------------------------

def agnes_head(mood, bare=False):
    head = Toy()
    head.ball("skin", (0.01, 0.27, 0), (0.55, 0.52, 0.58), n=9)
    for s in (-1, 1):
        head.ball("skin", (-0.01, 0.24, s * 0.285), (0.09, 0.12, 0.07))
        head.ball("blush", (0.222, 0.185, s * 0.15), (0.05, 0.055, 0.09))
    face(head, mood, 0.262, 0.262, 0.098, 0.085)
    head.ball("skin", (0.29, 0.21, 0), (0.05, 0.04, 0.05))
    # An open, delighted mouth with one tooth showing.
    grin(head, mood, 0.253, 0.143, 0.12, 0.075)
    if not mood:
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
    if bare:
        return head
    head.ball("pink", (-0.03, 0.6, 0), (0.13, 0.07, 0.13))
    for a in range(5):
        t = math.tau * a / 5 + 0.3
        head.limb("hair-l" if a % 2 else "hair", (-0.03, 0.62, 0),
                  (-0.03 + math.cos(t) * 0.17, 0.72 + 0.025 * (a % 2), math.sin(t) * 0.17), 0.05, 0.008, n=10)
    head.limb("hair-l", (-0.03, 0.62, 0), (-0.05, 0.8, 0.01), 0.055, 0.008, n=10)
    return head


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
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


# --- Dad ---------------------------------------------------------------------------

def dad_head(mood):
    head = Toy()
    head.soft("skin-dad", (0.015, 0.27, 0), (0.54, 0.56, 0.54), (0.25, 0.26, 0.25), n=8)
    # Clipped short: hardly more than a shadow.
    head.soft("buzz", (0.008, 0.274, 0), (0.55, 0.572, 0.552), (0.255, 0.266, 0.256), n=10,
              warp=lambda p: (min(p[0], -0.03 + max(0, p[1] - 0.12) * 1.75), max(p[1], -0.03 - min(0, p[0] + 0.1) * -0.5), p[2]))
    for s in (-1, 1):
        head.ball("skin-dad", (0.0, 0.25, s * 0.28), (0.1, 0.15, 0.08))
        head.ball("blush", (0.245, 0.195, s * 0.16), (0.05, 0.05, 0.085))
        # Brows up in the middle: it has been a long day.
        head.limb("umber-l", (0.272, 0.412, s * 0.048), (0.27, 0.404, s * 0.1), 0.017, 0.018, n=9)
        head.limb("umber-l", (0.27, 0.404, s * 0.1), (0.245, 0.376, s * 0.158), 0.018, 0.009, n=9)
    face(head, mood, 0.274, 0.3, 0.092, 0.07)
    head.ball("skin-dad", (0.315, 0.245, 0), (0.12, 0.1, 0.11))
    mom.ring(head, "steel", (0.34, 0.199, 0), 0.024, 0.0058, axis="x", n=22)
    # A moustache that comes down past the corners, a tuft and a beard.
    for s in (-1, 1):
        head.limb("whisker", (0.296, 0.163, s * 0.012), (0.274, 0.146, s * 0.085), 0.03, 0.026, n=10)
        head.limb("whisker", (0.274, 0.146, s * 0.085), (0.252, 0.092, s * 0.122), 0.026, 0.01, n=10)
        for k, (z, y) in enumerate(((0.03, 0.15), (0.06, 0.142), (0.09, 0.128))):
            head.limb("whisker-l", (0.316 - z * 0.3, y + 0.02, s * (z - 0.012)), (0.304 - z * 0.3, y - 0.014, s * (z + 0.012)), 0.008, 0.004, n=6)
    grin(head, mood, 0.268, 0.108, 0.1, 0.04, "lip")
    head.ball("whisker", (0.268, 0.072, 0), (0.035, 0.034, 0.05), n=5)
    head.ball("whisker", (0.2, 0.02, 0), (0.17, 0.085, 0.24), n=8)
    for k in range(7):
        z = (k - 3) * 0.03
        head.limb(("whisker-l", "whisker")[k % 2], (0.268 - abs(z) * 0.5, 0.036 - abs(z) * 0.1, z), (0.256 - abs(z) * 0.6, -0.028 + abs(z) * 0.25, z * 1.1), 0.024, 0.007, n=8)
    return head


def flat_cap(head):
    head.ball("cap", (-0.015, 0.5, 0), (0.69, 0.27, 0.68), turn=(0, 0, -7), n=8)
    head.ball("cap", (0.09, 0.505, 0), (0.56, 0.22, 0.58), turn=(0, 0, -10), n=7)
    head.soft("cap-d", (0.29, 0.425, 0), (0.29, 0.05, 0.42), (0.14, 0.024, 0.2), turn=(0, 0, -14))
    head.ball("cap-d", (-0.01, 0.637, 0), (0.07, 0.04, 0.07))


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
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


# --- Amund ---------------------------------------------------------------------------

BAT = [(0.0, 0.3), (0.12, 0.42), (0.17, 0.27), (0.45, 0.42), (0.95, 0.3), (1.0, -0.1), (0.78, 0.0), (0.62, -0.2),
       (0.42, -0.06), (0.2, -0.3), (0.0, -0.42)]
GHOST = [(-0.5, -0.8), (-0.28, -0.62), (0.0, -0.82), (0.28, -0.62), (0.5, -0.8), (0.52, 0.2), (0.32, 0.68), (0.0, 0.82),
         (-0.32, 0.68), (-0.52, 0.2)]


def both(half, size):
    """An outline from its right half, top to bottom, run anticlockwise."""
    right = [(x * size, y * size) for x, y in half]
    return [(-x, y) for x, y in right if x > 0] + right[::-1]


def amund_head(mood, bare=False):
    head = Toy()
    head.ball("skin", (0.01, 0.265, 0), (0.54, 0.54, 0.56), n=9)
    for s in (-1, 1):
        head.ball("skin", (-0.02, 0.265, s * 0.285), (0.1, 0.15, 0.08))
        head.ball("rosy", (0.212, 0.182, s * 0.155), (0.055, 0.075, 0.11))
        # Brows up: whatever it was, it was very funny.
        head.limb("sandy", (0.268, 0.372, s * 0.055), (0.24, 0.372, s * 0.15), 0.016, 0.01, n=8)
    face(head, mood, 0.262, 0.28, 0.096, 0.076)
    head.ball("skin", (0.285, 0.22, 0), (0.065, 0.05, 0.065))
    grin(head, mood, 0.245, 0.142, 0.19, 0.08)
    if not mood:
        head.soft("white", (0.268, 0.162, 0), (0.03, 0.026, 0.13), (0.012, 0.012, 0.012))
    if bare:
        return head
    # Cropped close, a little longer on top, pushed up at the front.
    head.ball("sandy", (-0.035, 0.33, 0), (0.555, 0.5, 0.585), n=10,
              warp=lambda p: (min(p[0], 0.1 + max(0, p[1] - 0.05) * 0.7), max(p[1], -0.13 + max(0, p[0]) * 0.9), p[2]))
    for k in range(7):
        z = (k - 3) * 0.066
        head.limb(("sandy", "sandy-l")[k % 2], (0.1, 0.505 - abs(z) * 0.32, z),
                  (0.215, 0.535 - abs(z) * 0.42 + 0.014 * (k % 2), z * 1.12 + 0.012), 0.052, 0.014, n=10)
    for k in range(6):
        t = math.tau * k / 6
        head.limb(("sandy-l", "sandy")[k % 2], (-0.03 + math.cos(t) * 0.09, 0.545, math.sin(t) * 0.1),
                  (0.03 + math.cos(t) * 0.12, 0.605, math.sin(t) * 0.13), 0.055, 0.014, n=10)
    return head


def amund():
    hips = Toy()
    hips.ball("jogger", (0, 0.0, 0), (0.33, 0.28, 0.38))

    body = Toy()
    body.lathe("sweat", (0, 0, 0), [(0.0, 0.47), (0.08, 0.465), (0.145, 0.42), (0.18, 0.33), (0.188, 0.2), (0.184, 0.07),
                                    (0.18, 0.0), (0.0, -0.04)], scale=(0.92, 1.05))
    body.lathe("sweat-d", (0, 0, 0), [(0.0, 0.04), (0.18, 0.035), (0.192, 0.01), (0.182, -0.03), (0.0, -0.045)], scale=(0.92, 1.05))
    body.lathe("sweat-d", (0.005, 0.455, 0), [(0.075, 0.03), (0.1, 0.02), (0.105, 0.0), (0.09, -0.025), (0.0, -0.03)], scale=(0.95, 1.1))
    # Bands that are only seen on the tartan shirt.
    for y, r, paint in ((0.11, 0.187, "band"), (0.2, 0.1885, "band-l"), (0.29, 0.186, "band")):
        body.lathe(paint, (0, y, 0), [(r - 0.02, 0.014), (r + 0.0015, 0.012), (r + 0.0015, -0.012), (r - 0.02, -0.014)],
                   scale=(0.92, 1.05))
    # The spooky ones down the front: a skull, a bat and a ghost.
    turn = (0, 78, 0)
    body.ball("print", (0.163, 0.345, 0.045), (0.035, 0.09, 0.095))
    body.soft("print", (0.17, 0.302, 0.045), (0.03, 0.04, 0.055), 0.01)
    for s in (-1, 1):
        body.ball("print-d", (0.181, 0.348, 0.045 + s * 0.022), (0.016, 0.03, 0.025), n=4)
    body.cutout("print-d", both(BAT, 0.088), 0.02, (0.176, 0.225, 0.0), (0, 90, 0))
    body.cutout("print", [(x * 0.085, y * 0.06) for x, y in GHOST], 0.02, (0.17, 0.125, 0.05), turn)
    for s in (-1, 1):
        body.ball("print-d", (0.18, 0.138, 0.05 + s * 0.015), (0.014, 0.018, 0.014), n=3)

    arm, hand = Toy(), Toy()
    arm.limb("sweat", (0, 0, 0), (0, -0.17, 0), 0.082, 0.07)
    arm.limb("band", (0, -0.09, 0), (0, -0.1, 0), 0.0775)
    hand.limb("sweat", (0, 0, 0), (0, -0.1, 0), 0.07, 0.066)
    hand.limb("sweat-d", (0, -0.12, 0), (0, -0.13, 0), 0.068)
    hand.ball("skin", (0, -0.195, 0), (0.12, 0.13, 0.11))
    hand.limb("skin", (0.03, -0.18, 0), (0.075, -0.2, 0.0), 0.028, 0.022)

    thigh, foot = Toy(), Toy()
    thigh.limb("jogger", (0, 0, 0), (0, -0.15, 0), 0.108, 0.094)
    foot.limb("jogger", (0, 0, 0), (0, -0.11, 0), 0.094, 0.088)
    foot.limb("jogger-d", (0, -0.135, 0), (0, -0.142, 0), 0.086)
    foot.soft("sole", (0.05, -0.243, 0), (0.27, 0.045, 0.16), (0.08, 0.02, 0.078))
    foot.ball("creeper", (0.045, -0.195, 0), (0.25, 0.13, 0.152))
    foot.ball("white", (0.145, -0.205, 0), (0.09, 0.08, 0.125))
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


def alma_head(mood):
    head = Toy()
    head.ball("skin", (0.01, 0.268, 0), (0.54, 0.53, 0.56), n=9)
    for s in (-1, 1):
        head.ball("rosy", (0.215, 0.18, s * 0.155), (0.05, 0.06, 0.1))
        head.limb("chest", (0.268, 0.378, s * 0.06), (0.243, 0.374, s * 0.145), 0.013, 0.008, n=8)
    face(head, mood, 0.262, 0.28, 0.098, 0.078)
    head.ball("skin", (0.285, 0.22, 0), (0.055, 0.045, 0.055))
    grin(head, mood, 0.25, 0.14, 0.125, 0.06)
    if not mood:
        head.soft("white", (0.27, 0.153, 0), (0.025, 0.02, 0.085), (0.01, 0.01, 0.01))
    alma.head(head)
    return head


# --- The toys ------------------------------------------------------------------------

def teddy_head(mood):
    head = Toy()
    head.ball("teddy", (0, 0.28, 0), (0.66, 0.58, 0.72), n=9)
    head.ball("teddy-l", (0.24, 0.2, 0), (0.26, 0.24, 0.32), n=7)
    head.ball("eye", (0.365, 0.27, 0), (0.07, 0.06, 0.1))
    for s in (-1, 1):
        head.ball("teddy", (-0.03, 0.54, s * 0.27), (0.17, 0.25, 0.25))
        head.ball("teddy-l" if s < 0 else "patch", (0.035, 0.54, s * 0.27), (0.1, 0.17, 0.17))
        head.limb("teddy-d", (0.275, 0.43, s * 0.07), (0.235, 0.45 + 0.02 * s, s * 0.16), 0.02, 0.014, n=8)
    face(head, mood, 0.29, 0.345, 0.125, 0.075)
    if mood:
        grin(head, mood, 0.36, 0.165, 0.11, 0.07)
    else:
        for s in (-1, 1):
            head.limb("eye", (0.372, 0.165, 0), (0.35, 0.192, s * 0.07), 0.01, n=6)
    # The seam up the back of his head, and a stitch or two.
    for k in range(5):
        t = 0.5 + k * 0.42
        x, y = -math.sin(t) * 0.325, 0.28 + math.cos(t) * 0.285
        head.limb("teddy-d", (x, y, -0.03), (x, y, 0.03), 0.011, n=6)
    return head


def teddy():
    hips = Toy()
    hips.ball("teddy", (0, 0.02, 0), (0.56, 0.42, 0.62), n=8)
    hips.ball("teddy", (-0.29, 0.06, 0), 0.16)
    body = Toy()
    body.ball("teddy", (0, 0.24, 0), (0.62, 0.72, 0.68), n=9)
    body.ball("teddy-l", (0.1, 0.2, 0), (0.45, 0.54, 0.5), n=9)
    body.soft("patch", (0.3, 0.1, 0.12), (0.05, 0.15, 0.15), 0.02, turn=(0, -24, 18))
    # A bow tie, for the occasion.
    for s in (-1, 1):
        body.ball("coral", (0.27, 0.5, s * 0.1), (0.1, 0.15, 0.18), turn=(s * 14, 0, 0))
    body.ball("sun", (0.3, 0.5, 0), 0.085)
    arm, hand = Toy(), Toy()
    arm.limb("teddy", (0, 0, 0), (0, -0.19, 0), 0.135, 0.125)
    hand.limb("teddy", (0, 0, 0), (0, -0.16, 0), 0.125, 0.135)
    hand.ball("teddy-l", (0.05, -0.23, 0), (0.17, 0.17, 0.17))
    thigh, foot = Toy(), Toy()
    thigh.limb("teddy", (0, 0, 0), (0, -0.13, 0), 0.17, 0.155)
    foot.limb("teddy", (0, 0, 0), (0, -0.1, 0), 0.155, 0.15)
    foot.ball("teddy", (0.08, -0.16, 0), (0.42, 0.2, 0.27))
    foot.ball("teddy-l", (0.27, -0.155, 0), (0.06, 0.15, 0.19))
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


def rex_head(mood):
    head = Toy()
    head.ball("rex", (0.02, 0.27, 0), (0.56, 0.54, 0.54), n=9)
    head.ball("rex", (0.3, 0.2, 0), (0.52, 0.3, 0.42), n=9)
    head.ball("rex-l", (0.27, 0.09, 0), (0.48, 0.17, 0.36), n=8)
    if mood == "-hurt":
        head.ball("mouth", (0.4, 0.1, 0), (0.3, 0.16, 0.32))
    for s in (-1, 1):
        head.ball("rex-d", (0.54, 0.27, s * 0.07), 0.05)
        head.ball("rex", (0.13, 0.46, s * 0.15), (0.2, 0.18, 0.17))
        z = s * 0.165
        if mood:
            part = Toy()
            face(part, mood, 0.0, 0.0, 0.0, 0.08)
            for name, (ps, ns, idx) in part.groups.items():
                half = len(idx) // 2
                head.skin(name, ps, [tuple(idx[i:i + 3]) for i in range(0, half, 3)], (0.232, 0.46, z), None, ns)
        else:
            head.ball("white", (0.175, 0.465, z), (0.14, 0.15, 0.13))
            head.ball("eye", (0.232, 0.46, z), (0.05, 0.085, 0.065))
            head.ball("shine", (0.253, 0.48, z + 0.012), 0.022, n=3)
        # Teeth: round ones, he has never bitten anyone.
        for k in range(5):
            t = -0.2 + k * 0.4
            x, tz = 0.29 + math.cos(t) * 0.235, s * math.sin(t) * 0.185
            head.cone("white", (x, 0.105, tz), 0.03, 0.065, 8, (180, 0, 0))
    for k in range(4):
        t = 0.1 + k * 0.52
        head.ball("spike", (-math.sin(t) * 0.285, 0.27 + math.cos(t) * 0.29, 0), (0.17, 0.17, 0.07), turn=(0, 0, math.degrees(t) + 45))
    return head


def rex():
    hips = Toy()
    hips.ball("rex", (-0.02, 0.0, 0), (0.56, 0.46, 0.52), n=8)
    # The tail, in five rounds that get smaller, spikes along the top.
    x, y, r = -0.2, -0.02, 0.19
    for k in range(6):
        nx, ny, nr = x - 0.135, y - 0.05 + k * 0.022, r * 0.8
        hips.limb("rex", (x, y, 0), (nx, ny, 0), r, nr, n=16)
        hips.ball("spike", (x - 0.05, y + r * 1.0, 0), (0.13 - k * 0.012, 0.15 - k * 0.014, 0.06), turn=(0, 0, 30))
        x, y, r = nx, ny, nr
    body = Toy()
    body.lathe("rex", (0, 0, 0), [(0.0, 0.62), (0.13, 0.61), (0.2, 0.52), (0.26, 0.35), (0.285, 0.15), (0.26, -0.02), (0.0, -0.1)],
               scale=(0.96, 1.0), n=24)
    body.ball("rex-l", (0.085, 0.2, 0), (0.42, 0.62, 0.4), n=9)
    for k in range(3):
        body.limb("rex", (0.292 - k * 0.012, 0.08 + k * 0.12, -0.1), (0.292 - k * 0.012, 0.08 + k * 0.12, 0.1), 0.009, n=6)
        body.ball("spike", (-0.25 + k * 0.035, 0.12 + k * 0.17, 0), (0.17, 0.17, 0.07), turn=(0, 0, 55))
    arm, hand = Toy(), Toy()
    arm.limb("rex", (0, 0, 0), (0, -0.16, 0), 0.095, 0.08)
    hand.limb("rex", (0, 0, 0), (0, -0.14, 0), 0.08, 0.085)
    for s in (-1, 0, 1):
        hand.limb("rex-d", (0.02, -0.18, s * 0.045), (0.06, -0.245, s * 0.05), 0.026, 0.016, n=8)
    thigh, foot = Toy(), Toy()
    thigh.limb("rex", (0, 0, 0), (0, -0.17, 0), 0.18, 0.14)
    foot.limb("rex", (0, 0, 0), (0, -0.17, 0), 0.13, 0.12)
    foot.ball("rex", (0.08, -0.255, 0), (0.38, 0.17, 0.27))
    for s in (-1, 0, 1):
        foot.ball("white", (0.25 - abs(s) * 0.02, -0.275, s * 0.08), (0.1, 0.075, 0.07))
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


def pillows():
    """Each held by one end: the grip is at the origin, the rest hangs below."""
    a = Toy()
    a.pillow("case-a", (0, -0.3, 0), (0.54, 0.76, 0.27))
    for s, turn in ((1, (0, 0, 0)), (-1, (0, 180, 0))):
        a.cutout("rug-h", heart(0.24), 0.03, (0, -0.3, s * 0.128), turn)
    b = Toy()
    b.pillow("case-b", (0, -0.4, 0), (0.66, 0.98, 0.33))
    for y in (-0.27, 0, 0.27):
        b.soft("stripe", (0, y - 0.4, 0), (0.58 - abs(y) * 0.1, 0.07, 0.35 - abs(y) * 0.09), (0.28, 0.03, 0.17))
    t = Toy()
    t.pillow("case-t", (0, -0.34, 0), (0.62, 0.84, 0.36))
    for s in (1, -1):
        for x, y, paint in ((-0.1, -0.22, "coral"), (0.1, -0.42, "sun"), (-0.1, -0.46, "blue"), (0.11, -0.22, "case-a")):
            t.soft(paint, (x, y, s * 0.165), (0.16, 0.17, 0.07), 0.018)
    r = Toy()
    r.pillow("case-r", (0, -0.34, 0), (0.58, 0.84, 0.3))
    for s in (1, -1):
        r.cutout("sun", star(0.32), 0.03, (0, -0.34, s * 0.145))
    f = Toy()
    f.soft("white", (0, 0, 0), (0.17, 0.012, 0.07), (0.08, 0.006, 0.034), warp=lambda p: (p[0], p[1] + p[0] * p[0] * 3, p[2]))
    # Christmas trees all year round.
    c = Toy()
    c.pillow("case-c", (0, -0.31, 0), (0.56, 0.8, 0.28))
    for s in (1, -1):
        for x, y, size in ((-0.09, -0.4, 1.0), (0.12, -0.42, 0.72)):
            for k, w in enumerate((0.2, 0.16, 0.11)):
                c.cutout("pine", [(-w * size / 2, 0), (w * size / 2, 0), (0, 0.13 * size)], 0.03 + k * 0.004,
                         (x, y + k * 0.08 * size, s * 0.125))
            c.soft("wood-d", (x, y - 0.02 * size, s * 0.125), (0.035 * size, 0.045, 0.03), 0.006)
            c.cutout("sun", star(0.07 * size), 0.045, (x, y + 0.305 * size, s * 0.122))
            for dx, dy in ((-0.045, 0.03), (0.035, 0.05), (-0.015, 0.11), (0.025, 0.16)):
                c.ball("coral", (x + dx * size, y + dy * size, s * 0.143), 0.026 * size, n=3)
    boo = Toy()
    boo.lathe("puff", (0, 0, 0), [(0.0, 0.62), (0.12, 0.6), (0.22, 0.5), (0.26, 0.34), (0.27, 0.1), (0.31, 0.0), (0.0, 0.03)])
    for s in (-1, 1):
        boo.ball("eye", (s * 0.09, 0.4, 0.235), (0.075, 0.12, 0.05))
        boo.limb("puff", (s * 0.22, 0.26, 0.05), (s * 0.4, 0.36, 0.1), 0.08, 0.05)
    boo.ball("mouth", (0, 0.26, 0.25), (0.09, 0.12, 0.05))
    spark, shield, puff = Toy(), Toy(), Toy()
    spark.cutout("flash", star(1.0, 0.5, 9), 0.02, (0, 0, 0))
    spark.cutout("flash-c", star(0.66, 0.5, 9), 0.02, (0, 0, 0.02))
    shield.cutout("guard", star(1.0, 0.8, 14), 0.02, (0, 0, 0))
    shield.cutout("flash-c", star(0.7, 0.82, 14), 0.02, (0, 0, 0.02))
    puff.ball("puff", (0, 0, 0), 1.0, n=4)
    # What a raised voice looks like, going the way of +X.
    shout = Toy()
    for wide, thick in ((0.3, 0.035), (0.52, 0.045), (0.74, 0.055)):
        arc = [(math.cos(u) * wide, math.sin(u) * wide * 1.1, 0) for u in [(k / 14 - 0.5) * 1.9 for k in range(15)]]
        for k, (one, two) in enumerate(zip(arc, arc[1:])):
            fat = lambda i: thick * (0.25 + 0.75 * math.sin(math.pi * i / 14))
            shout.limb("flash" if wide != 0.52 else "flash-c", one, two, fat(k), fat(k + 1), n=8)
    ball = Toy()
    ball.ball("coral", (0, 0, 0), 0.62, n=8)
    ball.ball("sun", (0, 0, 0), (0.63, 0.2, 0.63), n=8)
    return {"agnes-pillow": a, "dad-pillow": b, "teddy-pillow": t, "rex-pillow": r, "amund-pillow": c, "ghost": boo, "feather": f, "ball": ball,
            "shout": shout, "spark": spark, "shield": shield, "puff": puff}


# --- The stage fighters are chosen on --------------------------------------------------

def showcase():
    """Two halves of a poster, a round stand on each side of the seam."""
    m = Toy()
    for side, back, ray in ((-1, "show-a", "show-a2"), (1, "show-b", "show-b2")):
        tilt = 0.9
        m.polygon(back, [(side * 14, -4, -4), (-tilt, -4, -4), (tilt, 7, -4), (side * 14, 7, -4)][::-side], None)
        cx, cy = side * 2.35, 1.4
        for k in range(16):
            a0, a1 = math.tau * k / 16, math.tau * (k + 0.5) / 16
            tri = [(cx, cy, -3.96)] + [(cx + math.cos(a) * 16, cy + math.sin(a) * 16, -3.96) for a in (a0, a1)]
            # Rays stop at the seam.
            keep = []
            edge = lambda p: side * (p[0] - (p[1] - 1.5) * tilt / 5.5)
            for i in range(3):
                p, q = tri[i], tri[(i + 1) % 3]
                if edge(p) >= 0:
                    keep.append(p)
                if (edge(p) >= 0) != (edge(q) >= 0):
                    t = edge(p) / (edge(p) - edge(q))
                    keep.append(tuple(p[n] + (q[n] - p[n]) * t for n in range(3)))
            if len(keep) >= 3:
                m.polygon(ray, keep, None)
        m.lathe("cream", (cx, -0.2, 0), [(0.0, 0.2), (1.28, 0.2), (1.34, 0.15), (1.34, 0.0), (0, 0)], n=48)
        m.lathe("rug-h" if side < 0 else "blue", (cx, -0.5, 0), [(0.0, 0.32), (1.52, 0.32), (1.6, 0.25), (1.6, 0.0), (0, 0)], n=48)
        for k in range(20):
            t = math.tau * k / 20
            m.ball("bulb", (cx + math.cos(t) * 1.6, -0.31, math.sin(t) * 1.6), 0.1, n=3)
    seam = [(-0.98, -4, -3.9), (-0.82, -4, -3.9), (0.98, 7, -3.9), (0.82, 7, -3.9)]
    m.polygon("white", seam, None)
    return m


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


# A second outfit each, for when both sides pick the same fighter.
ALT = {
    "agnes": {"pink": "#8a5be0", "pink-d": "#6a3fbd", "pink-l": "#c9adff", "shirt": "#fff6d8", "case-a": "#d9c6ff", "rug-h": "#7b4fd0"},
    "amund": {"sweat": "#c22f36", "sweat-d": "#1f2f4a", "band": "#1f2f4a", "band-l": "#f0c24a", "print": "#c22f36",
              "print-d": "#c22f36", "jogger": "#2f3d5c", "jogger-d": "#223048", "creeper": "#ffffff", "case-c": "#cfe9ff"},
    "teddy": {"teddy": "#a9b6d6", "teddy-l": "#eef2fb", "teddy-d": "#6d7a9c", "coral": "#4b9ae8", "case-t": "#ffd2bd"},
    "rex": {"rex": "#b06ad6", "rex-l": "#ffe3f1", "rex-d": "#7c3fa3", "spike": "#45c7c0", "case-r": "#e8527c"},
}


def main():
    MODELS.mkdir(parents=True, exist_ok=True)
    out = {"room": room(), "showcase": showcase()}
    for name, mesh in pillows().items():
        out[name] = mesh
    for who, parts, head in (("agnes", agnes, agnes_head), ("teddy", teddy, teddy_head), ("amund", amund, amund_head),
                             ("rex", rex, rex_head)):
        out.update({f"{who}-{name}": part for name, part in parts().items()})
        out.update({f"{who}-head{mood}": head(mood) for mood in MOODS})
    # The costumes: only the parts that differ get a model of their own.
    for who, base, worn in (("agnes", agnes_head, costumes.agnes_parts()), ("amund", amund_head, costumes.amund_parts()),
                            ("dad", dad_head, costumes.dad_parts()), ("teddy", teddy_head, costumes.teddy_parts(teddy())),
                            ("rex", rex_head, costumes.rex_parts(rex()))):
        for mood in MOODS:
            worn[f"head{mood}"] = base(mood, True) if who in ("agnes", "amund") else base(mood)
            getattr(costumes, who)(worn[f"head{mood}"])
        out.update({f"{who}-{name}-fun": part for name, part in worn.items()})
    # The outfits of the other three are cut differently, so none is a recolour.
    for mood in MOODS:
        out[f"alma-head{mood}"] = alma_head(mood)
        out[f"alma-head{mood}-fun"] = alma_head(mood)
        alma.hat(out[f"alma-head{mood}-fun"])
    for outfit, parts in (("", alma.everyday()), ("-alt", alma.leopard()), ("-fun", alma.pirate())):
        out.update({f"alma-{name}{outfit}": part for name, part in parts.items()})
    out["alma-pillow"] = alma.pillow()
    for mood in MOODS:
        out[f"mom-head{mood}"] = mom.head(mood, face, grin)
        out[f"mom-head{mood}-fun"] = mom.head(mood, face, grin)
        mom.crown(out[f"mom-head{mood}-fun"])
    for outfit, parts in (("", mom.pyjamas()), ("-alt", mom.dress()), ("-fun", mom.queen())):
        out.update({f"mom-{name}{outfit}": part for name, part in parts.items()})
    out["mom-pillow"] = mom.pillow()
    for mood in MOODS:
        out[f"dad-head{mood}"] = dad_head(mood)
        out[f"dad-head{mood}-alt"] = dad_head(mood)
        flat_cap(out[f"dad-head{mood}-alt"])
    for outfit, parts in (("", mom.pyjamas(mom.DAD)), ("-alt", dad())):
        out.update({f"dad-{name}{outfit}": part for name, part in parts.items()})
    out.update(costumes.pillows())
    for name, mesh in out.items():
        mesh.write(MODELS / f"{name}.glb", PAINT, name)
        who = name.split("-")[0]
        if who in ALT and not name.endswith("-fun"):
            alt = dict(PAINT)
            for paint, colour in ALT[who].items():
                alt[paint] = Material(colour, PAINT[paint].roughness)
            mesh.write(MODELS / f"{name}-alt.glb", alt, name)
    print(f"{len(out)} models, {sum(len(g[2]) // 3 for m in out.values() for g in m.groups.values())} triangles")


if __name__ == "__main__":
    main()
