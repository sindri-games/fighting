"""The third outfit of every fighter, and the pillows anybody can swing.

Each costume gives the parts it changes; the rest come from the everyday
figure. Heads arrive without their hat, topknot or hair, and are finished here.
"""
import math

from glb import Material
from toy import HALF, Toy, star


def mat(color, rough=0.85):
    return Material(color, rough, 0.0, None, 1.0)


PAINT = {
    "bee": mat("#ffc933"), "bee-d": mat("#2c2430"), "wing": mat("#e6f4ff", 0.4), "wing-d": mat("#b9dcf7", 0.4),
    "puffer": mat("#dd2f45", 0.55), "puffer-d": mat("#a91f35", 0.6), "knit": mat("#33313f", 0.95), "knit-l": mat("#5fc26b", 0.95),
    "gown": mat("#2f8a8c"), "gown-d": mat("#1f6668"), "gown-l": mat("#ffd98a"), "pj": mat("#c4d9f5"), "pj-d": mat("#7fa6dc"),
    "slipper": mat("#d98a4a", 0.95), "slipper-l": mat("#fff3df", 0.95), "mask": mat("#8a5bc7"),
    "hero": mat("#e4364c", 0.6), "hero-d": mat("#b2243a", 0.7), "hero-b": mat("#2f62d6", 0.6), "hero-y": mat("#ffcf4a", 0.5),
    "night": mat("#8dbcf2"), "night-l": mat("#fff8ee"), "night-d": mat("#4b7fd0"),
    "candy": mat("#ff6f61"), "candy-l": mat("#fff4e6"), "tie": mat("#ffc63d", 0.6),
    "cushion": mat("#35b7a6"), "cushion-d": mat("#1f8f86"), "button": mat("#ffd24a", 0.5),
    "sky-p": mat("#5a78e0"), "sky-pd": mat("#4460c4"), "moon": mat("#ffe48a", 0.6), "cloud": mat("#ffffff"),
    "dough": mat("#dda15e"), "icing": mat("#ff86b8", 0.4), "star-p": mat("#ffcf3d"), "star-d": mat("#f0a92a"),
}


def banded(toy, paints, profile, count, scale=(1, 1), at=(0, 0, 0)):
    """A lathe in `count` level stripes. The profile runs from the top down."""
    top, bottom = profile[0][1], profile[-1][1]

    def radius(y):
        for (r0, y0), (r1, y1) in zip(profile, profile[1:]):
            if y0 >= y >= y1:
                return r0 + (r1 - r0) * (y0 - y) / max(1e-9, y0 - y1)
        return 0.0

    for k in range(count):
        a, b = top + (bottom - top) * k / count, top + (bottom - top) * (k + 1) / count
        ys = sorted({a, b, (a + b) / 2, *(y for _, y in profile if b < y < a)}, reverse=True)
        toy.lathe(paints[k % len(paints)], at, [(radius(y), y) for y in ys], n=24, scale=scale)


def sheet(toy, paint, lining, rows):
    """Cloth, seen from both sides."""
    toy.surface(paint, rows)
    toy.surface(lining, [[(x + 0.012, y, z) for x, y, z in reversed(row)] for row in rows])


# --- Agnes, a bee ------------------------------------------------------------------

def agnes(head):
    for s in (-1, 1):
        head.limb("bee-d", (0.02, 0.55, s * 0.09), (0.07, 0.74, s * 0.15), 0.016, 0.012, n=8)
        head.ball("bee", (0.075, 0.77, s * 0.155), 0.09)
    head.limb("bee-d", (0.0, 0.565, -0.17), (0.02, 0.6, 0.0), 0.026, n=8)
    head.limb("bee-d", (0.02, 0.6, 0.0), (0.0, 0.565, 0.17), 0.026, n=8)


