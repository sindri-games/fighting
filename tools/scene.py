"""Lays out the bedroom, the lights and the two jointed fighters.

    python3 tools/scene.py [pose]
"""
import json
import math
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def quat(degrees):
    """X, then Y, then Z, in degrees."""
    x, y, z = (math.radians(d) / 2 for d in degrees)
    def mul(a, b):
        ax, ay, az, aw = a
        bx, by, bz, bw = b
        return (aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx,
                aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz)
    return mul((0, 0, math.sin(z), math.cos(z)),
               mul((0, math.sin(y), 0, math.cos(y)), (math.sin(x), 0, 0, math.cos(x))))


def entity(id, components, at=(0, 0, 0), turn=(0, 0, 0), scale=1.0, parent=None):
    scale = (scale,) * 3 if isinstance(scale, (int, float)) else scale
    e = {"id": id, "name": id.replace("-", " ").title()}
    if parent:
        e["parent"] = parent
    e["transform_3d"] = {"position": [round(v, 5) for v in at], "rotation": [round(v, 6) for v in quat(turn)],
                         "scale": list(scale)}
    e["components"] = components
    return e


def model(name):
    return {"sindri.model": {"asset": f"models/{name}.glb", "layer": 0}}


# Where each joint sits in the part above it.
JOINTS = {
    "agnes": {"hip": 0.375, "body": 0.06, "neck": 0.37, "shoulder": (0.0, 0.32, 0.185), "elbow": -0.15,
              "leg": (0.0, -0.045, 0.1), "knee": -0.12, "grip": (0.05, -0.2, 0.0), "hold": (0.02, -0.29, 0)},
    "dad": {"hip": 0.93, "body": 0.1, "neck": 0.8, "shoulder": (0.0, 0.6, 0.4), "elbow": -0.3,
            "leg": (0.0, -0.08, 0.15), "knee": -0.36, "grip": (0.07, -0.4, 0.0), "hold": (0.02, -0.42, 0)},
}


def fighter(who, at, yaw, pose):
    """The parts of a fighter, hung joint from joint. `pose` turns each."""
    j, e = JOINTS[who], []
    p = lambda name, default=(0, 0, 0): pose.get(name, default)
    drop = pose.get("lift", 0.0)
    e.append(entity(who, {}, at, (0, yaw, 0)))
    e.append(entity(f"{who}-hips", model(f"{who}-hips"), (0, j["hip"] + drop, 0), p("hips"), parent=who))
    e.append(entity(f"{who}-body", model(f"{who}-body"), (0, j["body"], 0), p("body"), parent=f"{who}-hips"))
    e.append(entity(f"{who}-head", model(f"{who}-head"), (0, j["neck"], 0), p("head"), parent=f"{who}-body"))
    for side, s in (("l", -1), ("r", 1)):
        x, y, z = j["shoulder"]
        e.append(entity(f"{who}-arm-{side}", model(f"{who}-arm"), (x, y, z * s), p(f"arm-{side}"), parent=f"{who}-body"))
        e.append(entity(f"{who}-hand-{side}", model(f"{who}-hand"), (0, j["elbow"], 0), p(f"hand-{side}"),
                        parent=f"{who}-arm-{side}"))
        x, y, z = j["leg"]
        e.append(entity(f"{who}-thigh-{side}", model(f"{who}-thigh"), (x, y, z * s), p(f"thigh-{side}"), parent=f"{who}-hips"))
        e.append(entity(f"{who}-foot-{side}", model(f"{who}-foot"), (0, j["knee"], 0), p(f"foot-{side}"),
                        parent=f"{who}-thigh-{side}"))
    if "pillow-at" in pose:
        e.append(entity(f"{who}-pillow", model(f"pillow-{who}"), pose["pillow-at"], p("pillow"), parent=who))
    else:
        gx, gy, gz = j["grip"]
        hx, hy, hz = j["hold"]
        e.append(entity(f"{who}-pillow", model(f"pillow-{who}"), (gx + hx, gy + hy, gz + hz), p("pillow", (0, 0, 90)),
                        parent=f"{who}-hand-r"))
    return e


AGNES_READY = {"hips": (0, 0, -4), "body": (0, 14, -6), "head": (0, -8, 12), "arm-r": (-26, 0, -150), "hand-r": (0, 0, -34), "pillow": (0, 25, 60),
               "arm-l": (-22, 0, 48), "hand-l": (0, 0, 60), "thigh-l": (-8, 0, 30), "foot-l": (0, 0, -22),
               "thigh-r": (8, 0, -20), "foot-r": (0, 0, -12)}
DAD_READY = {"lift": -0.07, "hips": (0, 0, -3), "body": (0, 12, -10), "head": (0, -6, 6), "arm-r": (-40, 0, 14), "hand-r": (0, 0, 84), "pillow": (0, 20, 30),
             "arm-l": (-20, 0, 40), "hand-l": (0, 0, 75), "thigh-l": (-9, 0, 36), "foot-l": (0, 0, -34),
             "thigh-r": (9, 0, -14), "foot-r": (0, 0, -24)}

