"""The entities of every screen. `assets/ui/game.weave` places and styles them;
`assets/scripts/game.decay` shows them, by these names."""

DISPLAY = "fonts/LilitaOne-Regular.ttf"
BODY = "fonts/Baloo2-Bold.ttf"
INK = [0.016, 0.006, 0.055, 1]
FIGHTERS = ("agnes", "amund", "alma", "mom", "dad", "teddy", "rex")


class Screens:
    def __init__(self):
        self.entities = []

    def add(self, id, parent=None, classes=(), off=False, **components):
        e = {"id": id, "name": id}
        if parent:
            e["parent"] = parent
        e["components"] = {"weave.style": {"classes": [id, *classes]}, **components}
        if off:
            e["disabled"] = True
        self.entities.append(e)
        return id

    def box(self, id, parent=None, classes=(), layer=100, button=None, off=False, flow=None):
        parts = {"sindri.ui.shape": {"kind": "rect", "anchor": "center", "layer": layer, "fill": [0, 0, 0, 0],
                                     "stroke": [0, 0, 0, 0], "stroke_width": 0.0, "corner_radius": 0.0}}
        if button:
            parts["sindri.ui.button"] = {"label": button}
        if flow:
            parts["sindri.ui.layout"] = {"direction": flow, "spacing": 0.0, "align": "center", "justify": "center"}
        return self.add(id, parent, classes, off, **parts)

    def image(self, id, texture, parent, classes=(), layer=101, sliced=False, fill=None, off=False, button=None):
        art = {"texture": f"textures/{texture}.png", "anchor": "center", "layer": layer}
        if sliced:
            art |= {"draw": "sliced", "border_scale": 1 / 360}
        if fill:
            art["fill"] = {"amount": 1.0, "from": fill}
        parts = {"sindri.ui.image": art}
        if button:
            parts["sindri.ui.button"] = {"label": button}
        return self.add(id, parent, classes, off, **parts)

    def text(self, id, words, parent, classes=(), layer=110, font=DISPLAY, outline=0.0, off=False):
        return self.add(id, parent, ("words", *classes), off, **{"sindri.ui.text": {
            "text": words, "font": font, "font_size": 0.06, "line_height": 0.07, "anchor": "center", "layer": layer,
            "bounds": [0.0, 0.0], "wrap": "word",
            "outline": {"width": outline, "color": INK}}})

    def screen(self, name, off=True):
        # No shape: what is in it anchors to the edges of the window.
        return self.add(f"screen-{name}", classes=("screen",), off=off)

    def row(self, prefix, i, words, parent, layer=200, value=None):
        id = f"{prefix}-row-{i}"
        self.box(id, parent, ("row",), layer, button=words)
        self.image(f"{prefix}-plate-{i}", "row", id, ("row-plate",), layer + 1, sliced=True)
        self.image(f"{prefix}-lit-{i}", "row-on", id, ("row-lit",), layer + 2, sliced=True)
        self.text(f"{prefix}-label-{i}", words, id, ("row-label",) + (("row-left",) if value is not None else ()), layer + 4)
        if value is not None:
            self.text(f"{prefix}-value-{i}", value, id, ("row-value",), layer + 4)


def title(s):
    root = s.screen("title", off=False)
    s.image("title-shade", "shade-up", root, layer=90)
    s.image("title-logo", "logo", root, layer=120)
    s.box("title-line-box", root, layer=120)
    s.text("title-line", "THE BEDTIME PILLOW CHAMPIONSHIP", "title-line-box", layer=122, outline=0.006)
    s.box("title-press-box", root, layer=120)
    s.text("title-press", "PRESS ANYWHERE TO START", "title-press-box", layer=122, outline=0.006)


def menu(s):
    root = s.screen("menu")
    s.image("menu-shade", "shade-side", root, layer=90)
    s.image("menu-logo", "logo", root, layer=120)
    s.box("menu-list", root, layer=100, flow="column")
    rows = ("STORY", "VERSUS CPU", "TWO PLAYERS", "PRACTICE", "HOW TO PLAY")
    for i, words in enumerate(rows):
        s.row("menu", i, words, "menu-list")
    s.row("menu", 5, "RIVALS", "menu-list", value="AWAKE")
    s.row("menu", 6, "SOUND", "menu-list", value="ON")
    s.box("menu-hint-box", root, layer=100)
    s.text("menu-hint", "", "menu-hint-box", font=BODY, layer=122, outline=0.006)


