"""Mom: the head, three outfits and a pillow."""
import math
import random

from glb import Material
from toy import Toy


def mat(c, r=0.85):
    return Material(c, r, 0.0, None, 1.0)


PAINT = {
    "skin-m": mat("#f7c3a2", 0.55), "rose": mat("#f39a90", 0.7), "umber": mat("#4a3226", 0.65), "umber-l": mat("#664636", 0.6),
    "tartan": mat("#cf2a2b", 0.9), "tartan-d": mat("#8d1a22", 0.9), "line": mat("#fff3e6", 0.9), "line-d": mat("#2a1a20", 0.9),
    "hoop": mat("#f2c14a", 0.3), "slipper-b": mat("#3b3440", 0.9), "buzz": mat("#a98468", 0.9), "whisker": mat("#8f6238", 0.85),
    "whisker-l": mat("#ab7d4c", 0.85), "steel": mat("#17151c", 0.25), "slippers": mat("#fff0e0", 0.95), "slipper-d": mat("#e8c9b0", 0.95), "floral": mat("#26406f", 0.85),
    "floral-d": mat("#1b2f55", 0.85), "bloom": mat("#7fc4f0", 0.8), "bloom-l": mat("#e9ecd2", 0.8), "flat": mat("#7a4630", 0.6),
    "case-o": mat("#c9e3d6", 0.85), "lips": mat("#c9525e", 0.6),
    "regal": mat("#6b3fb0", 0.6), "regal-d": mat("#4c2a86", 0.65), "cape": mat("#c22348", 0.75), "ermine": mat("#fff8ee", 0.95),
    "crown": mat("#ffcb3d", 0.25), "jewel": mat("#35c4d8", 0.15),
}


def ring(toy, paint, at, r, thick, axis="z", n=16, part=1.0):
    def p(k):
        t = math.tau * part * k / n - math.pi / 2 - math.pi * part + math.pi * (part < 1) * 0
        u, v = math.cos(t) * r, math.sin(t) * r
        return (at[0] + (u if axis == "z" else 0), at[1] + v, at[2] + (0 if axis == "z" else u))
    for k in range(n):
        toy.limb(paint, p(k), p(k + 1), thick, n=8, caps=False)


