"""Lays out the bedroom, the lights, every fighter for each side, and the screens.

    python3 tools/scene.py
"""
import json
import math
import pathlib
import re

import poses
from poses import pose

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
    e = {"id": id, "name": id}
    if parent:
        e["parent"] = parent
    e["transform_3d"] = {"position": [round(v, 5) for v in at], "rotation": [round(v, 6) for v in quat(turn)],
                         "scale": list(scale)}
    e["components"] = components
    return e


FIGHTERS = ("agnes", "amund", "alma", "mom", "dad", "teddy", "rex")


def script(name, source, **properties):
    payload = {"script": name, "source": f"scripts/{source}.decay"}
    if properties:
        payload["properties"] = properties
    return {"sindri.script": payload}


def model(name):
    return {"sindri.model": {"asset": f"models/{name}.glb", "layer": 0}}


OUTFITS = ("", "-alt", "-fun")
# The pillows anybody can hold, besides their own.
PILLOWS = ("bolster", "cushion", "giant", "donut", "star")

# Where each joint sits in the part above it, and how big a shared pillow looks right.
JOINTS = {
    "agnes": {"hip": 0.375, "body": 0.06, "neck": 0.37, "shoulder": (0.0, 0.32, 0.185), "elbow": -0.15,
              "leg": (0.0, -0.045, 0.1), "knee": -0.12, "grip": (0.03, -0.2, 0.0), "swell": 1.0},
    "dad": {"hip": 0.93, "body": 0.1, "neck": 0.8, "shoulder": (0.0, 0.6, 0.4), "elbow": -0.3,
            "leg": (0.0, -0.08, 0.15), "knee": -0.36, "grip": (0.05, -0.4, 0.0), "swell": 1.28},
    "amund": {"hip": 0.47, "body": 0.06, "neck": 0.435, "shoulder": (0.0, 0.375, 0.2), "elbow": -0.17,
              "leg": (0.0, -0.05, 0.105), "knee": -0.16, "grip": (0.03, -0.21, 0.0), "swell": 1.04},
    "alma": {"hip": 0.57, "body": 0.06, "neck": 0.47, "shoulder": (0.0, 0.41, 0.19), "elbow": -0.19,
             "leg": (0.0, -0.05, 0.1), "knee": -0.2, "grip": (0.03, -0.23, 0.0), "swell": 1.08},
    "mom": {"hip": 0.84, "body": 0.16, "neck": 0.76, "shoulder": (0.0, 0.53, 0.37), "elbow": -0.29,
            "leg": (0.0, -0.08, 0.17), "knee": -0.34, "grip": (0.05, -0.35, 0.0), "swell": 1.22},
    "teddy": {"hip": 0.48, "body": 0.1, "neck": 0.5, "shoulder": (0.02, 0.42, 0.32), "elbow": -0.19,
              "leg": (0.02, -0.06, 0.18), "knee": -0.16, "grip": (0.04, -0.25, 0.0), "swell": 1.12},
    "rex": {"hip": 0.62, "body": 0.12, "neck": 0.55, "shoulder": (0.08, 0.42, 0.22), "elbow": -0.16,
            "leg": (0.0, -0.09, 0.17), "knee": -0.18, "grip": (0.05, -0.2, 0.0), "swell": 1.12},
}


def fighter(id, who, alt, at, yaw, p, mood="", parent=None, held=None):
    """The parts of a fighter, hung joint from joint, standing in pose `p`."""
    j, e = JOINTS[who], []
    def part(name):
        # A costume only has models for what it changes.
        own = f"{who}-{name}{alt}"
        return model(own if (ROOT / "assets" / "models" / f"{own}.glb").exists() else f"{who}-{name}")
    add = lambda *a, **k: e.append(entity(*a, **k))
    add(id, {}, at, (0, yaw + p["spin"], 0), parent=parent)
    lift = p["lift"] / 100 * j["hip"]
    if p["lift"] <= -90:
        lift = 0.2 - j["hip"]
    add(f"{id}-hips", part("hips"), (0, j["hip"] + lift, 0), (0, 0, p["roll"] - p["hips"]), parent=id)
    add(f"{id}-body", part("body"), (0, j["body"], 0), (0, p["twist"], -p["body"]), parent=f"{id}-hips")
    for m in ("", "-hurt", "-sleep"):
        add(f"{id}-head{m}", part(f"head{m}"), (0, j["neck"], 0), (0, p["turn"], -p["head"]), parent=f"{id}-body")
        if m != mood:
            e[-1]["disabled"] = True
    for side, s in (("l", -1), ("r", 1)):
        x, y, z = j["shoulder"]
        a, t, k = f"a{side}", f"t{side}", f"k{side}"
        add(f"{id}-arm-{side}", part("arm"), (x, y, z * s), (-s * p[a + "o"], 0, p[a]), parent=f"{id}-body")
        add(f"{id}-hand-{side}", part("hand"), (0, j["elbow"], 0), (0, 0, p[a + "e"]), parent=f"{id}-arm-{side}")
        x, y, z = j["leg"]
        add(f"{id}-thigh-{side}", part("thigh"), (x, y, z * s), (-s * p[t + "o"], 0, p[t]), parent=f"{id}-hips")
        add(f"{id}-foot-{side}", part("foot"), (0, j["knee"], 0), (0, 0, -p[k]), parent=f"{id}-thigh-{side}")
    add(f"{id}-pillow", part("pillow"), j["grip"], (0, p["py"], p["pp"]), parent=f"{id}-hand-r")
    for shape in PILLOWS:
        add(f"{id}-{shape}", model(f"pillow-{shape}"), j["grip"], (0, p["py"], p["pp"]), j["swell"], parent=f"{id}-hand-r")
        e[-1]["disabled"] = True
    if held:
        for i in e:
            if i["id"] in (f"{id}-pillow", f"{id}-{held}"):
                i["disabled"] = i["id"] != f"{id}-{held}"
    return e