def side_panel(s, side, root):
    base = s.box(f"side-{side}", root, ("side",), flow="column")
    s.image(f"side-panel-{side}", "panel", base, ("side-panel",), 101, sliced=True)
    s.image(f"side-tag-{side}", f"tag-{side}", base, ("side-tag",), 103, sliced=True)
    s.text(f"side-name-{side}", "AGNES", f"side-tag-{side}", ("side-name",), 106, outline=0.008)
    s.text(f"side-line-{side}", "", base, ("side-line",), 106, font=BODY)
    for stat in ("speed", "power", "reach"):
        row = s.box(f"stat-{stat}-{side}", base, ("stat",), flow="row")
        s.text(f"stat-word-{stat}-{side}", stat.upper(), row, ("stat-word",), 106)
        s.box(f"stat-well-{stat}-{side}", row, ("stat-well",), 104)
        s.image(f"{stat}-{side}", "fill-stat-1", f"stat-well-{stat}-{side}", ("stat-fill",), 105, fill="left")
    row = s.box(f"stat-move-{side}", base, ("stat",), flow="row")
    s.text(f"stat-word-move-{side}", "SPECIAL", row, ("stat-word",), 106)
    s.text(f"side-move-{side}", "", row, ("stat-move",), 106)
    # While dressing: a row to flip through each, and a button to be done.
    for i, word in enumerate(("OUTFIT", "PILLOW")):
        row = s.box(f"gear-{i}-{side}", base, ("gear",), 104, off=True, flow="row")
        s.text(f"gear-word-{i}-{side}", word, row, ("stat-word",), 106)
        for way, sign in (("prev", "<"), ("next", ">")):
            if way == "next":
                s.text(f"gear-name-{i}-{side}", "", row, ("gear-name",), 106)
            s.box(f"gear-{way}-{i}-{side}", row, ("gear-way",), 105, button=f"{word} {sign}")
            s.text(f"gear-sign-{way}-{i}-{side}", sign, f"gear-{way}-{i}-{side}", ("gear-sign",), 107)
    s.image(f"gear-go-{side}", "row-on", root, ("side-ok", f"side-ok-{side}", "gear-go"), 140, sliced=True, off=True, button="Ready")
    s.text(f"gear-go-word-{side}", "READY?", f"gear-go-{side}", ("side-ok-word",), 142)
    s.image(f"side-ok-{side}", "chip", root, ("side-ok",), 140, sliced=True, off=True)
    s.text(f"side-ok-word-{side}", "READY!", f"side-ok-{side}", ("side-ok-word",), 142)
    s.box(f"mystery-{side}", root, ("mystery",), off=True)
    s.text(f"mystery-mark-{side}", "?", f"mystery-{side}", ("mystery-mark",), 100, outline=0.02)


def select(s):
    root = s.screen("select")
    s.image("select-ribbon", "ribbon", root, layer=110, sliced=True)
    s.text("select-title", "CHOOSE YOUR FIGHTER", "select-ribbon", layer=112)
    s.image("select-shade", "shade-up", root, layer=90)
    for side in (1, 2):
        side_panel(s, side, root)
    s.box("select-secret", root, off=True)
    s.text("select-secret-mark", "?", "select-secret", ("mystery-mark",), 100, outline=0.02)
    s.text("select-secret-word", "WHO IS UP NEXT?", "select-secret", layer=106, outline=0.008)
    s.box("cards", root, flow="row")
    for i, who in enumerate((*FIGHTERS, "random")):
        card = s.image(f"card-{i}", f"card-{who}", "cards", ("card",), 120, button=who)
        s.image(f"card-cursor-1-{i}", "cursor-1", card, ("cursor", "cursor-one"), 125)
        s.image(f"card-cursor-2-{i}", "cursor-2", card, ("cursor", "cursor-two"), 124)
    s.box("select-prompt-box", root)
    s.text("select-prompt", "", "select-prompt-box", font=BODY, layer=122, outline=0.006)


def versus(s):
    root = s.screen("versus")
    s.image("versus-shade", "shade-up", root, layer=90)
    for side in (1, 2):
        s.image(f"versus-tag-{side}", f"tag-{side}", root, ("versus-tag",), 110, sliced=True)
        s.text(f"versus-name-{side}", "AGNES", f"versus-tag-{side}", ("versus-name",), 114, outline=0.014)
        s.box(f"versus-line-box-{side}", root, ("versus-line-box",))
        s.text(f"versus-line-{side}", "", f"versus-line-box-{side}", ("versus-line",), 114, font=BODY, outline=0.007)
    s.image("versus-mark", "call-versus", root, layer=130)
    s.image("versus-ribbon", "ribbon", root, layer=110, sliced=True)
    s.text("versus-where", "", "versus-ribbon", layer=112)