def head(mood, face, grin):
    h = Toy()
    h.ball("skin-m", (0.01, 0.272, 0), (0.55, 0.545, 0.56), n=10,
           warp=lambda p: (p[0] * (1 + max(0, -p[1]) * 0.25), p[1], p[2] * (1 + max(0, -p[1] + 0.03) * 0.55)))
    for s in (-1, 1):
        h.ball("skin-m", (-0.02, 0.265, s * 0.285), (0.09, 0.14, 0.07))
        h.ball("rose", (0.247, 0.175, s * 0.155), (0.05, 0.075, 0.105))
        h.limb("umber-l", (0.262, 0.398, s * 0.055), (0.254, 0.408, s * 0.1), 0.009, 0.012, n=8)
        h.limb("umber-l", (0.254, 0.408, s * 0.1), (0.234, 0.392, s * 0.15), 0.012, 0.006, n=8)
        ring(h, "hoop", (-0.015, 0.165, s * 0.315), 0.036, 0.0085)
        if not mood:
            for k in range(3):
                h.limb("eye", (0.262, 0.318 - k * 0.011, s * (0.122 + k * 0.006)), (0.266, 0.342 - k * 0.018, s * (0.145 + k * 0.008)), 0.007, 0.003, n=6)
    face(h, mood, 0.268, 0.29, 0.1, 0.083)
    h.ball("skin-m", (0.302, 0.225, 0), (0.07, 0.055, 0.075))
    ring(h, "hoop", (0.308, 0.1985, 0), 0.0145, 0.0035, axis="x", n=22)
    if mood:
        grin(h, mood, 0.268, 0.132, 0.165, 0.078)
    else:
        # A laugh: level along the top, turned up at the corners.
        up = lambda flat: lambda p: (p[0] - p[2] ** 2 * 1.6, min(p[1], flat) + p[2] ** 2 * 3.2, p[2])
        h.ball("lips", (0.262, 0.143, 0), (0.055, 0.125, 0.2), n=9, warp=up(0.006))
        h.ball("mouth", (0.268, 0.139, 0), (0.055, 0.1, 0.172), n=9, warp=up(0.004))
        h.ball("white", (0.272, 0.142, 0), (0.058, 0.05, 0.155), n=9, warp=up(0.002))
    # Swept up off the forehead, strand by strand, into the bun.
    h.ball("umber", (-0.045, 0.335, 0), (0.575, 0.55, 0.61), n=10,
           warp=lambda p: (min(p[0], -0.03 + max(0, p[1] - 0.04) * 0.8), p[1] * (1 if p[1] > 0 else 0.75), p[2]))
    for k in range(27):
        a = (k / 26 - 0.5) * 3.0
        start = (-0.03 + math.cos(a) * 0.235, 0.492 - abs(a) ** 2 * 0.075, math.sin(a) * 0.265)
        end = (-0.13 + math.cos(a) * 0.05, 0.625, math.sin(a) * 0.07)
        last, w = None, 0.007
        for j in range(0, 7):
            t = j / 6
            q = [start[i] + (end[i] - start[i]) * t for i in range(3)]
            v = (q[0] + 0.03, q[1] - 0.3, q[2])
            r = math.sqrt((v[0] / 0.285) ** 2 + (v[1] / 0.31) ** 2 + (v[2] / 0.305) ** 2)
            here = (v[0] / r - 0.03, v[1] / r + 0.3, v[2] / r)
            if last:
                h.limb(("umber", "umber-l")[k % 2], last, here, w, min(0.026, 0.012 + j * 0.006), n=7, caps=j == 1)
                w = min(0.026, 0.012 + j * 0.006)
            last = here
    c = (-0.15, 0.645, 0)
    h.ball("umber", c, (0.31, 0.24, 0.33), n=8)
    rnd = random.Random(4)
    for k in range(9):
        a = math.tau * k / 9
        last = None
        for j in range(6):
            t = j / 5
            b = a + t * 1.9
            r = 0.165 - 0.075 * t
            here = (c[0] + math.cos(b) * r, c[1] - 0.07 + t * 0.17, c[2] + math.sin(b) * r)
            if last:
                h.limb(("umber-l", "umber")[k % 2], last, here, 0.032, n=7, caps=j == 5)
            last = here
    for k in range(7):
        a = rnd.uniform(0, math.tau)
        h.limb("umber-l", (c[0] + math.cos(a) * 0.1, c[1] + 0.05, c[2] + math.sin(a) * 0.1),
               (c[0] + math.cos(a) * 0.172, c[1] + rnd.uniform(0.0, 0.1), c[2] + math.sin(a) * 0.19), 0.016, 0.004, n=7)
    # Two curls that got away,.
    for s in (-1, 1):
        last = None
        for j in range(13):
            t = j / 12
            here = (0.09 + math.sin(t * 8) * 0.03, 0.41 - t * 0.33, s * (0.262 + 0.05 * min(1, t * 3) + 0.018 * math.cos(t * 8)))
            if last:
                h.limb("umber-l", last, here, 0.02 - 0.012 * t, 0.02 - 0.012 * (t + 0.08), n=7, caps=False)
            last = here
    return h


class Figure:
    """A trunk's outline, from the hem of a top up to the neck."""

    def __init__(self, profile, deep, wide, skin):
        self.profile, self.deep, self.wide, self.skin = profile, deep, wide, skin
        self.low, self.top = profile[0][0], profile[-1][0]

    def girth(self, y):
        for (a, r), (b, q) in zip(self.profile, self.profile[1:]):
            if y <= b:
                t = (y - a) / (b - a)
                t = t * t * (3 - 2 * t) * 0.35 + t * 0.65
                return r + (q - r) * t
        return self.profile[-1][1]

    def on(self, t, y, out=0.0):
        r = self.girth(y) + out
        return (math.cos(t) * r * self.deep, y, math.sin(t) * r * self.wide)

    def trunk(self, body, paint, under, low=None):
        low = self.low if low is None else low
        rows = [[self.on(math.tau * k / 40, self.top + (low - self.top) * j / 26) for k in range(41)] for j in range(27)]
        body.surface(paint, rows)
        body.surface(under, [[(x * 0.96, y, z * 0.96) for x, y, z in reversed(row)] for row in rows])
        body.limb(self.skin, (0.0, self.top - 0.07, 0), (0.01, self.top + 0.09, 0), 0.115)

    def neckline(self, body, low, wide):
        """Skin in a V, `wide` radians either way at the top."""
        ys = [low + (self.top - low) * k / 10 for k in range(11)]
        v = lambda y: wide * (y - low) / (self.top - low)
        body.surface(self.skin, [[self.on(-v(y) + 2 * v(y) * k / 10, y, 0.008) for k in range(11)] for y in reversed(ys)])
        return ys, v


