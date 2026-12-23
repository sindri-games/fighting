"""The README's pictures: tools/readme_art.py <project-capture>. Writes docs/images."""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageChops

import scene
import ui_art
from poses import pose

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images"
WHO = ("agnes", "amund", "alma", "mom", "dad", "teddy", "rex")


def shoot(capture, name, entities, size):
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        shutil.copytree(ROOT / "assets" / "models", folder / "assets" / "models")
        (folder / "sindri.toml").write_text('format_version = 1\n[project]\nname = "P"\nmain_scene = "assets/main.scene.json"\n')
        (folder / "assets" / "main.scene.json").write_text(json.dumps(
            {"format_version": 10, "metadata": {"name": "P"}, "entities": entities}))
        target = folder / f"{name}.png"
        subprocess.run([capture, ".", str(target), *map(str, size), "wait:0.1"], cwd=folder, check=True, capture_output=True)
        return Image.open(target).convert("RGB")


def flat(x, y, tall):
    return scene.entity("world-camera", {"sindri.camera": {"projection": "orthographic", "vertical_size": tall, "near": 0.1, "far": 60}}, (x, y, 20))


def cutout(capture, name, entities, size):
    """Drawn on black and on white: what differs can be seen through."""
    pair = []
    for ground in (0.0, 1.0):
        lights = scene.lights()[:2]
        env = lights[0]["components"]["sindri.environment"]
        env["background"] = [ground, ground, ground, 1.0]
        env["ambient_intensity"] = 0.75
        env["bloom"]["enabled"] = env["ambient_occlusion"]["enabled"] = False
        env["post_process"] = {"exposure": 0.25, "contrast": 1.05, "saturation": 1.12, "tone_mapping": "none", "vignette": 0.0}
        pair.append(shoot(capture, name, lights + entities, [v * 2 for v in size]))
    black, white = pair
    seen = ImageChops.invert(ImageChops.subtract(white, black).convert("L")).point(lambda v: 0 if v < 10 else v)
    cut = black.convert("RGBA")
    cut.putalpha(seen)
    cut = cut.crop(seen.getbbox())
    cut.thumbnail(size, Image.LANCZOS)
    cut.save(OUT / f"{name}.png", optimize=True)


def outfits(capture, who):
    tall = {"agnes": 1.6, "amund": 1.66, "alma": 1.85, "mom": 2.45, "dad": 2.4, "teddy": 1.8, "rex": 2.1}[who]
    step = tall * 0.62
    e = []
    for i, outfit in enumerate(scene.OUTFITS):
        e += [part for part in scene.fighter(f"f{i}", who, outfit, ((i - 1) * step, 0, 0), -72, pose("Show"))
              if not part["id"].endswith(("-pillow", *scene.PILLOWS))]
    cutout(capture, f"outfits-{who}", [*e, flat(0, tall * 0.56, tall * 1.25)], (600, 300))


def pillow(capture, name):
    part = "agnes-pillow" if name == "classic" else f"pillow-{name}"
    middle = {"classic": 0.38, "bolster": 0.55, "giant": 0.52}.get(name, 0.33)
    e = [scene.entity("hang", {}, (0, 0, 0), (0, 24, 14)),
         scene.entity("it", scene.model(part), (0, middle, 0), parent="hang"), flat(0, 0, 1.4)]
    cutout(capture, f"pillow-{name}", e, (220, 220))


def banner(capture):
    e = [*scene.lights(), scene.entity("room", scene.model("room"))]
    for i, (who, outfit, held, x, yaw, stand, mood) in enumerate((
            ("agnes", "-fun", "star", -3.5, -40, "Show", ""), ("teddy", "-fun", "donut", -2.2, -55, "Show", ""),
            ("alma", "-fun", "pillow", 1.6, -112, "Show", ""), ("mom", "-fun", "pillow", 2.6, -108, "Win", ""), ("dad", "-fun", "giant", 3.75, -125, "Show", ""), ("amund", "-fun", "cushion", 0.55, -105, "Win", ""),
            ("rex", "-fun", "bolster", -0.7, -70, "Win", ""))):
        e += scene.fighter(f"f{i}", who, outfit, (x, 0, 0.95), yaw, pose(stand), mood, held=held)
    e.append(scene.entity("world-camera", {"sindri.camera": {"projection": "perspective", "vertical_fov_degrees": 27, "near": 0.1, "far": 60}},
                          (0, 2.0, 9.4), (-2, 0, 0)))
    picture = shoot(capture, "banner", e, (2560, 1200)).convert("RGBA")
    logo = Image.open(ROOT / "assets" / "textures" / "logo.png").convert("RGBA")
    picture.alpha_composite(logo.resize((900, 900 * logo.height // logo.width), Image.LANCZOS), (830, 24))
    picture.convert("RGB").resize((1600, 750), Image.LANCZOS).save(OUT / "banner.jpg", quality=88)


def button():
    ui_art.OUT = OUT
    ui_art.plate("play", (340, 88), ui_art.SUN, ui_art.SUN_D)
    face = Image.open(OUT / "play.png").convert("RGBA")
    words = ui_art.lettering("PLAY NOW", 96, (255, 255, 255), (255, 240, 214))
    words.thumbnail((290, 72), Image.LANCZOS)
    face.alpha_composite(words, ((340 - words.width) // 2 - 3, (88 - words.height) // 2 - 3))
    face.save(OUT / "play.png", optimize=True)


def main():
    capture = sys.argv[1]
    OUT.mkdir(parents=True, exist_ok=True)
    button()
    with ThreadPoolExecutor(4) as crew:
        jobs = [crew.submit(banner, capture), *(crew.submit(outfits, capture, who) for who in WHO),
                *(crew.submit(pillow, capture, name) for name in ("classic", *scene.PILLOWS))]
        for job in jobs:
            job.result()


if __name__ == "__main__":
    main()