def hud(s):
    root = s.screen("hud")
    s.image("hud-shade", "shade-down", root, layer=80)
    for side in (1, 2):
        near = "right" if side == 1 else "left"
        s.box(f"bar-{side}", root, ("bar",))
        s.image(f"bar-back-{side}", f"bar-{side}", f"bar-{side}", ("bar-back",), 101, sliced=True)
        s.image(f"trail-{side}", f"fill-trail-{side}", f"bar-{side}", ("bar-fill",), 102, fill=near)
        s.image(f"health-{side}", f"fill-health-{side}", f"bar-{side}", ("bar-fill", "health"), 103, fill=near)
        for i, who in enumerate(FIGHTERS):
            s.image(f"face-{side}-{i}", f"card-{who}", root, ("face", f"face-{side}"), 106, off=True)
        s.box(f"hud-name-box-{side}", root, ("hud-name-box",))
        s.text(f"hud-name-{side}", "AGNES", f"hud-name-box-{side}", ("hud-name",), 108, outline=0.009)
        s.box(f"pips-{side}", root, ("pips",), flow="row")
        for i in (0, 1) if side == 2 else (1, 0):
            s.image(f"pip-{side}-{i}", "pip", f"pips-{side}", ("pip",), 104)
            s.image(f"pip-lit-{side}-{i}", "pip-won", f"pip-{side}-{i}", ("pip-lit",), 105)
        s.box(f"meter-{side}", root, ("meter",))
        s.image(f"meter-back-{side}", f"bar-{side}", f"meter-{side}", ("meter-back",), 101, sliced=True)
        s.image(f"giggle-{side}", f"fill-giggle-{side}", f"meter-{side}", ("meter-fill",), 102, fill="left" if side == 1 else "right")
        s.image(f"meter-lit-{side}", f"fill-full-{side}", f"meter-{side}", ("meter-fill", "meter-lit"), 103)
        s.text(f"meter-word-{side}", "GIGGLES", f"meter-{side}", ("meter-word",), 108, outline=0.005)
        s.text(f"meter-go-{side}", "SUPER READY!", f"meter-{side}", ("meter-word", "meter-go"), 108, outline=0.005, off=True)
        s.box(f"combo-{side}", root, ("combo",), off=True)
        s.text(f"combo-count-{side}", "2", f"combo-{side}", ("combo-count",), 112, outline=0.016)
        s.text(f"combo-hits-{side}", "HITS", f"combo-{side}", ("combo-hits",), 112, outline=0.01)
        s.text(f"combo-word-{side}", "NICE!", f"combo-{side}", ("combo-word",), 112, outline=0.01)
        s.image(f"super-{side}", f"tag-{side}", root, ("super",), 150, sliced=True, off=True)
        s.text(f"super-name-{side}", "", f"super-{side}", ("super-name",), 154, outline=0.014)
    s.image("timer", "clock", root, layer=108)
    s.text("timer-text", "60", "timer", layer=110)
    s.image("hud-pause", "chip", root, layer=130, sliced=True, button="Pause")
    s.text("hud-pause-word", "II", "hud-pause", layer=132)
    s.box("practice-tips", root, off=True, flow="column")
    s.image("practice-back", "panel", "practice-tips", layer=100, sliced=True)
    for i, line in enumerate(("J, J, J   three-swing string", "Down + K   send them up, W after it",
                              "Hold away   guard;  just in time, perfect", "Tap forward twice   dash",
                              "L   special      I   super")):
        s.text(f"practice-{i}", line, "practice-tips", ("practice-line",), 104, font=BODY)
    for name in ("round-1", "round-2", "round-3", "fight", "lights-out", "perfect", "time-up", "draw"):
        s.image(f"call-{name}", f"call-{name}", root, ("call",), 160, off=True)
    s.add("touch", root, ("screen",), off=True)
    for i, (art, words) in enumerate((("light", "HIT"), ("heavy", "WHAM"), ("special", "TRICK"), ("super", "SUPER"),
                                      ("jump", "JUMP"))):
        s.image(f"touch-{i}", f"touch-{art}", "touch", ("touch-button",), 140, button=words)
        s.text(f"touch-word-{i}", words, f"touch-{i}", ("touch-word",), 142, outline=0.006)