def agnes_parts():
    hips, body, arm, hand, thigh, foot = (Toy() for _ in range(6))
    hips.ball("bee-d", (0, 0.0, 0), (0.36, 0.3, 0.4))
    hips.cone("bee-d", (-0.2, 0.0, 0), 0.05, 0.12, 10, (0, 0, 90))
    banded(body, ("bee", "bee-d"), [(0.0, 0.4), (0.075, 0.395), (0.14, 0.36), (0.185, 0.28), (0.21, 0.17), (0.205, 0.05),
                                    (0.18, -0.04), (0.0, -0.07)], 6, (0.95, 1.06))
    for i in range(8):
        t = math.tau * i / 8
        body.ball("wing", (math.cos(t) * 0.09, 0.385, math.sin(t) * 0.1), (0.1, 0.06, 0.1), n=4)
    for s in (-1, 1):
        body.ball("wing", (-0.21, 0.32, s * 0.17), (0.035, 0.36, 0.23), turn=(s * 42, 0, 0))
        body.ball("wing-d", (-0.2, 0.14, s * 0.14), (0.03, 0.2, 0.15), turn=(s * 110, 0, 0))
    arm.limb("bee", (0, 0, 0), (0, -0.15, 0), 0.075, 0.066)
    hand.limb("bee", (0, 0, 0), (0, -0.1, 0), 0.066, 0.06)
    hand.limb("bee-d", (0, -0.115, 0), (0, -0.125, 0), 0.066)
    hand.ball("skin", (0, -0.185, 0), (0.115, 0.125, 0.105))
    hand.limb("skin", (0.03, -0.17, 0), (0.07, -0.19, 0.0), 0.027, 0.022)
    thigh.limb("bee-d", (0, 0, 0), (0, -0.11, 0), 0.1, 0.088)
    foot.limb("bee-d", (0, 0, 0), (0, -0.09, 0), 0.088, 0.08)
    foot.soft("sole", (0.045, -0.178, 0), (0.25, 0.045, 0.155), (0.075, 0.02, 0.075))
    foot.ball("bee", (0.045, -0.135, 0), (0.24, 0.12, 0.15))
    foot.ball("bee-d", (0.16, -0.12, 0), 0.06)
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


# --- Amund, dressed for snow ---------------------------------------------------------

def amund(head):
    head.ball("knit", (-0.035, 0.345, 0), (0.59, 0.54, 0.62), n=10,
              warp=lambda p: (min(p[0], 0.13 + max(0, p[1] - 0.05) * 0.7), max(p[1], -0.13 + max(0, p[0]) * 0.9), p[2]))
    last = None
    for k in range(25):
        t = math.tau * k / 24
        here = (-0.035 + math.cos(t) * 0.283, 0.36 + math.cos(t) * 0.085, math.sin(t) * 0.292)
        if last:
            head.limb("knit", last, here, 0.043, n=8)
        last = here
    head.soft("knit-l", (0.283, 0.45, 0), (0.03, 0.075, 0.16), 0.014, turn=(0, 0, 14))
    head.ball("knit-l", (-0.05, 0.66, 0), 0.17, n=7)


def amund_parts():
    body, arm, hand = Toy(), Toy(), Toy()
    for y, r in ((0.0, 0.2), (0.1, 0.222), (0.2, 0.226), (0.3, 0.212), (0.38, 0.175)):
        body.lathe("puffer", (0, y, 0), [(r * 0.55, 0.062), (r * 0.86, 0.05), (r, 0.0), (r * 0.86, -0.05), (r * 0.55, -0.062)],
                   scale=(0.95, 1.07), n=24)
    body.lathe("puffer-d", (0, 0, 0), [(0.0, 0.42), (0.13, 0.41), (0.17, 0.36), (0.195, 0.3), (0.2, 0.05), (0.17, -0.04), (0.0, -0.06)],
               scale=(0.95, 1.07), n=24)
    body.lathe("puffer", (0.005, 0.445, 0), [(0.115, 0.055), (0.15, 0.045), (0.165, 0.0), (0.15, -0.045), (0.1, -0.05)], scale=(0.95, 1.1))
    body.limb("gold", (0.212, 0.02, 0), (0.214, 0.3, 0), 0.012, n=6)
    body.ball("gold", (0.2, 0.33, 0), 0.03, n=4)
    for s in (-1, 1):
        body.limb("puffer-d", (0.185, 0.09, s * 0.1), (0.165, 0.15, s * 0.15), 0.014, n=6)
    for y in (-0.02, -0.105, -0.185):
        arm.ball("puffer", (0, y, 0), (0.2, 0.125, 0.19))
    for y in (-0.03, -0.105):
        hand.ball("puffer", (0, y, 0), (0.18, 0.115, 0.17))
    # Mittens.
    hand.limb("knit", (0, -0.14, 0), (0, -0.15, 0), 0.062)
    hand.ball("knit-l", (0, -0.2, 0), (0.135, 0.15, 0.115))
    hand.ball("knit-l", (0.06, -0.18, 0.02), (0.07, 0.09, 0.06))
    return {"body": body, "arm": arm, "hand": hand}


