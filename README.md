<div align="center">

<a href="https://sindri-games.github.io/fighting/"><img src="docs/images/banner.jpg" alt="Family Fighter: Agnes, Teddy, Rex, Amund, Alma, Mom and Dad in a bedroom, pillows raised" width="100%"></a>

### It is bedtime. Nobody is tired. Somebody has a pillow.

A proper fighting game, fought entirely with pillows.<br>
Best of three rounds. Whoever loses falls asleep.

<a href="https://sindri-games.github.io/fighting/"><img src="docs/images/play.png" alt="Play now" width="260"></a>

**[sindri-games.github.io/fighting](https://sindri-games.github.io/fighting/)**<br>
Plays in the browser: keyboard, gamepad, or a phone held sideways.

<img src="docs/images/fight.gif" alt="Agnes, dressed as a bee, takes on Dad with a donut" width="640">

</div>

## Meet the family

| | | |
| :---: | --- | --- |
| <img src="docs/images/outfits-agnes.png" alt="Agnes's three outfits" width="280"> | **Agnes**<br>*Nearly two. Not tired.*<br>Small, quick and hard to pin down. | **Zoomies**: a spinning run through people<br>**Super:** No Bedtime! |
| <img src="docs/images/outfits-amund.png" alt="Amund's three outfits" width="280"> | **Amund**<br>*Nearly five. Five more minutes!*<br>A bit of everything, and a sneak. | **Boo!**: leaves a ghost, turns up behind you<br>**Super:** One More Level! |
| <img src="docs/images/outfits-alma.png" alt="Alma's three outfits" width="280"> | **Alma**<br>*Eight. Gets to stay up later.*<br>The oldest, and good at all of it. | **Cartwheel**: feet first, right over low swings<br>**Super:** Big Sister Rules! |
| <img src="docs/images/outfits-mom.png" alt="Mom's three outfits" width="280"> | **Mom**<br>*Has already said it twice.*<br>In charge, and heard from across the room. | **Mom Voice**: pushes people back from a distance<br>**Super:** Bed. Now! |
| <img src="docs/images/outfits-dad.png" alt="Dad's three outfits" width="280"> | **Dad**<br>*Has work in the morning.*<br>Slow. Long arms. Hits like a dad. | **Belly Flop**: up, over, and down with everything<br>**Super:** Because I Said So! |
| <img src="docs/images/outfits-teddy.png" alt="Teddy's three outfits" width="280"> | **Teddy**<br>*Hugs first, asks later.*<br>Sturdy, and best kept at arm's length. | **Bear Hug**: cannot be guarded<br>**Super:** Stuffing Storm! |
| <img src="docs/images/outfits-rex.png" alt="Rex's three outfits" width="280"> | **Rex**<br>*Extinct? Says who?*<br>The one who fights from across the room. | **Fetch!**: throws the beach ball<br>**Super:** Tantrum Rex! |

## Choose your pillow

Pick a fighter, then what they wear and what they swing. Outfits are for looks.
Pillows change every ordinary swing, and anybody can hold any of them.

<div align="center">

<img src="docs/images/choosing.gif" alt="Flipping through pillows and outfits" width="560">

| <img src="docs/images/pillow-classic.png" alt="" height="96"> | <img src="docs/images/pillow-bolster.png" alt="" height="96"> | <img src="docs/images/pillow-cushion.png" alt="" height="96"> | <img src="docs/images/pillow-giant.png" alt="" height="96"> | <img src="docs/images/pillow-donut.png" alt="" height="96"> | <img src="docs/images/pillow-star.png" alt="" height="96"> |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Classic** | **Bolster** | **Cushion** | **Giant** | **Donut** | **Star** |
| Good at everything | Longest reach, slow | Quick and short | Sends people flying, slowest | Soft hits, great guard | Soft hits, sooner supers |

</div>

## Ways to play

- **Story:** seven fights to stay up, the last one against yourself.
- **Versus CPU:** pick a rival, and how awake they are.
- **Two Players:** one keyboard, or a gamepad each.
- **Practice:** a rival who stands still, and a meter that keeps filling.

## Controls

| | Alone | Player 1 of 2 | Player 2 of 2 |
| --- | :---: | :---: | :---: |
| Move, jump, crouch | `WASD` or arrows | `WASD` | arrows |
| Light, heavy | `J` `K` | `F` `G` | `J` `K` |
| Special, super | `L` `I` | `H` `T` | `L` `I` |

`Esc` or `P` pauses. On a phone, drag on the left to move and tap the buttons on the right.

**Getting good at it**

- Hold away from the other fighter to guard, crouching against low swings. Guard at the last moment for a perfect guard.
- Light, light, light is a string. Tap a direction twice to dash.
- Crouch and swing heavy to send them up, then jump after them.
- Hitting and being hit both fill the giggle meter. When it is full, the super is ready.

---

<details>
<summary><b>Building it yourself</b></summary>

<br>

Made with [Sindri](https://github.com/vardirhq/sindri-engine). Check the engine
out beside this repository, at the commit in `.sindri-engine`, and from there:

```bash
cargo run --package sindri-editor -- ../fighting
```

| Where | What |
| --- | --- |
| `assets/scripts/` | The game. `roster` (fighters, moves and pillows), `fighter`, `brain` (the computer), `game` (screens and rounds), `camera`, `effects` |
| `tools/art.py`, `tools/alma.py`, `tools/mom.py`, `tools/costumes.py` | The models: the family, their third outfits and the pillows |
| `tools/scene.py` | The scene, prefabs, stylesheet and poses, from `ui.py`, `game.weave` and `poses.py` |
| `tools/ui_art.py`, `tools/audio.py` | The interface pictures; the sounds and songs |
| `tools/readme_art.py` | The still pictures on this page |
| `tests/runtime/` | Plays the game through its keys and touch screen |
| `textures/`, `docs/legacy/` | The earlier sprite art and its notes, kept but unused |

Everything `scene.py` writes is generated: edit the tools, not
`assets/fighter.scene`, `assets/prefabs/`, `assets/ui/game.weave` or
`assets/scripts/poses.decay`.

```bash
cargo test --manifest-path tests/runtime/Cargo.toml
```

</details>