def result(s):
    root = s.screen("result")
    s.image("result-shade", "shade-side", root, layer=90)
    s.box("result-words", root, flow="column")
    s.text("result-name", "AGNES", "result-words", layer=122, outline=0.018)
    s.image("result-wins", "wins", "result-words", layer=122)
    s.text("result-quote", "", "result-words", font=BODY, layer=122, outline=0.007)
    s.box("result-list", root, flow="column")
    for i, words in enumerate(("REMATCH", "CHOOSE FIGHTERS", "MAIN MENU")):
        s.row("result", i, words, "result-list")


MOVES = (("Move", "A  D"), ("Jump  /  crouch", "W  /  S"), ("Dash", "A A  or  D D"), ("Guard", "Hold away"),
         ("Quick swing", "J"), ("Big swing", "K"), ("Low poke  /  launch", "S + J  /  S + K"), ("Special", "L"),
         ("Super, when full", "I"))
TIPS = ("Big swings and jump-ins beat a crouching guard.", "Low pokes beat a standing one.",
        "Guard at the last instant for a PERFECT and a free hit.", "J J J is a string. J J K ends it in the air.",
        "After a launch, jump and keep swinging.", "Bear Hug cannot be guarded. Jump!",
        "Two players: P1 has WASD and F G H T, P2 has arrows and J K L I.", "On a pad: stick, and the four face buttons.")


def guide(s):
    root = s.screen("guide")
    s.image("guide-dim", "white", root, layer=180)
    s.image("guide-ribbon", "ribbon", root, layer=210, sliced=True)
    s.text("guide-title", "HOW TO PLAY", "guide-ribbon", layer=212)
    for side in ("moves", "tips"):
        s.box(f"guide-{side}", root, ("guide-page",), 190, flow="column")
        s.image(f"guide-back-{side}", "panel", f"guide-{side}", ("guide-back-page",), 191, sliced=True)
    for i, (what, keys) in enumerate(MOVES):
        s.box(f"guide-move-{i}", "guide-moves", ("guide-move",), 192, flow="row")
        s.text(f"guide-what-{i}", what, f"guide-move-{i}", ("guide-what",), 194, font=BODY)
        s.image(f"guide-chip-{i}", "chip", f"guide-move-{i}", ("guide-chip",), 193, sliced=True)
        s.text(f"guide-key-{i}", keys, f"guide-chip-{i}", ("guide-key",), 195)
    for i, tip in enumerate(TIPS):
        s.text(f"guide-tip-{i}", tip, "guide-tips", ("guide-tip",), 194, font=BODY)
    s.box("guide-back", root, ("row", "on"), 200, button="Back")
    s.image("guide-back-lit", "row-on", "guide-back", ("row-plate",), 201, sliced=True)
    s.text("guide-back-word", "BACK", "guide-back", ("row-label",), 204)


def pause(s):
    root = s.screen("pause")
    s.image("pause-dim", "white", root, layer=300)
    s.image("pause-ribbon", "ribbon", root, layer=310, sliced=True)
    s.text("pause-title", "TIME OUT", "pause-ribbon", layer=312)
    s.box("pause-list", root, layer=300, flow="column")
    for i, words in enumerate(("KEEP FIGHTING", "START OVER", "MAIN MENU")):
        s.row("pause", i, words, "pause-list", 310)


def ending(s):
    root = s.screen("ending")
    s.image("ending-shade", "shade-up", root, layer=90)
    s.image("ending-mark", "good-night", root, layer=120)
    s.box("ending-line-box", root)
    s.text("ending-line", "", "ending-line-box", font=BODY, layer=122, outline=0.007)
    s.box("ending-go", root, ("row", "on"), 200, button="Good night")
    s.image("ending-lit", "row-on", "ending-go", ("row-plate",), 201, sliced=True)
    s.text("ending-word", "SLEEP TIGHT", "ending-go", ("row-label",), 204)


def screens():
    s = Screens()
    for make in (title, menu, select, versus, hud, result, guide, pause, ending):
        make(s)
    # Over everything, for going from one screen to the next.
    s.image("wipe", "wipe", None, layer=900)
    s.box("turn-phone", None, layer=950)
    s.text("turn-word", "Turn your phone sideways to fight!", "turn-phone", layer=952)
    return s.entities