MOM = Figure(((-0.26, 0.392), (-0.1, 0.376), (0.02, 0.362), (0.14, 0.35), (0.27, 0.345), (0.4, 0.343), (0.52, 0.318), (0.61, 0.262),
              (0.68, 0.18), (0.73, 0.12)), 0.88, 1.04, "skin-m")
DAD = Figure(((-0.24, 0.352), (-0.1, 0.335), (0.1, 0.325), (0.3, 0.336), (0.45, 0.348), (0.57, 0.332), (0.67, 0.262), (0.74, 0.18),
              (0.79, 0.12)), 0.84, 1.08, "skin-dad")
on, girth = MOM.on, MOM.girth


def necklace(body):
    last = None
    for k in range(17):
        t = k / 16 * 2 - 1
        here = on(t * 0.85, 0.57 + 0.12 * t * t, 0.014)
        if last:
            body.limb("hoop", last, here, 0.0065, n=6, caps=False)
        last = here
    x, y, _ = on(0, 0.545, 0.018)
    ring(body, "hoop", (x, y, 0), 0.027, 0.007, axis="x", n=14)


def lifted(p, by):
    return (p[0] * (1 + by), p[1], p[2] * (1 + by))


def plaid(toy, point, ts, y0, y1, ys, steps=10, bare=lambda t, y: False):
    """Woven on: flat ribbons lying just over the cloth."""
    fold = lambda t: (t + math.pi) % math.tau - math.pi
    threads = ((0, "line-d", 0.011, 0.014), (1, "line", 0.0055, 0.02), (-1, "line", 0.0055, 0.02))
    for t in ts:
        for off, paint, w, up in threads:
            rows = []
            for k in range(steps + 1):
                y = max(y0, y1) - abs(y1 - y0) * k / steps
                x, _, z = point(t, y)
                r = math.hypot(x, z)
                mid = t + off * 0.02 / r
                if not bare(fold(mid), y):
                    rows.append([lifted(point(mid + e * w / r, y), up) for e in (-1, 1)])
            if len(rows) > 1:
                toy.surface(paint, rows)
    for y in ys:
        for off, paint, w, up in threads:
            h, run = y + off * 0.02, []
            for k in range(33):
                t = -math.pi + math.tau * k / 32
                if k < 32 and not (bare(t, h) or bare(t + math.tau / 32, h)) or run and k == 32:
                    run.append(t)
                    continue
                if run:
                    run.append(t)
                    toy.surface(paint, [[lifted(point(u, h + e * w), up) for u in run] for e in (1, -1)])
                    run = []
            if len(run) > 1:
                toy.surface(paint, [[lifted(point(u, h + e * w), up) for u in run] for e in (1, -1)])


def tube(r0, r1, length):
    def p(t, y):
        r = r0 + (r1 - r0) * min(1, -y / length) - 0.003
        return (math.cos(t) * r, y, math.sin(t) * r)
    return p