# --- Dad, who was already in bed --------------------------------------------------------

def dad(head):
    head.ball("brown", (-0.05, 0.36, 0), (0.54, 0.44, 0.57), n=9,
              warp=lambda p: (min(p[0], 0.13 + max(0, p[1]) * 0.55), p[1], p[2]))
    for z, tilt in ((0.14, -20), (0.0, 0), (-0.14, 18)):
        head.ball("brown", (0.14, 0.545, z), (0.24, 0.1, 0.18), turn=(tilt, 0, -14))
    head.limb("brown", (-0.08, 0.56, 0.03), (-0.17, 0.68, 0.06), 0.035, 0.008, n=8)
    # A sleeping mask, pushed up.
    for s in (-1, 1):
        head.ball("mask", (0.29, 0.47, s * 0.082), (0.07, 0.125, 0.175), turn=(0, -s * 14, 16))
        for k in (-1, 0, 1):
            head.limb("gown-l", (0.324, 0.468, s * 0.082 + k * 0.03), (0.325, 0.446, s * 0.082 + k * 0.042), 0.007, n=6)
        head.limb("mask", (0.26, 0.475, s * 0.15), (-0.03, 0.44, s * 0.3), 0.018, n=8)


def dad_parts():
    hips, body, arm, hand, thigh, foot = (Toy() for _ in range(6))
    hips.soft("pj", (0, 0.0, 0), (0.42, 0.34, 0.54), 0.15)
    hips.lathe("gown", (0, 0, 0), [(0.0, 0.2), (0.3, 0.19), (0.335, 0.1), (0.36, -0.08), (0.385, -0.24), (0.37, -0.26), (0.3, -0.2),
                                   (0.0, -0.1)], scale=(0.86, 1.0), n=28)
    hips.lathe("gown-d", (0, -0.235, 0), [(0.372, 0.03), (0.39, 0.02), (0.396, -0.015), (0.375, -0.035)], scale=(0.86, 1.0), n=28)
    body.lathe("gown", (0, 0, 0), [(0.0, 0.76), (0.13, 0.755), (0.26, 0.7), (0.335, 0.58), (0.352, 0.4), (0.335, 0.2), (0.315, 0.08),
                                   (0.0, 0.03)], scale=(0.82, 1.08), n=28)
    body.lathe("gown-l", (0, 0.13, 0), [(0.31, 0.05), (0.345, 0.03), (0.345, -0.03), (0.31, -0.05)], scale=(0.84, 1.08), n=28)
    body.ball("gown-l", (0.292, 0.13, 0.05), (0.08, 0.09, 0.1))
    for s, y in ((-1, -0.16), (1, -0.1)):
        body.limb("gown-l", (0.3, 0.11, 0.05), (0.325, y, 0.05 + s * 0.05), 0.022, 0.028, n=8)
    body.ball("pj", (0.16, 0.62, 0), (0.25, 0.36, 0.24), turn=(0, 0, 26))
    for s in (-1, 1):
        body.limb("gown-d", (0.302, 0.34, s * 0.01), (0.262, 0.57, s * 0.1), 0.04, 0.05, n=10)
        body.limb("gown-d", (0.262, 0.57, s * 0.1), (0.06, 0.78, s * 0.15), 0.05, 0.05, n=10)
    body.limb("skin-dad", (0.0, 0.7, 0), (0.01, 0.86, 0), 0.115)
    arm.limb("gown", (0, 0, 0), (0, -0.3, 0), 0.135, 0.125)
    hand.limb("gown", (0, 0, 0), (0, -0.19, 0), 0.125, 0.135)
    hand.limb("gown-d", (0, -0.21, 0), (0, -0.235, 0), 0.142)
    hand.limb("pj", (0, -0.2, 0), (0, -0.3, 0), 0.085)
    hand.ball("skin-dad", (0, -0.4, 0), (0.18, 0.2, 0.165))
    hand.limb("skin-dad", (0.05, -0.37, 0.02), (0.105, -0.41, 0.02), 0.042, 0.034)
    thigh.limb("pj", (0, 0, 0), (0, -0.36, 0), 0.148, 0.122)
    foot.limb("pj", (0, 0, 0), (0, -0.28, 0), 0.122, 0.125)
    for s in (-1, 0, 1):
        thigh.limb("pj-d", (0.142 - abs(s) * 0.04, -0.02, s * 0.075), (0.116 - abs(s) * 0.03, -0.36, s * 0.062), 0.009, n=6)
        foot.limb("pj-d", (0.117 - abs(s) * 0.03, 0.0, s * 0.062), (0.12 - abs(s) * 0.03, -0.28, s * 0.064), 0.009, n=6)
    foot.limb("skin-dad", (0, -0.3, 0), (0, -0.38, 0), 0.08)
    foot.soft("sole", (0.075, -0.468, 0), (0.42, 0.05, 0.23), (0.11, 0.024, 0.11))
    foot.ball("slipper", (0.12, -0.405, 0), (0.33, 0.19, 0.24))
    foot.ball("slipper-l", (0.02, -0.385, 0), (0.24, 0.1, 0.24))
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


