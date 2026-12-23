"""Synthesises every sound and the three songs.

    python3 tools/audio.py

Needs numpy, and ffmpeg for the songs. All of it is oscillators and noise from
a fixed seed.
"""
import pathlib
import subprocess
import tempfile
import wave

import numpy as np

OUT = pathlib.Path(__file__).resolve().parents[1] / "assets" / "audio"
RATE = 44100
rng = np.random.default_rng(42)


def secs(n):
    return np.arange(int(n * RATE)) / RATE


def hz(note):
    return 440.0 * 2 ** ((note - 69) / 12)


def fall(t, rate):
    return np.exp(-t * rate)


def rise(t, over=0.004):
    return np.minimum(1, t / over)


def glide(t, start, end, rate):
    pitch = end + (start - end) * np.exp(-t * rate)
    return np.sin(2 * np.pi * np.cumsum(pitch) / RATE)


def low(x, cutoff):
    f = np.fft.rfftfreq(len(x), 1 / RATE)
    return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (f / cutoff) ** 4), len(x))


def high(x, cutoff):
    return x - low(x, cutoff)


def hiss(t):
    return rng.uniform(-1, 1, len(t))


def bell(t, f, ring=5.0):
    return (np.sin(2 * np.pi * f * t) * fall(t, ring) + 0.4 * np.sin(4 * np.pi * f * t) * fall(t, ring * 1.7)
            + 0.2 * np.sin(2 * np.pi * f * 3.01 * t) * fall(t, ring * 2.7))


def voice(t, pitch, bright=1200, vowel=(700, 1150)):
    """A toy's idea of a voice: a buzz through two resonances."""
    phase = np.cumsum(pitch) / RATE
    buzz = sum(np.sin(2 * np.pi * phase * k) / k for k in range(1, 16))
    f = np.fft.rfftfreq(len(t), 1 / RATE)
    shape = sum(1 / (1 + ((f - v) / 160) ** 2) for v in vowel) + 0.12 / (1 + (f / bright) ** 2)
    return np.fft.irfft(np.fft.rfft(buzz) * shape, len(t))


def save(name, x, peak=0.85):
    x = x / max(1e-9, np.abs(x).max()) * peak
    tail = min(len(x), int(0.008 * RATE))
    x[-tail:] *= np.linspace(1, 0, tail)
    with wave.open(str(OUT / f"{name}.wav"), "wb") as f:
        f.setnchannels(1), f.setsampwidth(2), f.setframerate(RATE)
        f.writeframes((x * 32767).astype("<i2").tobytes())


def place(total, at, x):
    i = int(at * RATE)
    n = min(len(x), len(total) - i)
    if n > 0:
        total[i:i + n] += x[:n]


def chime(notes, step, length, ring=5.0):
    out = np.zeros(int((step * len(notes) + length) * RATE))
    for i, n in enumerate(notes):
        place(out, i * step, bell(secs(length), hz(n), ring) * rise(secs(length)))
    return out