def pyjamas(who=MOM):
    """The family set: red tartan, edged in white. It comes in two sizes."""
    on, top, low = who.on, who.top, who.low
    deep = 0.37 * (top - low) / 0.99
    vee = top - deep
    his = who is DAD
    hips, body = Toy(), Toy()
    hips.soft("tartan", (0, -0.04, 0), (0.46, 0.3, 0.58) if his else (0.56, 0.3, 0.68), 0.14)
    who.trunk(body, "tartan", "tartan-d")
    ts = [0.45 + math.tau * k / 8 for k in range(8)]
    for k in range(40):
        body.limb("line", on(math.tau * k / 40, low + 0.005), on(math.tau * (k + 1) / 40, low + 0.005), 0.011, n=7)
    plaid(body, lambda t, y: on(t, y, -0.003), ts, low + 0.01, top - 0.13, [vee - 0.5 + 0.17 * k for k in range(5)], 14,
          lambda t, y: abs(t) < 0.75 and y > vee + 0.04)
    ys, v = who.neckline(body, vee, 0.62)
    if not his:
        necklace(body)
    # Lapels and collar, edged in white.
    for s in (-1, 1):
        def edge(y):
            u = (y - vee) / deep
            return v(y) + (0.62 * math.sin(math.pi * min(1, u * 1.15) * 0.62) if u < 0.62 else 0.66)
        rows = [[on(s * (v(y) + (edge(y) - v(y)) * k / 6), y, 0.024 if k else 0.012) for k in range(7)] for y in ys]
        body.surface("tartan-d", rows if s > 0 else [list(reversed(r)) for r in rows])
        body.surface("tartan-d", rows if s < 0 else [list(reversed(r)) for r in rows])
        for a, b in zip(rows, rows[1:]):
            body.limb("line", a[-1], b[-1], 0.0105, n=7)
        for a, b in zip(rows[0], rows[0][1:]):
            body.limb("line", a, b, 0.0105, n=7)
    for k in range(4):
        body.limb("line", on(0, low + (vee - low) * k / 4, 0.006), on(0, low + (vee - low) * (k + 1) / 4, 0.006), 0.0105, n=7)
    for k in range(3):
        body.ball("line", on(0.09, vee - 0.07 - 0.13 * k, 0.008), 0.036, n=4)

    arm, hand, thigh, foot = Toy(), Toy(), Toy(), Toy()
    ts = [k * math.tau / 4 + 0.4 for k in range(4)]
    a0, a1, a2, up, fore = (0.128, 0.11, 0.1, 0.3, 0.25) if his else (0.126, 0.109, 0.1, 0.27, 0.2)
    arm.limb("tartan", (0, 0, 0), (0, -up, 0), a0, a1)
    plaid(arm, tube(a0, a1, up), ts, -0.02, -up, (-0.07, -0.2), 3)
    hand.limb("tartan", (0, 0, 0), (0, -fore, 0), a1, a2)
    plaid(hand, tube(a1, a2, fore), ts, 0.0, -fore, (-0.06, -0.19) if his else (-0.06,), 3)
    hand.limb("tartan-d", (0, -fore, 0), (0, -fore - 0.035, 0), a2 + 0.007)
    hand.limb("line", (0, -fore + 0.005, 0), (0, -fore, 0), a2 + 0.013)
    l0, l1, l2, up, fore = (0.15, 0.13, 0.122, 0.36, 0.29) if his else (0.172, 0.14, 0.134, 0.32, 0.25)
    thigh.limb("tartan", (0, 0, 0), (0, -up, 0), l0, l1)
    plaid(thigh, tube(l0, l1, up), ts, 0.0, -up, (-0.1, -0.26), 3)
    foot.limb("tartan", (0, 0, 0), (0, -fore, 0), l1, l2)
    plaid(foot, tube(l1, l2, fore), ts, 0.0, -fore, (-0.1,), 3)
    foot.limb("line", (0, -fore - 0.015, 0), (0, -fore - 0.02, 0), l2 + 0.004)
    if his:
        hand.ball("skin-dad", (0, -0.4, 0), (0.18, 0.2, 0.165))
        hand.limb("skin-dad", (0.05, -0.37, 0.02), (0.105, -0.41, 0.02), 0.042, 0.034)
        foot.limb("skin-dad", (0, -0.3, 0), (0, -0.38, 0), 0.08)
        foot.soft("sole", (0.075, -0.468, 0), (0.42, 0.05, 0.23), (0.11, 0.024, 0.11))
        foot.ball("slipper-b", (0.075, -0.405, 0), (0.4, 0.17, 0.235))
    else:
        palm(hand)
        foot.soft("slipper-d", (0.07, -0.42, 0), (0.4, 0.06, 0.22), (0.12, 0.028, 0.11))
        foot.ball("slippers", (0.06, -0.37, 0), (0.37, 0.18, 0.215))
        foot.lathe("slipper-d", (-0.0, -0.305, 0), [(0.1, 0.03), (0.13, 0.02), (0.13, -0.02), (0.1, -0.03)])
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


def palm(hand):
    hand.ball("skin-m", (0, -0.345, 0), (0.17, 0.195, 0.155))
    hand.limb("skin-m", (0.045, -0.32, 0.02), (0.1, -0.355, 0.02), 0.039, 0.032)