POSES = {
    "ready": dict(agnes=((-1.25, 0.06, 0.5), -28, AGNES_READY), dad=((1.45, 0.06, 0.3), 208, DAD_READY),
                  camera=((0, 1.75, 8.6), (-4.5, 0, 0), 27), feathers=6),
    "wallop": dict(
        agnes=((0.02, 1.02, 0.55), -14, {
            "hips": (0, 0, -24), "body": (0, -30, -12), "head": (0, 22, 30), "arm-r": (6, 0, 96), "hand-r": (0, 0, 14),
            "arm-l": (-50, 0, -70), "hand-l": (0, 0, 30), "thigh-l": (-12, 0, 80), "foot-l": (0, 0, -70),
            "thigh-r": (12, 0, -44), "foot-r": (0, 0, -40), "pillow": (0, 62, 70)}),
        dad=((1.15, 0.06, 0.2), 205, {
            "lift": -0.06, "hips": (0, 0, 14), "body": (0, -22, 22), "head": (-12, -24, 26), "arm-r": (-70, 0, -40), "hand-r": (0, 0, 30),
            "arm-l": (-78, 0, 30), "hand-l": (0, 0, 40), "thigh-l": (-8, 0, 40), "foot-l": (0, 0, -30),
            "thigh-r": (12, 0, -28), "foot-r": (0, 0, -18), "pillow": (0, 30, 70)}),
        camera=((0.35, 1.75, 6.6), (-3.0, 0, 3), 27), feathers=46),
    "flop": dict(
        agnes=((0.62, 0.52, 0.3), -62, {
            "hips": (0, 0, 4), "body": (0, 0, 4), "head": (0, 0, 10), "arm-r": (-128, 0, 0), "hand-r": (-14, 0, 0),
            "arm-l": (128, 0, 0), "hand-l": (16, 0, 0), "thigh-l": (-16, 0, 4), "foot-l": (0, 0, -6),
            "thigh-r": (16, 0, -4), "foot-r": (0, 0, -6), "pillow": (0, 80, 60)}),
        dad=((0.75, -0.62, 0.3), 180, {
            "hips": (0, 0, 88), "body": (0, 0, 4), "head": (-46, 0, -8), "arm-r": (-88, 0, 10), "hand-r": (0, 0, 20),
            "arm-l": (84, 0, 0), "hand-l": (0, 0, 24), "thigh-l": (-16, 0, 10), "foot-l": (0, 0, -34),
            "thigh-r": (14, 0, 34), "foot-r": (0, 0, -62), "pillow-at": (-1.9, 0.86, -0.3), "pillow": (82, 0, 25)}),
        camera=((0.2, 1.95, 6.8), (-8.0, 0, 0), 27), feathers=30),
    "room": dict(agnes=((-1.6, 0.06, 0.5), -28, AGNES_READY), dad=((1.6, 0.06, 0.3), 208, DAD_READY),
                 camera=((0, 2.3, 12.0), (-3.8, 0, 0), 27), feathers=10),
    "faces": dict(agnes=((-0.62, 0.06, 0.6), -48, AGNES_READY), dad=((0.75, 0.06, 0.0), 228, DAD_READY),
                  camera=((0.05, 1.5, 4.9), (-2.0, 0, 0), 27), feathers=0),
}


def scene(name):
    pose = POSES[name]
    e = [entity("environment", {"sindri.environment": {
        "background": [0.12, 0.1, 0.24, 1.0], "ambient_color": [0.74, 0.62, 0.95], "ambient_intensity": 0.36,
        "ambient_occlusion": {"enabled": True, "strength": 0.6},
        "shadows": {"enabled": True, "distance": 12.0, "map_size": 2048, "bias": 0.0015},
        "post_process": {"exposure": 0.0, "contrast": 1.04, "saturation": 1.08, "tone_mapping": "aces", "vignette": 0.32},
        "bloom": {"enabled": True, "threshold": 0.9, "knee": 0.25, "intensity": 0.5, "passes": 4}}})]
    e[0].pop("transform_3d")
    e.append(entity("sun", {"sindri.light": {"kind": "directional", "color": [1.0, 0.76, 0.50], "intensity": 1.9}},
                    (0, 10, 0), (-38, 34, 0)))
    e.append(entity("lamp-light", {"sindri.light": {"kind": "point", "color": [1.0, 0.62, 0.28], "intensity": 5.0,
                                                    "range": 4.2}}, (-3.05, 1.6, -1.9)))
    e.append(entity("window-light", {"sindri.light": {"kind": "point", "color": [1.0, 0.6, 0.35], "intensity": 3.0,
                                                      "range": 5.0}}, (0, 2.4, -2.0)))
    e.append(entity("bed-light", {"sindri.light": {"kind": "point", "color": [1.0, 0.7, 0.4], "intensity": 2.4,
                                                   "range": 3.2}}, (-5.0, 2.3, -0.6)))
    at, turn, fov = pose["camera"]
    e.append(entity("world-camera", {"sindri.camera": {"projection": "perspective", "vertical_fov_degrees": fov,
                                                       "near": 0.1, "far": 60}}, at, turn))
    e.append(entity("room", model("room")))
    for who in ("agnes", "dad"):
        at, yaw, joints = pose[who]
        e += fighter(who, at, yaw, joints)
    rng = random.Random(7)
    for i in range(pose["feathers"]):
        if name == "wallop":
            t, r = rng.uniform(0, math.tau), abs(rng.gauss(0, 0.75)) + 0.25
            at = (0.6 + math.cos(t) * r, 1.95 + math.sin(t) * r * 0.75, 0.75 + rng.uniform(-0.5, 0.7))
        elif rng.random() < 0.7:
            at = (rng.uniform(-3, 3), 0.1, rng.uniform(-0.8, 1.6))
        else:
            at = (rng.uniform(-2.5, 2.5), rng.uniform(0.6, 2.6), rng.uniform(-0.8, 1.2))
        flat = at[1] < 0.2
        turn = (0, rng.uniform(0, 360), 0) if flat else tuple(rng.uniform(0, 360) for _ in range(3))
        e.append(entity(f"feather-{i}", model("feather"), at, turn, rng.uniform(0.7, 1.25)))
    return {"format_version": 10, "metadata": {"name": "Pillow Fight"}, "entities": e}


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "ready"
    target = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "assets" / "main.scene.json"
    target.write_text(json.dumps(scene(which), indent=1) + "\n")