def effects():
    # A pillow: a soft body, a slap of cloth, a breath of feathers.
    for name, n, body, cloth, rate in (("hit", 0.26, 210, 2600, 26), ("hit-heavy", 0.5, 150, 1900, 13)):
        t = secs(n)
        save(name, np.tanh(2.4 * glide(t, body, 52, 30) * fall(t, rate * 0.7) + 1.8 * low(hiss(t), cloth) * fall(t, rate * 1.6))
             + 0.16 * high(hiss(t), 4000) * fall(t, 9))
    t = secs(0.17)
    save("block", low(hiss(t), 1100) * fall(t, 30) + 0.8 * glide(t, 170, 110, 20) * fall(t, 26), 0.7)
    t = secs(0.7)
    save("perfect", bell(t, hz(88), 7) + 0.8 * bell(t, hz(95), 6) + 0.25 * high(hiss(t), 5000) * fall(t, 40))
    for name, n, f in (("whoosh", 0.18, 1500), ("whoosh-heavy", 0.3, 850)):
        t = secs(n)
        save(name, (low(hiss(t), f) - low(hiss(t), f * 0.35) * 0.6) * np.sin(np.pi * t / n) ** 2, 0.55)
    t = secs(0.28)
    save("thump", glide(t, 120, 42, 22) * fall(t, 14) + 0.4 * low(hiss(t), 500) * fall(t, 22))
    t = secs(0.7)
    save("flop", np.tanh(3 * glide(t, 130, 32, 14) * fall(t, 6) + 1.4 * low(hiss(t), 900) * fall(t, 14)))
    t = secs(0.1)
    save("land", low(hiss(t), 700) * fall(t, 44) + glide(t, 130, 70, 30) * fall(t, 40), 0.6)
    t = secs(0.2)
    save("jump", glide(t, 230, 520, 9) * fall(t, 13) * rise(t), 0.45)
    t = secs(0.24)
    save("dash", high(low(hiss(t), 2600), 500) * np.sin(np.pi * t / 0.24) ** 1.5, 0.5)
    t = secs(0.3)
    save("boing", np.sin(2 * np.pi * np.cumsum(260 + 90 * np.sin(2 * np.pi * 17 * t) * fall(t, 9)) / RATE) * fall(t, 11) * rise(t), 0.6)
    t = secs(0.24)
    save("squeak", np.sin(2 * np.pi * np.cumsum(900 + 520 * np.sin(np.pi * t / 0.24)) / RATE) * np.sin(np.pi * t / 0.24) + 0.1 * hiss(t) * np.sin(np.pi * t / 0.24), 0.5)
    # What each of them says about their special.
    t = secs(0.5)
    save("agnes", voice(t, 430 + 190 * t / 0.5 + 26 * np.sin(2 * np.pi * 11 * t), 2600, (850, 2100)) * rise(t, 0.02) * np.minimum(1, (0.5 - t) * 12), 0.7)
    t = secs(0.55)
    save("amund", voice(t, 330 * np.exp(-t * 0.9) + 14 * np.sin(2 * np.pi * 7 * t), 1200, (320, 760)) * rise(t, 0.012) * np.minimum(1, (0.55 - t) * 7), 0.75)
    t = secs(0.5)
    save("alma", voice(t, 300 + 150 * np.minimum(1, t / 0.2) - 60 * np.maximum(0, t - 0.25), 1800, (700, 1700)) * rise(t, 0.015) * np.minimum(1, (0.5 - t) * 10), 0.72)
    save("dad", voice(t, 128 - 40 * t, 900, (560, 980)) * rise(t, 0.02) * np.minimum(1, (0.5 - t) * 9), 0.8)
    t = secs(0.6)
    save("teddy", voice(t, 170 + 34 * np.sin(np.pi * t / 0.6), 700, (420, 860)) * np.sin(np.pi * t / 0.6) ** 0.6, 0.75)
    t = secs(0.7)
    growl = voice(t, 150 + 80 * np.sin(np.pi * t / 0.7) + 18 * np.sin(2 * np.pi * 31 * t), 1800, (620, 1500))
    save("rex", np.tanh(1.6 * growl / np.abs(growl).max() + 0.4 * low(hiss(t), 1500)) * np.sin(np.pi * t / 0.7) ** 0.7, 0.8)
    t = secs(0.6)
    save("mom", np.tanh(1.5 * voice(t, 262 - 70 * np.maximum(0, t - 0.16) + 5 * np.sin(2 * np.pi * 6 * t), 1500, (620, 1250)) / 3) * rise(t, 0.012) * np.minimum(1, (0.6 - t) * 7), 0.8)
    # The interface.
    t = secs(0.06)
    save("move", bell(t, hz(84), 50) * rise(t, 0.001), 0.4)
    save("confirm", chime((79, 86), 0.06, 0.22, 12), 0.6)
    t = secs(0.2)
    save("no", low(np.sign(np.sin(2 * np.pi * 130 * t)), 900) * fall(t, 16), 0.4)
    t = secs(0.05)
    save("tick", bell(t, hz(96), 70), 0.5)
    t = secs(0.55)
    save("wipe", high(low(hiss(t), 3200), 300) * np.sin(np.pi * t / 0.55) ** 2, 0.4)
    t = secs(1.3)
    ding = sum(bell(t, f, 3.2) for f in (620, 933, 1480)) * rise(t, 0.001)
    out = np.zeros(int(1.6 * RATE))
    place(out, 0, ding), place(out, 0.2, ding)
    save("bell", out)

    def brass(notes, n, cut=2200):
        t = secs(n)
        x = sum(2 * ((t * hz(k) * d) % 1) - 1 for k in notes for d in (0.997, 1.003))
        return low(x, cut) * rise(t, 0.012) * fall(t, 2.2)

    out = np.zeros(int(1.2 * RATE))
    place(out, 0, brass((62, 69), 0.16)), place(out, 0.16, brass((66, 74), 0.9))
    save("round", out, 0.65)
    out = np.zeros(int(1.7 * RATE))
    for i, k in enumerate((50, 57, 62)):
        place(out, i * 0.11, brass((k, k + 7), 0.14))
    place(out, 0.36, brass((50, 57, 62, 65, 69), 1.3)), place(out, 0.36, glide(secs(0.8), 160, 38, 9) * fall(secs(0.8), 5) * 5)
    save("versus", out, 0.8)
    t = secs(1.0)
    save("super", low(sum(2 * ((np.cumsum(hz(k) * (1 + 1.0 * t)) / RATE) % 1) - 1 for k in (50, 57, 62)), 3000) * rise(t, 0.3) * np.minimum(1, (1 - t) * 14)
         + 0.7 * high(hiss(t), 3500) * t ** 2, 0.7)
    t = secs(1.9)
    save("ko", np.tanh(3 * glide(t, 190, 30, 5) * fall(t, 2.3) + 1.6 * low(hiss(t), 1500) * fall(t, 6)) + 0.35 * brass((50, 53, 57), 1.9), 0.95)
    save("win", chime((74, 78, 81, 86, 81, 86, 90), 0.1, 0.9, 4), 0.7)
    # A small crowd of soft toys.
    out = np.zeros(int(1.5 * RATE))
    for i in range(16):
        n = rng.uniform(0.5, 1.0)
        t = secs(n)
        base = rng.uniform(260, 620)
        place(out, rng.uniform(0, 0.4), voice(t, base * (1 + 0.35 * np.sin(np.pi * t / n)), 1800, (800, 1300)) * np.sin(np.pi * t / n) * 0.01)
    save("cheer", out + 0.0, 0.6)