# --- Teddy, defender of the toy box -------------------------------------------------------

def teddy(head):
    last = None
    for k in range(25):
        t = math.tau * k / 24
        here = (math.cos(t) * 0.305, 0.35, math.sin(t) * 0.338)
        if last:
            head.limb("hero-b", last, here, 0.034, n=8)
        last = here
    for s in (-1, 1):
        head.ball("hero-b", (0.262, 0.345, s * 0.125), (0.075, 0.155, 0.19))
        head.limb("hero-b", (-0.3, 0.35, s * 0.02), (-0.4, 0.26 + s * 0.03, s * 0.09), 0.03, 0.014, n=8)


def teddy_parts(base):
    hips, body, arm, hand, thigh, foot = base["hips"], base["body"], base["arm"], Toy(), base["thigh"], Toy()
    hips.ball("hero", (0, 0.0, 0), (0.59, 0.42, 0.65), n=8)
    hips.lathe("hero-y", (0, 0.17, 0), [(0.25, 0.04), (0.285, 0.025), (0.285, -0.025), (0.25, -0.04)], scale=(0.98, 1.08))
    hips.ball("hero-d", (0.29, 0.17, 0), (0.06, 0.1, 0.13))
    body.cutout("hero-y", star(0.3), 0.03, (0.33, 0.26, 0), (0, 90, 0))
    rows = []
    for i in range(9):
        k = i / 8
        rows.append([(-0.22 - math.sin(min(1, k * 1.6) * HALF) * 0.15 - k * 0.14 + 0.1 * abs(u) ** 2 * (1 - k)
                      + math.cos(u * 9) * 0.03 * k, 0.55 - k * 0.92, u * (0.26 + k * 0.2)) for u in [j / 8 - 1 for j in range(17)]])
    sheet(body, "hero", "hero-d", rows)
    for s in (-1, 1):
        body.limb("hero", (0.24, 0.5, s * 0.05), (-0.14, 0.55, s * 0.27), 0.045, 0.06, n=10)
    hand.limb("teddy", (0, 0, 0), (0, -0.1, 0), 0.125, 0.13)
    hand.limb("hero", (0, -0.1, 0), (0, -0.17, 0), 0.142, 0.14)
    hand.ball("hero", (0.03, -0.22, 0), (0.24, 0.2, 0.24))
    foot.limb("teddy", (0, 0, 0), (0, -0.03, 0), 0.155, 0.155)
    foot.limb("hero", (0, -0.04, 0), (0, -0.12, 0), 0.172, 0.16)
    foot.ball("hero", (0.08, -0.16, 0), (0.43, 0.21, 0.28))
    foot.soft("hero-d", (0.08, -0.242, 0), (0.34, 0.036, 0.22), (0.12, 0.018, 0.1))
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


# --- Rex, ready for bed ----------------------------------------------------------------------