def flowers(toy, point, many, y0, y1, seed, inside=lambda t, y: True):
    rnd, seen = random.Random(seed), []
    for _ in range(many * 12):
        t, y = rnd.uniform(0, math.tau), rnd.uniform(y0, y1)
        p = point(t, y)
        if len(seen) >= many or not inside(t, y) or any(math.dist(p, q) < 0.075 for q in seen):
            continue
        seen.append(p)
        big = rnd.random() < 0.6
        size, paint = (0.019, "bloom") if big else (0.012, "bloom-l")
        r, a0 = max(0.05, math.hypot(p[0], p[2])), rnd.uniform(0, 1)

        def disc(paint, size, petals, up):
            n = 20 if petals else 7
            rim = []
            for k in range(n):
                a = math.tau * k / n
                reach = size * (0.42 + 0.58 * abs(math.cos(2.5 * a)) ** 0.6 if petals else 1.0)
                rim.append(lifted(point(t + math.cos(a + a0) * reach / r, y + math.sin(a + a0) * reach), up))
            toy.skin(paint, [lifted(p, up)] + rim, [(0, 1 + (k + 1) % n, 1 + k) for k in range(n)])
        disc(paint, size * 1.75, True, 0.012)
        disc("bloom-l" if big else "hoop", size * 0.6, False, 0.018)


def dress(cloth="floral", edge="floral-d", print=True):
    hips, body = Toy(), Toy()
    MOM.trunk(body, cloth, edge, 0.0)
    if print:
        flowers(body, lambda t, y: on(t, y), 80, 0.13, 0.6, 3, lambda t, y: abs((t + math.pi) % math.tau - math.pi) > 0.5 or y < 0.33)
    MOM.neckline(body, 0.43, 0.42)
    necklace(body)
    for s in (-1, 1):
        ys = [0.43 + 0.3 * k / 8 for k in range(9)]
        for a, b in zip(ys, ys[1:]):
            body.limb(edge, on(s * 0.42 * (a - 0.43) / 0.3, a, 0.008), on(s * 0.42 * (b - 0.43) / 0.3, b, 0.008), 0.014, n=8)
    for a, b in zip(range(30), range(1, 31)):
        body.limb(edge, on(math.tau * a / 30, 0.1, 0.0), on(math.tau * b / 30, 0.1, 0.0), 0.018, n=8)

    # The skirt, gathered at the waist.
    def skirt(t, y):
        u = max(0.0, (0.27 - y) / 0.75)
        r = 0.352 + 0.115 * u ** 0.8 + 0.014 * u * math.cos(t * 14)
        return (math.cos(t) * r * 0.92, y, math.sin(t) * r * 1.03)
    rows = [[skirt(math.tau * k / 84, 0.27 - 0.75 * j / 10) for k in range(85)] for j in range(11)]
    hips.surface(cloth, rows)
    hips.surface(edge, [[(x * 0.97, y, z * 0.97) for x, y, z in reversed(row)] for row in rows])
    for a, b in zip(rows[-1], rows[-1][1:]):
        hips.limb(edge, a, b, 0.012, n=6)
    if print:
        flowers(hips, skirt, 150, -0.44, 0.2, 9)
    arm, hand, thigh, foot = Toy(), Toy(), Toy(), Toy()
    arm.limb(cloth, (0, 0, 0), (0, -0.2, 0), 0.13, 0.134)
    if print:
        flowers(arm, lambda t, y: (math.cos(t) * 0.139, y, math.sin(t) * 0.139), 18, -0.18, 0.02, 5)
    arm.limb(edge, (0, -0.21, 0), (0, -0.215, 0), 0.14)
    arm.limb("skin-m", (0, -0.2, 0), (0, -0.27, 0), 0.1, 0.104)
    hand.limb("skin-m", (0, 0, 0), (0, -0.27, 0), 0.104, 0.08)
    hand.limb("hoop", (0, -0.255, 0), (0, -0.26, 0), 0.086)
    palm(hand)
    thigh.limb("skin-m", (0, 0, 0), (0, -0.32, 0), 0.17, 0.132)
    foot.limb("skin-m", (0, 0, 0), (0, -0.3, 0), 0.132, 0.092)
    foot.soft("umber", (0.07, -0.432, 0), (0.37, 0.04, 0.2), (0.11, 0.018, 0.1))
    foot.ball("skin-m", (0.05, -0.375, 0), (0.33, 0.14, 0.18))
    foot.ball("flat", (0.06, -0.392, 0), (0.37, 0.13, 0.205), warp=lambda p: (p[0], min(p[1], 0.0 + abs(p[0]) * 0.32), p[2]))
    return {"hips": hips, "body": body, "arm": arm, "hand": hand, "thigh": thigh, "foot": foot}