def lights():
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
    return e


def off(entities):
    entities[0]["disabled"] = True
    return entities


def rig_field(who, alt):
    return f"{who}_{alt[1:] or 'own'}"


def prefabs():
    """Every fighter in every outfit, for each side. Only the two that are up
    exist in the world: the engine goes over everything in it every frame."""
    out = {}
    for side, yaw in ((1, -28), (2, -152)):
        for who in FIGHTERS:
            for alt in OUTFITS:
                id = f"p{side}-{who}{alt}"
                out[id] = {"format_version": 1, "metadata": {"name": id},
                           "entities": fighter(id, who, alt, (0, 0, 0), yaw, pose("Stand"))}
    return out


def scene():
    from ui import screens
    e = lights()
    e.append(entity("world-camera", {"sindri.camera": {"projection": "perspective", "vertical_fov_degrees": 27,
                                                       "near": 0.1, "far": 60},
                                     **script("CameraRig", "camera")}, (0, 1.6, 9), (-4, 0, 0)))
    e.append(entity("room", model("room")))
    e.append(entity("showcase", model("showcase"), (60, 0, 0)))
    for side, x in ((1, -1.4), (2, 1.4)):
        e.append(entity(f"p{side}", script("Fighter", "fighter", side=side, **{
            rig_field(who, alt): f"prefabs/p{side}-{who}{alt}.prefab" for who in FIGHTERS for alt in OUTFITS}), (x, 0, 0.95)))
        e += off([entity(f"p{side}-ball", model("ball"))])
        e += off([entity(f"p{side}-shout", model("shout"))])
    for name, many in (("feather", 44), ("puff", 12), ("spark", 5), ("shield", 5), ("ghost", 2)):
        for i in range(many):
            e += off([entity(f"{name}-{i}", model(name), (0, -5, 0))])
    for id, name, source in (("brain", "Brain", "brain"), ("effects", "Effects", "effects"), ("game", "Bedtime", "game")):
        e.append(entity(id, script(name, source)))
    e += screens()
    return {"format_version": 10, "metadata": {"name": "Family Fighter"}, "entities": e}


SOUNDS = ("agnes", "amund", "alma", "mom", "dad", "teddy", "rex", "bell", "block", "boing", "cheer", "confirm", "dash", "flop", "hit", "hit-heavy",
          "jump", "ko", "land", "move", "no", "perfect", "round", "squeak", "super", "thump", "tick", "versus", "whoosh",
          "whoosh-heavy", "win", "wipe")
SONGS = ("menu", "select", "fight")


def main():
    assets = ROOT / "assets"
    (assets / "fighter.scene").write_text(json.dumps(scene(), indent=1) + "\n")
    (assets / "prefabs").mkdir(exist_ok=True)
    for name, prefab in prefabs().items():
        (assets / "prefabs" / f"{name}.prefab").write_text(json.dumps(prefab, indent=1) + "\n")
    (assets / "scripts" / "poses.decay").write_text(poses.decay())
    sheet = (ROOT / "tools" / "game.weave").read_text()
    head, rules = sheet.split("*/\n", 1)
    rules = re.sub(r"(-?[\d.]+)q\b", lambda m: f"{float(m[1]) / 7.2:.5g}vh", rules)
    (assets / "ui" / "game.weave").write_text("/* Written by tools/scene.py from tools/game.weave; change it there. */\n" + rules)
    # What the scene does not name: the stylesheet, and sounds played by name.
    include = ["ui/game.weave", *(f"audio/{n}.wav" for n in SOUNDS), *(f"audio/{n}.ogg" for n in SONGS)]
    (ROOT / "sindri.toml").write_text(
        'format_version = 1\n\n[project]\nname = "Family Fighter"\nmain_scene = "assets/fighter.scene"\n\n'
        "[assets]\ninclude = [\n" + "".join(f'    "{n}",\n' for n in include) + "]\n")


if __name__ == "__main__":
    main()