# --- Songs -------------------------------------------------------------------------

class Song:
    """A few bars that loop. Notes ring over the end into the start."""

    def __init__(self, tempo, bars):
        self.beat = 60 / tempo
        self.n = int(round(bars * 4 * self.beat * RATE))
        self.sides = np.zeros((2, self.n))

    def put(self, beat, x, gain, pan=0.0):
        i = np.arange(len(x)) + int(beat * self.beat * RATE)
        for side, g in ((0, 1 - max(0, pan)), (1, 1 + min(0, pan))):
            np.add.at(self.sides[side], i % self.n, x * gain * g)

    def save(self, name):
        x = np.tanh(self.sides / np.abs(self.sides).max() * 1.5)
        x = x / np.abs(x).max() * 0.8
        with tempfile.NamedTemporaryFile(suffix=".wav") as f:
            with wave.open(f.name, "wb") as w:
                w.setnchannels(2), w.setsampwidth(2), w.setframerate(RATE)
                w.writeframes((x.T * 32767).astype("<i2").tobytes())
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f.name, "-map_metadata", "-1", "-fflags", "+bitexact",
                            "-flags:a", "+bitexact", "-c:a", "libvorbis", "-q:a", "4", str(OUT / f"{name}.ogg")], check=True)


def kick():
    t = secs(0.3)
    return glide(t, 150, 45, 34) * fall(t, 11)


