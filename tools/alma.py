"""Alma: the head, three outfits and a pillow of their own."""
import math

from glb import Material
from toy import Toy


def mat(color, rough=0.85):
    return Material(color, rough, 0.0, None, 1.0)


PAINT = {
    "chest": mat("#b98a58", 0.65), "chest-l": mat("#d3a873", 0.6), "freckle": mat("#d98f62", 0.7),
    "navy": mat("#26304f", 0.9), "navy-d": mat("#1a2138", 0.9), "bear": mat("#c08a55", 0.95), "bear-l": mat("#ecca9c", 0.95),
    "marl": mat("#8b8792", 0.95), "marl-d": mat("#6b6773", 0.95), "sock": mat("#fff6ea", 0.95),
    "leo": mat("#b5624a", 0.9), "leo-d": mat("#94492f", 0.9), "spot": mat("#2b1d22", 0.9), "denim": mat("#3d4f78", 0.85),
    "coat": mat("#8e2338", 0.8), "coat-d": mat("#641528", 0.8), "tricorn": mat("#2c2836", 0.85), "braid": mat("#ffc63d", 0.4),
    "sail": mat("#fff6ea", 0.85), "boot": mat("#4a2d20", 0.55), "case-m": mat("#cdbcf5", 0.85), "dog": mat("#fff8ee", 0.9),
    "dog-d": mat("#7a4a2e", 0.9),
}


def head(toy):
    """Hair and freckles, on a bare head: a side parting, a long sweep across
    the brow, and ends that turn out at the shoulders."""
    for s in (-1, 1):
        for x, y, z in ((0.262, 0.215, 0.105), (0.248, 0.195, 0.15), (0.24, 0.225, 0.172), (0.268, 0.19, 0.075)):
            toy.ball("freckle", (x, y, s * z), (0.016, 0.017, 0.019), n=3)
    toy.ball("chest", (-0.045, 0.325, 0), (0.6, 0.54, 0.65), n=10,
             warp=lambda p: (min(p[0], 0.09 + max(0, p[1]) * 0.6), p[1] * (1 if p[1] > 0 else 0.85), p[2]))
    # From the parting, over one eyebrow and behind the other ear: strands that
    # follow the forehead.
    def on(az, el, out):
        az, el = math.radians(az), math.radians(el)
        return (0.0 + math.cos(el) * math.cos(az) * 0.27 * out, 0.27 + math.sin(el) * 0.27 * out, math.cos(el) * math.sin(az) * 0.29 * out)

    for side, count, low in ((1, 7, -8), (-1, 6, 4)):
        for k in range(count):
            a = on(-14, 47 + k * 7, 1.05)
            b = on(side * (84 + k * 5), low + k * 10, 1.07)
            last = None
            for j in range(9):
                t = j / 8
                q = [a[i] + (b[i] - a[i]) * t - (0, 0.27, 0)[i] for i in range(3)]
                r = math.sqrt((q[0] / 0.27) ** 2 + (q[1] / 0.27) ** 2 + (q[2] / 0.29) ** 2)
                here = (q[0] / r * 1.05, q[1] / r * 1.05 + 0.27, q[2] / r * 1.05)
                if last:
                    thick = 0.026 + 0.026 * math.sin(math.pi * min(1, (t + 0.12)) * 0.8)
                    toy.limb(("chest", "chest-l")[k % 2], last, here, before, thick, n=9, caps=j in (1, 8))
                    before = thick
                else:
                    before = 0.03
                last = here
    # Down to the shoulders, lock by lock.
    for k in range(13):
        t = (k / 12 - 0.5) * 3.5
        x, z = -math.cos(t) * 0.27 - 0.015, math.sin(t) * 0.3
        flick = 1.3 if k % 2 else 1.18
        shade = ("chest", "chest-l")[k % 3 == 1]
        toy.limb(shade, (x * 0.88, 0.32, z * 0.95), (x * 1.02, 0.06, z * 1.04), 0.085, 0.07, n=12)
        toy.limb(shade, (x * 1.02, 0.06, z * 1.04), (x * flick - 0.02, -0.055 + 0.03 * (k % 2), z * flick), 0.07, 0.014, n=12)


def hat(toy):
    """A captain's: three corners, a gold edge and a skull."""
    toy.ball("tricorn", (-0.05, 0.5, 0), (0.52, 0.42, 0.56), n=9, warp=lambda p: (p[0], max(p[1], -0.02), p[2]))
    n = 48

    def brim(k, out):
        t = math.tau * (k % n) / n
        corner = 0.5 + 0.5 * math.cos(3 * t)
        r = 0.27 + out * (0.13 + 0.15 * corner)
        return (-0.05 + math.cos(t) * r, 0.475 + out * (0.2 - 0.13 * corner), math.sin(t) * r * 1.06)

    rows = [[brim(k, out) for k in range(n + 1)] for out in (0, 0.35, 0.7, 1.0)]
    toy.surface("tricorn", rows)
    toy.surface("tricorn", [[(x, y - 0.018, z) for x, y, z in reversed(row)] for row in rows])
    for k in range(n):
        toy.limb("braid", brim(k, 1.0), brim(k + 1, 1.0), 0.019, n=6, caps=False)
    toy.ball("sail", (0.225, 0.615, 0), (0.06, 0.115, 0.125))
    toy.soft("sail", (0.237, 0.558, 0), (0.045, 0.05, 0.075), 0.012)
    for s in (-1, 1):
        toy.ball("tricorn", (0.254, 0.617, s * 0.028), (0.02, 0.036, 0.034), n=4)