def rex(head):
    # A nightcap, tipped back over the spikes and flopping behind.
    last = None
    for k in range(21):
        t = math.tau * k / 20
        here = (-0.09 + math.cos(t) * 0.2, 0.5 + math.cos(t) * 0.09, math.sin(t) * 0.22)
        if last:
            head.limb("night-l", last, here, 0.05, n=8)
        last = here
    path = [(-0.1, 0.52, 0.0, 0.215), (-0.15, 0.68, 0.0, 0.18), (-0.24, 0.8, 0.02, 0.135), (-0.37, 0.83, 0.05, 0.095),
            (-0.48, 0.74, 0.09, 0.065), (-0.53, 0.6, 0.11, 0.045)]
    for k, (a, b) in enumerate(zip(path, path[1:])):
        head.limb("night", a[:3], b[:3], a[3], b[3], n=16)
        middle = [(u + v) / 2 for u, v in zip(a, b)]
        ahead = [u + (v - u) * 0.12 for u, v in zip(middle, b)]
        head.limb("night-l", middle[:3], ahead[:3], middle[3] * 1.035, n=16)
    head.ball("night-l", (-0.54, 0.55, 0.115), 0.13)


def rex_parts(base):
    body, arm, hand, thigh, foot = (Toy() for _ in range(5))
    profile = [(0.0, 0.62), (0.13, 0.61), (0.21, 0.52), (0.28, 0.35), (0.305, 0.15), (0.28, -0.04), (0.0, -0.12)]
    banded(body, ("night", "night-l"), profile, 9, (0.98, 1.0))
    hips = base["hips"]
    hips.ball("night", (0.0, -0.005, 0), (0.6, 0.48, 0.57), n=9)
    for k in range(3):
        body.ball("night-d", (0.306 - abs(k - 0.4) * 0.018, 0.08 + k * 0.14, 0), 0.05, n=4)
    for s in (-1, 1):
        body.limb("night-d", (0.12, 0.58, s * 0.03), (0.2, 0.5, s * 0.11), 0.035, n=8)
    banded(arm, ("night", "night-l"), [(0.0, 0.1), (0.075, 0.07), (0.108, 0.0), (0.1, -0.16), (0.0, -0.24)], 5)
    banded(hand, ("night-l", "night"), [(0.0, 0.08), (0.09, 0.02), (0.1, -0.06), (0.104, -0.12), (0.0, -0.13)], 4)
    hand.limb("rex", (0, -0.08, 0), (0, -0.15, 0), 0.078, 0.083)
    for s in (-1, 0, 1):
        hand.limb("rex-d", (0.02, -0.18, s * 0.045), (0.06, -0.245, s * 0.05), 0.026, 0.016, n=8)
    banded(thigh, ("night", "night-l"), [(0.0, 0.19), (0.13, 0.13), (0.19, 0.0), (0.155, -0.18), (0.0, -0.3)], 6)
    # Dinosaur slippers, on a dinosaur.
    banded(foot, ("night-l", "night"), [(0.0, 0.13), (0.12, 0.05), (0.142, -0.04), (0.142, -0.18), (0.0, -0.2)], 5)
    foot.ball("night-d", (0.08, -0.25, 0), (0.4, 0.19, 0.29))
    foot.soft("night-l", (0.08, -0.325, 0), (0.38, 0.035, 0.27), (0.12, 0.017, 0.12))
    for s in (-1, 1):
        foot.ball("white", (0.2, -0.185, s * 0.06), 0.06)
        foot.ball("eye", (0.225, -0.18, s * 0.062), 0.032, n=4)
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


# --- Pillows ------------------------------------------------------------------------------------

def bolster():
    p = Toy()
    r = 0.155
    profile = [(0.05, 0.0), (r * 0.75, -0.03), (r, -0.1)] + [(r, -0.1 - 0.9 * k / 6) for k in range(1, 7)] + [(r * 0.75, -1.07), (0.05, -1.1)]
    banded(p, ("candy", "candy-l"), profile, 9)
    for y, way in ((0.0, 1), (-1.1, -1)):
        p.ball("tie", (0, y, 0), (0.12, 0.07, 0.12))
        p.lathe("candy", (0, y, 0), [(0.045, 0.0), (0.1, 0.05), (0.13, 0.09), (0.0, 0.06)][::1 if way < 0 else 1], turn=(0 if way > 0 else 180, 0, 0), n=16)
    return p


def cushion():
    p = Toy()
    c = -0.31
    p.ball("cushion", (0, c, 0), (0.64, 0.64, 0.3), n=11)
    for k in range(24):
        a, b = math.tau * k / 24, math.tau * (k + 1) / 24
        p.limb("button", (math.cos(a) * 0.316, c + math.sin(a) * 0.316, 0), (math.cos(b) * 0.316, c + math.sin(b) * 0.316, 0), 0.022, n=7)
    for s in (-1, 1):
        for k in range(12):
            t = math.tau * k / 12
            last = None
            for i in range(5):
                q = 0.05 + 0.25 * i / 4
                here = (math.cos(t) * q, c + math.sin(t) * q, s * (0.15 * math.sqrt(max(0, 1 - (q / 0.32) ** 2)) - 0.001))
                if last:
                    p.limb("cushion-d", last, here, 0.009, n=5)
                last = here
        p.ball("button", (0, c, s * 0.145), (0.1, 0.1, 0.05))
    return p