def snare():
    t = secs(0.22)
    return 0.7 * high(low(hiss(t), 7000), 900) * fall(t, 20) + 0.6 * glide(t, 240, 170, 30) * fall(t, 24)


def hat(open_=False):
    t = secs(0.2 if open_ else 0.05)
    return high(hiss(t), 7000) * fall(t, 16 if open_ else 70)


def bass(note, n):
    t = secs(n)
    f = hz(note)
    return np.tanh(1.6 * (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t))) * rise(t, 0.006) * np.minimum(1, (n - t) * 40) * fall(t, 1.5)


def stab(notes, n):
    t = secs(n)
    x = sum(2 * ((t * hz(k) * d) % 1) - 1 for k in notes for d in (0.996, 1.004))
    return low(x, 2400) * rise(t, 0.004) * fall(t, 9)


def lead(note, n, vib=0.006):
    t = secs(n + 0.05)
    f = hz(note) * (1 + vib * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t * 4))
    phase = np.cumsum(f) / RATE
    x = np.where(phase % 1 < 0.32, 1.0, -1.0)
    return low(x, 3800) * rise(t, 0.008) * np.minimum(1, np.maximum(0, (n + 0.05 - t) * 22)) * (0.55 + 0.45 * fall(t, 5))


def pluck(note, n=0.5):
    return bell(secs(n), hz(note), 9)


def triad(root, minor):
    return (root, root + (3 if minor else 4), root + 7)


def tune(song, line, start, sound, gain, pan=0.0, legato=0.92):
    at = start
    for note, length in line:
        if note:
            song.put(at, sound(note, length * song.beat * legato), gain, pan)
        at += length


def fight():
    """Fast and cheeky: ska off-beats, a running bass and a bragging tune."""
    s = Song(168, 16)
    chords = [(50, 1), (50, 1), (46, 0), (48, 0), (50, 1), (50, 1), (43, 1), (45, 0)] * 2
    k, sn, h, o = kick(), snare(), hat(), hat(True)
    for bar, (root, minor) in enumerate(chords):
        b = bar * 4
        for q in range(4):
            s.put(b + q, k if q % 2 == 0 else sn, 1.0 if q % 2 == 0 else 0.62)
            s.put(b + q, h, 0.16, 0.3)
            s.put(b + q + 0.5, o if q == 3 else h, 0.22, 0.3)
            s.put(b + q + 0.5, stab(triad(root + 12, minor), 0.16), 0.085, -0.3)
        s.put(b + 2.5, k, 0.7)
        if bar % 8 == 7:
            for i in range(4):
                s.put(b + 3 + i / 4, sn, 0.4 + i * 0.1)
        for i, step in enumerate((0, 0, 7, 0, 12, 7, 10 if minor else 9, 7)):
            s.put(b + i * 0.5, bass(root - 12 + step, 0.46 * s.beat), 0.5)
    a = [(74, 1), (74, .5), (77, .5), (76, .5), (74, .5), (72, 1), (74, 1.5), (69, .5), (69, 1), (0, 1),
         (70, 1), (70, .5), (74, .5), (77, 1), (74, 1), (76, 1.5), (72, .5), (79, 1), (76, 1)]
    b1 = [(74, 1), (74, .5), (77, .5), (76, .5), (74, .5), (72, 1), (74, .5), (76, .5), (77, .5), (79, .5), (81, 2),
          (82, 1), (79, 1), (74, 1), (79, 1), (81, .5), (79, .5), (77, .5), (76, .5), (73, 1), (76, 1)]
    c = [(81, 1.5), (77, .5), (74, 1), (77, 1), (81, .5), (82, .5), (81, .5), (79, .5), (77, 2),
         (77, 1.5), (74, .5), (70, 1), (74, 1), (76, .5), (77, .5), (79, .5), (76, .5), (72, 2)]
    tune(s, a, 0, lead, 0.15, 0.12), tune(s, b1, 16, lead, 0.15, 0.12)
    tune(s, c, 32, lead, 0.15, 0.12), tune(s, b1, 48, lead, 0.15, 0.12)
    tune(s, [(n - 12 if n else 0, l) for n, l in c], 32, lead, 0.07, -0.4)
    s.save("fight")


