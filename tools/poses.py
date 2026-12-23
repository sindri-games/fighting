"""The fighters' poses, by joint, in degrees; `scene.py` writes them out as
`assets/scripts/poses.decay`, and stands figures in them for pictures.

Forward is positive for anything that leans or lifts, outward for `ao`, `al..o`
and the thighs, and a knee or elbow only bends the way it can.
"""
JOINTS = ("lift", "hips", "body", "twist", "head", "turn", "ar", "aro", "are", "al", "alo", "ale",
          "tr", "tro", "kr", "tl", "tlo", "kl", "pp", "py", "roll", "spin")

STAND = dict(lift=-3, hips=4, body=8, twist=14, head=-9, turn=-6, ar=34, aro=16, are=84, al=40, alo=16, ale=78,
             tr=-20, tro=6, kr=14, tl=28, tlo=6, kl=26, pp=8, py=12)
LOW = dict(lift=-42, hips=16, body=16, twist=10, head=-22, tr=32, tro=16, kr=104, tl=92, tlo=16, kl=104, are=100, ale=100)

POSES = {
    "Stand": {},
    "Crouch": LOW,
    "Block": dict(hips=-4, body=-8, twist=6, head=10, ar=78, aro=-26, are=82, al=70, alo=-10, ale=84, pp=0, py=0, tl=34, tr=-26),
    "BlockLow": dict(LOW, body=2, head=4, ar=66, aro=-26, are=88, al=62, alo=-8, ale=88, pp=0, py=0),
    "Rise": dict(lift=12, hips=2, body=-2, head=-8, ar=96, aro=26, are=40, al=112, alo=30, ale=30, tr=36, kr=78, tl=62, kl=84),
    "Fall": dict(lift=6, body=4, head=8, ar=128, aro=40, are=20, al=128, alo=44, ale=20, tr=-6, kr=22, tl=20, kl=30),
    "Dash": dict(lift=-14, hips=22, body=20, head=-30, ar=-46, aro=20, are=40, al=-30, alo=22, ale=40, tr=-44, kr=34, tl=66, kl=44, pp=0),
    "BackDash": dict(lift=-6, hips=-16, body=-6, head=14, ar=60, are=70, al=80, alo=20, ale=30, tr=22, kr=20, tl=-22, kl=40),
    # Light: across from behind, then back across the other way.
    "JabBack": dict(hips=-4, body=-6, twist=-52, head=4, turn=36, ar=-34, aro=52, are=70, al=66, ale=40, pp=0),
    "JabHit": dict(lift=-7, hips=12, body=18, twist=46, head=-22, turn=-30, ar=92, aro=6, are=4, al=-26, alo=28, ale=50, tl=52, kl=40, tr=-34, pp=6, py=0),
    "SlapBack": dict(hips=2, body=4, twist=66, head=-6, turn=-44, ar=84, aro=-46, are=40, al=-10, alo=40, ale=40, pp=0),
    "SlapHit": dict(lift=-6, hips=14, body=14, twist=-30, head=-18, turn=22, ar=98, aro=24, are=0, al=-20, alo=60, ale=20, tl=56, kl=46, tr=-36, pp=6, py=0),
    # Heavy: right over the head and down.
    "SmashBack": dict(lift=6, hips=-12, body=-26, twist=0, head=20, turn=0, ar=196, aro=8, are=50, al=186, alo=6, ale=52, tl=54, kl=70, tr=-8, kr=4, pp=20, py=0),
    "SmashHit": dict(lift=-22, hips=26, body=46, twist=8, head=-40, turn=0, ar=72, aro=0, are=2, al=80, alo=-6, ale=8, tl=76, kl=70, tr=-46, kr=20, pp=-4, py=0),
    "PokeBack": dict(LOW, twist=-46, turn=30, ar=-20, aro=40, are=66),
    "PokeHit": dict(LOW, hips=24, body=30, twist=36, head=-36, turn=-24, ar=30, aro=8, are=0, al=-20, alo=40, ale=40, pp=0, py=0),
    "LiftBack": dict(LOW, body=30, twist=-40, turn=24, ar=-54, aro=16, are=10, pp=0),
    "LiftHit": dict(lift=16, hips=-12, body=-22, twist=24, head=8, turn=-10, ar=172, aro=8, are=2, al=-30, alo=40, ale=20, tr=-16, kr=4, tl=62, kl=84, pp=0, py=0),
    "AirBack": dict(lift=6, twist=-40, turn=28, ar=-30, aro=46, are=56, al=80, ale=20, tr=40, kr=96, tl=70, kl=96, pp=0),
    "AirHit": dict(lift=6, hips=14, body=16, twist=40, turn=-26, ar=84, aro=6, are=2, al=-20, alo=50, ale=20, tr=10, kr=80, tl=52, kl=88, pp=0, py=0),
    "DiveBack": dict(lift=8, body=-30, head=20, ar=190, aro=6, are=40, al=182, alo=6, ale=40, tr=20, kr=100, tl=36, kl=100, pp=20, py=0),
    "DiveHit": dict(lift=4, hips=40, body=36, head=-56, ar=60, aro=0, are=0, al=64, alo=-4, ale=4, tr=-30, kr=30, tl=-14, kl=40, pp=0, py=0),
    "Spin": dict(lift=-8, hips=6, body=6, twist=0, turn=0, ar=88, aro=62, are=4, al=88, alo=66, ale=4, tr=-10, tro=18, tl=16, tlo=18, pp=0, py=0),
    "Flop": dict(lift=10, hips=0, body=-14, head=-30, turn=0, twist=0, ar=150, aro=52, are=6, al=150, alo=52, ale=6, tr=-14, tro=20, kr=14, tl=-14, tlo=20, kl=14, roll=-84),
    "Arms": dict(hips=-6, body=-10, twist=0, turn=0, head=6, ar=88, aro=64, are=14, al=88, alo=64, ale=14, tl=40, kl=34, pp=60),
    "Squeeze": dict(hips=6, body=6, twist=0, turn=0, head=4, ar=84, aro=-22, are=26, al=84, alo=-22, ale=26, tl=30, kl=24, pp=90),
    "Hurt": dict(lift=-4, hips=-12, body=-26, twist=-18, head=-30, turn=22, ar=-24, aro=56, are=30, al=40, alo=62, ale=30, tl=36, kl=20, tr=-6),
    "Gut": dict(lift=-10, hips=20, body=36, twist=6, head=26, ar=40, aro=30, are=50, al=46, alo=26, ale=60, tl=10, kl=44, tr=-30, kr=30),
    "Reel": dict(hips=-6, body=-14, twist=20, head=-16, turn=-26, ar=10, aro=74, are=20, al=20, alo=78, ale=20),
    "Flung": dict(lift=0, hips=0, body=-18, twist=0, head=-20, ar=130, aro=60, are=20, al=120, alo=64, ale=24, tr=30, tro=14, kr=30, tl=60, tlo=14, kl=40, roll=72, pp=30),
    "Down": dict(lift=-100, hips=0, body=0, twist=0, head=6, turn=20, ar=96, aro=70, are=14, al=84, alo=76, ale=20, tr=8, tro=20, kr=16, tl=36, tlo=16, kl=62, roll=88, pp=40),
    "Win": dict(lift=2, hips=-4, body=-8, twist=0, head=4, turn=0, ar=168, aro=26, are=10, al=168, alo=26, ale=12, tr=-4, tro=10, kr=4, tl=6, tlo=10, kl=6, pp=0, py=40),
    "Show": dict(lift=-1, hips=0, body=-4, twist=-8, head=2, turn=8, ar=12, aro=34, are=26, al=-26, alo=40, ale=84, tr=-6, tro=9, kr=2, tl=10, tlo=9, kl=6, pp=-6, py=70),
    # Showing off a pillow: held out level, below the chin.
    "Offer": dict(lift=-1, hips=0, body=-2, twist=-4, head=0, turn=-10, ar=44, aro=8, are=40, al=-26, alo=40, ale=84, tr=-6, tro=9, kr=2, tl=10, tlo=9, kl=6, pp=22, py=0),
    # The same from the other side: across the body, clear of the face.
    "OfferAcross": dict(lift=-1, hips=0, body=2, twist=62, head=0, turn=-52, ar=74, aro=-34, are=4, al=-30, alo=44, ale=70, tr=-6, tro=9, kr=2, tl=10, tlo=9, kl=6, pp=4, py=0),
    # A cartwheel: a star, turned over by the script.
    "Wheel": dict(lift=0, hips=0, body=0, twist=0, head=0, turn=0, ar=170, aro=28, are=4, al=170, alo=28, ale=4, tr=0, tro=42, kr=4, tl=0, tlo=42, kl=4, pp=0, py=0),
    # A hand to the mouth, and everything behind it.
    "Inhale": dict(lift=4, hips=-10, body=-16, twist=10, head=8, turn=-10, ar=-20, aro=30, are=30, al=60, alo=20, ale=110, tl=24, kl=20, pp=0),
    "Shout": dict(lift=-8, hips=12, body=20, twist=-16, head=-24, turn=14, ar=-46, aro=44, are=20, al=104, alo=6, ale=96, tl=50, kl=40, tr=-34, pp=0),
    "Taunt": dict(lift=-5, hips=6, body=14, twist=-14, head=-6, turn=10, ar=-20, aro=26, are=20, al=88, alo=8, ale=18, pp=0),
}


def pose(name):
    return {joint: 0 for joint in JOINTS} | STAND | POSES[name]


def decay():
    out = ["// Written by tools/scene.py from tools/poses.py; change them there.",
           "", "enum Pose { " + ", ".join(POSES) + " }", "",
           "// Joint by joint: " + ", ".join(JOINTS) + ".",
           "shared fn pose_of(pose: Pose) -> List<number> {", "    return match pose {"]
    for name in POSES:
        values = pose(name)
        out.append(f"        Pose.{name} => [" + ", ".join(f"{float(values[j])}" for j in JOINTS) + "],")
    return "\n".join(out + ["    };", "}"]) + "\n"