def limbs(sleeve, cuff, leg, leg_d):
    arm, hand, thigh, foot = Toy(), Toy(), Toy(), Toy()
    arm.limb(sleeve, (0, 0, 0), (0, -0.19, 0), 0.08, 0.068)
    hand.limb(sleeve, (0, 0, 0), (0, -0.12, 0), 0.068, 0.063)
    hand.limb(cuff, (0, -0.138, 0), (0, -0.15, 0), 0.066)
    hand.ball("skin", (0, -0.215, 0), (0.115, 0.13, 0.105))
    hand.limb("skin", (0.03, -0.2, 0), (0.073, -0.22, 0.0), 0.027, 0.021)
    thigh.limb(leg, (0, 0, 0), (0, -0.2, 0), 0.104, 0.088)
    foot.limb(leg, (0, 0, 0), (0, -0.15, 0), 0.088, 0.08)
    foot.limb(leg_d, (0, -0.178, 0), (0, -0.188, 0), 0.08)
    foot.limb("sock", (0, -0.19, 0), (0, -0.24, 0), 0.062)
    foot.ball("sock", (0.05, -0.262, 0), (0.25, 0.115, 0.14))
    return arm, hand, thigh, foot


def trunk(body, paint, edge):
    body.lathe(paint, (0, 0, 0), [(0.0, 0.5), (0.08, 0.495), (0.142, 0.45), (0.176, 0.36), (0.183, 0.22), (0.18, 0.08),
                                  (0.176, 0.0), (0.0, -0.04)], scale=(0.9, 1.05))
    body.lathe(edge, (0, 0, 0), [(0.0, 0.035), (0.176, 0.03), (0.188, 0.008), (0.178, -0.032), (0.0, -0.045)], scale=(0.9, 1.05))
    body.lathe(edge, (0.005, 0.488, 0), [(0.075, 0.025), (0.098, 0.016), (0.102, 0.0), (0.09, -0.02), (0.0, -0.03)], scale=(0.95, 1.1))


def everyday():
    hips, body = Toy(), Toy()
    hips.ball("marl", (0, 0.0, 0), (0.32, 0.29, 0.37))
    trunk(body, "navy", "navy-d")
    # The bear on the front, sitting.
    for s in (-1, 1):
        body.ball("bear", (0.155, 0.4, s * 0.043), (0.035, 0.042, 0.042), n=5)
        body.ball("bear", (0.172, 0.165, s * 0.05), (0.04, 0.075, 0.06), n=5)
    body.ball("bear", (0.16, 0.355, 0), (0.05, 0.105, 0.115))
    body.ball("sock", (0.165, 0.25, 0), (0.04, 0.12, 0.105))
    body.ball("bear-l", (0.182, 0.338, 0), (0.025, 0.045, 0.055), n=5)
    body.ball("spot", (0.196, 0.347, 0), (0.012, 0.014, 0.02), n=3)
    for s in (-1, 1):
        body.ball("spot", (0.183, 0.375, s * 0.024), 0.014, n=3)
    arm, hand, thigh, foot = limbs("navy", "navy-d", "marl", "marl-d")
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


def leopard():
    hips, body = Toy(), Toy()
    hips.ball("denim", (0, 0.0, 0), (0.32, 0.29, 0.37))
    trunk(body, "leo", "leo-d")
    arm, hand, thigh, foot = limbs("leo", "leo-d", "denim", "navy-d")

    def rosette(toy, t, y, r, size, squash=(1.0, 1.0)):
        """A broken ring with a dark middle, lying on something round."""
        for a in (0.2, 0.9, 1.6, 2.9, 3.6, 4.3):
            a += t * 5
            u, v = math.cos(a) * size, math.sin(a) * size
            q = t + u / r
            toy.ball("spot", (math.cos(q) * r * squash[0], y + v, math.sin(q) * r * squash[1]), (size * 0.72,) * 3, n=2)
        toy.ball("leo-d", (math.cos(t) * r * squash[0], y, math.sin(t) * r * squash[1]), (size * 1.1,) * 3, n=3)

    for row, (y, r) in enumerate(((0.075, 0.177), (0.155, 0.18), (0.235, 0.18), (0.315, 0.177), (0.39, 0.163))):
        for k in range(10):
            rosette(body, math.tau * (k + 0.5 * (row % 2)) / 10 + 0.12 * math.sin(row * 5 + k), y + 0.01 * math.sin(k * 2.3), r, 0.023, (0.9, 1.05))
    for row, y in enumerate((-0.03, -0.095, -0.16)):
        for k in range(5):
            rosette(arm, math.tau * (k + 0.5 * (row % 2)) / 5, y, 0.079 - row * 0.004, 0.017)
    for row, y in enumerate((-0.03, -0.09)):
        for k in range(5):
            rosette(hand, math.tau * (k + 0.5 * (row % 2)) / 5, y, 0.066, 0.016)
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