def select():
    """A strut: half the hurry, claps and a bell line that asks who's next."""
    s = Song(118, 8)
    chords = [(45, 1), (41, 0), (48, 0), (43, 0)] * 2
    k, sn, h = kick(), snare(), hat()
    for bar, (root, minor) in enumerate(chords):
        b = bar * 4
        for at in (0, 1.5, 2.5):
            s.put(b + at, k, 0.95)
        for at in (1, 3):
            s.put(b + at, sn, 0.6)
        for i in range(8):
            s.put(b + i * 0.5 + (0.08 if i % 2 else 0), h, 0.2 if i % 2 else 0.12, 0.3)
        for at, step, n in ((0, 0, .7), (0.75, 0, .4), (1.5, 7, .5), (2.5, 12, .5), (3, 10 if minor else 9, .4), (3.5, 7, .4)):
            s.put(b + at, bass(root - 12 + step + (12 if root < 43 else 0), n * s.beat), 0.55)
        for at in (0.5, 2, 3.5):
            s.put(b + at, stab(triad(root + 12, minor), 0.3), 0.07, -0.25)
        notes = triad(root + 24, minor)
        for i, x in enumerate((0, 1, 2, 1, 2, 0, 1, 2)):
            s.put(b + i * 0.5, pluck(notes[x] + (12 if i in (2, 6) else 0)), 0.13, 0.4 if i % 2 else -0.1)
    tune(s, [(76, 1.5), (72, .5), (69, 2), (77, 1.5), (76, .5), (72, 2), (79, 1.5), (76, .5), (72, 1), (76, 1), (74, 3), (0, 1)], 16, lead, 0.09)
    s.save("select")


def menu():
    """A music box that would rather be a march."""
    s = Song(104, 16)
    chords = [(48, 0), (45, 1), (41, 0), (43, 0), (48, 0), (40, 1), (41, 0), (43, 0)] * 2
    k, sn, h = kick(), snare(), hat()
    for bar, (root, minor) in enumerate(chords):
        b = bar * 4
        full = bar >= 4
        for q in range(4):
            if full:
                s.put(b + q, k if q % 2 == 0 else sn, 0.75 if q % 2 == 0 else 0.3)
                s.put(b + q + 0.5, h, 0.12, 0.3)
            s.put(b + q, bass((root if q % 2 == 0 else root + 7) - (12 if root > 44 else 0), 0.55 * s.beat), 0.45)
            s.put(b + q + 0.5, stab(triad(root + 12, minor), 0.2), 0.045, -0.3)
        notes = triad(root + 24, minor)
        for i in range(8):
            s.put(b + i * 0.5, pluck(notes[(0, 1, 2, 1)[i % 4]] + (12 if i % 8 == 6 else 0), 0.8), 0.11, 0.35)
    a = [(76, 1), (79, 1), (84, 1.5), (83, .5), (81, 1), (76, 1), (72, 2), (77, 1), (81, 1), (84, 1), (81, 1), (79, 3), (0, 1),
         (76, 1), (79, 1), (84, 1.5), (86, .5), (88, 1), (83, 1), (79, 2), (77, 1), (81, 1), (79, 1), (74, 1), (79, 1), (77, 1), (74, 2)]
    tune(s, a, 0, lambda n, l: pluck(n, max(0.7, l)), 0.34, -0.1)
    tune(s, a, 32, lambda n, l: pluck(n, max(0.7, l)), 0.24, -0.1)
    tune(s, [(n - 12 if n else 0, l) for n, l in a], 32, lead, 0.09, 0.15)
    s.save("menu")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    effects()
    fight(), select(), menu()