def crown(h):
    """Round the bun, points up."""
    n, at = 40, (-0.1, 0.565)
    def p(k, up):
        t = math.tau * k / n
        r = 0.235 + 0.05 * up
        return (at[0] + math.cos(t) * r, at[1] + up * (0.085 + 0.1 * abs(math.cos(t * 4)) ** 3) + math.cos(t) * -0.045, math.sin(t) * r)
    rows = [[p(k, 1.0) for k in range(n + 1)], [p(k, 0.0) for k in range(n + 1)]]
    h.surface("crown", rows)
    h.surface("crown", [list(reversed(row)) for row in rows])
    for k in range(n):
        h.limb("crown", p(k, 0.0), p(k + 1, 0.0), 0.018, n=8, caps=False)
        h.limb("crown", p(k, 1.0), p(k + 1, 1.0), 0.011, n=6, caps=False)
    for k in range(8):
        h.ball("jewel" if k % 2 else "cape", p(k * 5, 0.38), 0.05, n=5)
        x, y, z = p(k * 5, 1.0)
        h.ball("crown", (x, y + 0.015, z), 0.04, n=4)


def queen():
    """A gown, a cape with a white collar, and gold wherever it fits."""
    parts = dress("regal", "crown", False)
    body, arm, hand, hips = (parts[k] for k in ("body", "arm", "hand", "hips"))
    rows = []
    for y, out in ((0.7, 0.02), (0.6, 0.03), (0.45, 0.035), (0.25, 0.04), (0.0, 0.06), (-0.3, 0.12), (-0.62, 0.2)):
        r = girth(max(-0.26, y)) + out
        rows.append([(math.cos(t) * r * 0.95, y, math.sin(t) * r * 1.02) for t in [1.75 + (math.tau - 3.5) * k / 30 for k in range(31)]])
    body.surface("cape", rows)
    body.surface("ermine", [[(x * 0.96, y, z * 0.96) for x, y, z in reversed(row)] for row in rows])
    for a, b in zip(rows[-1], rows[-1][1:]):
        body.limb("ermine", a, b, 0.035, n=8)
    rnd = random.Random(2)
    for k in range(24):
        t = 0.62 + (math.tau - 1.24) * k / 23
        x, y, z = on(t, 0.575 + 0.02 * math.cos(t), 0.035)
        body.ball("ermine", (x, y, z), (0.16, 0.15, 0.16), n=6)
        if k % 3 == 1:
            body.ball("eye", (x * 1.22, y + rnd.uniform(-0.02, 0.03), z * 1.2), (0.03, 0.045, 0.03), n=3)
    body.ball("jewel", on(0, 0.4, 0.02), 0.07, n=6)
    # A row of gold down the front of the skirt.
    for y in (0.1, -0.02, -0.14, -0.26, -0.38):
        u = (0.27 - y) / 0.75
        hips.ball("crown", ((0.352 + 0.115 * u ** 0.8 + 0.014 * u) * 0.92 + 0.004, y, 0), (0.03, 0.055, 0.055), n=5)
    hand.lathe("ermine", (0, -0.235, 0), [(0.07, 0.035), (0.11, 0.02), (0.11, -0.02), (0.07, -0.035)])
    return parts


def pillow():
    p = Toy()
    p.pillow("case-o", (0, -0.36, 0), (0.6, 0.9, 0.31))
    for s in (1, -1):
        for x, y in ((-0.13, -0.18), (0.12, -0.27), (-0.1, -0.42), (0.13, -0.52), (-0.12, -0.63)):
            for k in range(5):
                a = math.tau * k / 5
                p.ball("bloom", (x + math.cos(a) * 0.035, y + math.sin(a) * 0.035, s * 0.137), (0.05, 0.05, 0.03), n=3)
            p.ball("hoop", (x, y, s * 0.146), (0.036, 0.036, 0.03), n=3)
    return p