def mattress():
    p = Toy()
    p.pillow("sky-p", (0, -0.52, 0), (0.78, 1.2, 0.42), n=18)
    for s in (-1, 1):
        for k in range(14):
            # A crescent, in overlapping dots.
            t = -2.0 + 4.0 * k / 13
            size = 0.05 + 0.055 * math.cos(t * 0.72)
            p.ball("moon", (-0.02 - math.cos(t) * 0.13, -0.32 + math.sin(t) * 0.14, s * 0.195), (size, size, 0.05), n=4)
        for x, y, size in ((0.17, -0.2, 0.12), (0.2, -0.5, 0.09), (-0.2, -0.6, 0.1)):
            p.cutout("moon", star(size), 0.03, (x, y, s * 0.185))
        for x, y, w in ((-0.09, -0.86, 0.17), (0.02, -0.82, 0.21), (0.12, -0.87, 0.16)):
            p.ball("cloud", (x, y, s * 0.165), (w, w * 0.68, 0.08), n=5)
    return p


def donut():
    p = Toy()
    c, big, small, n, m = -0.32, 0.215, 0.135, 28, 16

    def ring(lo, hi, fat):
        rows = []
        for i in range(m + 1):
            a = lo + (hi - lo) * i / m
            rows.append([((big + math.cos(a) * fat) * math.cos(math.tau * (k % n) / n),
                          c + (big + math.cos(a) * fat) * math.sin(math.tau * (k % n) / n), math.sin(a) * fat) for k in range(n + 1)])
        return rows

    p.surface("dough", ring(0, math.tau, small))
    for middle in (HALF, -HALF):
        p.surface("icing", ring(middle - 1.12, middle + 1.12, small + 0.012))
        for k in range(26):
            t, a = k * 2.399, middle + math.sin(k * 1.7) * 0.75
            q = big + math.cos(a) * (small + 0.014)
            at = (q * math.cos(t), c + q * math.sin(t), math.sin(a) * (small + 0.014))
            d = (math.cos(k * 2.1) * 0.024, math.sin(k * 2.1) * 0.024)
            p.limb(("button", "cushion", "cloud", "sky-p")[k % 4], (at[0] - d[0], at[1] - d[1], at[2]), (at[0] + d[0], at[1] + d[1], at[2]), 0.01, n=6)
    return p


def puffy_star():
    p = Toy()
    c, n, m = -0.36, 60, 9

    def edge(t):
        return 0.285 * (1 + 0.27 * math.cos(5 * (t - HALF)) + 0.05 * math.cos(10 * (t - HALF)))

    for s in (1, -1):
        rows = []
        for i in range(m + 1):
            q = math.sin(HALF * i / m)
            z = s * 0.165 * math.sqrt(max(0, 1 - q * q)) ** 0.9
            row = [(math.cos(math.tau * (k % n) / n) * edge(math.tau * (k % n) / n) * q,
                    c + math.sin(math.tau * (k % n) / n) * edge(math.tau * (k % n) / n) * q, z) for k in range(n + 1)]
            rows.append(row if s < 0 else list(reversed(row)))
        p.surface("star-p", rows)
        for e in (-1, 1):
            p.ball("eye", (e * 0.07, c + 0.03, s * 0.158), (0.04, 0.065, 0.03), n=5)
            p.ball("rosy", (e * 0.125, c - 0.03, s * 0.146), (0.06, 0.04, 0.03), n=5)
        last = None
        for k in range(7):
            t = math.pi + math.pi * k / 6
            here = (math.cos(t) * 0.04, c - 0.015 + math.sin(t) * 0.035, s * 0.166)
            if last:
                p.limb("eye", last, here, 0.008, n=6)
            last = here
    return p


def pillows():
    return {"pillow-bolster": bolster(), "pillow-cushion": cushion(), "pillow-giant": mattress(), "pillow-donut": donut(),
            "pillow-star": puffy_star()}