def pirate():
    hips, body = Toy(), Toy()
    hips.ball("navy", (0, 0.0, 0), (0.32, 0.29, 0.37))
    # A striped shirt, a sash, and a long coat left open at the front.
    trunk(body, "sail", "sail")
    for y, r in ((0.12, 0.183), (0.2, 0.185), (0.28, 0.184), (0.36, 0.178)):
        body.lathe("coat", (0, y, 0), [(r - 0.03, 0.018), (r, 0.014), (r, -0.014), (r - 0.03, -0.018)], scale=(0.9, 1.05))
    body.lathe("braid", (0, 0.045, 0), [(0.15, 0.04), (0.192, 0.026), (0.192, -0.026), (0.15, -0.04)], scale=(0.92, 1.05))
    body.ball("braid", (0.16, 0.03, 0.12), (0.06, 0.07, 0.07))
    body.limb("braid", (0.165, 0.02, 0.125), (0.175, -0.11, 0.14), 0.02, 0.028, n=8)
    rows = []
    for y, r in ((0.47, 0.115), (0.43, 0.165), (0.34, 0.2), (0.2, 0.21), (0.05, 0.212), (-0.08, 0.245), (-0.2, 0.28)):
        rows.append([(math.cos(t) * r * 0.95, y, math.sin(t) * r * 1.08) for t in [0.62 + (math.tau - 1.24) * k / 28 for k in range(29)]])
    body.surface("coat", rows)
    body.surface("coat-d", [[(x * 0.95, y, z * 0.95) for x, y, z in reversed(row)] for row in rows])
    for side in (0, -1):
        for a, b in zip(rows, rows[1:]):
            body.limb("braid", a[side], b[side], 0.013, n=6)
    for a, b in zip(rows[-1], rows[-1][1:]):
        body.limb("braid", a, b, 0.012, n=6)
    for s in (-1, 1):
        for y, r in ((0.14, 0.211), (0.23, 0.209), (0.32, 0.202)):
            body.ball("braid", (math.cos(0.8) * r * 0.97, y, s * math.sin(0.8) * r * 1.1), 0.028, n=4)
    arm, hand, thigh, foot = limbs("coat", "braid", "navy", "navy-d")
    hand.lathe("coat-d", (0, -0.12, 0), [(0.06, 0.05), (0.088, 0.045), (0.094, -0.02), (0.07, -0.03)], n=18)
    foot = Toy()
    foot.limb("navy", (0, 0, 0), (0, -0.04, 0), 0.088, 0.085)
    foot.lathe("boot", (0, -0.08, 0), [(0.08, 0.035), (0.112, 0.03), (0.114, -0.015), (0.09, -0.03)], n=20)
    foot.limb("boot", (0, -0.09, 0), (0, -0.22, 0), 0.085, 0.08)
    foot.ball("boot", (0.05, -0.235, 0), (0.27, 0.16, 0.16))
    foot.soft("spot", (0.05, -0.302, 0), (0.25, 0.03, 0.14), (0.07, 0.015, 0.07))
    foot.soft("braid", (0.125, -0.19, 0), (0.05, 0.05, 0.07), 0.012, turn=(0, 0, -30))
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


def pillow():
    p = Toy()
    p.pillow("case-m", (0, -0.32, 0), (0.57, 0.82, 0.29))
    # A dog, one ear up.
    for s in (1, -1):
        z = s * 0.14
        p.ball("dog", (0, -0.33, z), (0.27, 0.25, 0.05))
        p.ball("dog-d", (0.075, -0.29, z + s * 0.008), (0.12, 0.13, 0.05))
        p.ball("dog-d", (-0.13, -0.29, z), (0.08, 0.17, 0.05), turn=(0, 0, -24))
        p.ball("dog-d", (0.12, -0.21, z), (0.08, 0.15, 0.05), turn=(0, 0, -28))
        for e in (-1, 1):
            p.ball("eye", (e * 0.055, -0.3, z + s * 0.028), (0.032, 0.042, 0.02), n=4)
        p.ball("eye", (0, -0.355, z + s * 0.024), (0.055, 0.038, 0.025), n=4)
        p.ball("coral", (0.012, -0.415, z + s * 0.018), (0.04, 0.055, 0.02), n=4)
    return p
