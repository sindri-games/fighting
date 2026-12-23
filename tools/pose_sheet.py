"""Stands one fighter in every pose, for looking at: tools/pose_sheet.py <who>[-alt|-fun][:pillow] <scene.json> [poses]"""
import json
import sys

import scene
from poses import POSES, pose

who, _, held = sys.argv[1].partition(":")
who, _, outfit = who.partition("-")
outfit, target = outfit and f"-{outfit}", sys.argv[2]
names = sys.argv[3].split(",") if len(sys.argv) > 3 else list(POSES)
e = scene.lights()
cols = 9 if len(names) > 9 else len(names)
rows = -(-len(names) // cols)
step = 3.0
mood = {"Hurt": "-hurt", "Gut": "-hurt", "Flung": "-hurt", "Reel": "-hurt", "Down": "-sleep"}
for i, name in enumerate(names):
    x, y = (i % cols - (cols - 1) / 2) * step, ((rows - 1) / 2 - i // cols) * 2.9
    e += scene.fighter(f"s{i}", who, outfit, (x, y - 1, 0), -20, pose(name), mood.get(name, ""), held=held or None)
e.append(scene.entity("world-camera", {"sindri.camera": {"projection": "orthographic", "vertical_size": max(rows * 2.9, 3.2), "near": 0.1, "far": 60}}, (0, 0, 20)))
json.dump({"format_version": 10, "metadata": {"name": "Poses"}, "entities": e}, open(target, "w"))
