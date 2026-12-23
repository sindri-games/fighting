# Family Fighter

A bedtime pillow fight. Five fighters, one bedroom, best of three rounds, and
whoever loses falls asleep. Made with [Sindri](https://github.com/vardirhq/sindri-engine).

| Fighter | Special | Super |
| --- | --- | --- |
| Agnes | Zoomies: a spinning run through people | No Bedtime! |
| Amund | Boo!: leaves a ghost, turns up behind you | One More Level! |
| Dad | Belly Flop: up, over, and all of him down | Because I Said So! |
| Teddy | Bear Hug: cannot be guarded | Stuffing Storm! |
| Rex | Fetch!: throws the beach ball | Tantrum Rex! |

**Modes:** Story (five fights, the last against yourself), Versus CPU, Two
Players, Practice.

## Controls

| | Alone | Player 1 of 2 | Player 2 of 2 |
| --- | --- | --- | --- |
| Move, jump, crouch | WASD or arrows | WASD | arrows |
| Light, heavy | J, K | F, G | J, K |
| Special, super | L, I | H, T | L, I |

Esc or P pauses. Gamepads work, one each for two players, and a phone held
sideways gets a drag stick and buttons.

- Hold away from the other fighter to guard, crouching against low swings.
  Guard at the last moment for a perfect guard.
- Tap a direction twice to dash. Light, light, light is a string.
- Crouch and swing heavy to send them up, then jump after them.
- Hitting and being hit fill the giggle meter. When it is full, the super is ready.

## Run it

Check out `vardirhq/sindri-engine` beside this repository, at the commit in
`.sindri-engine`. From the engine:

```bash
cargo run --package sindri-editor -- ../fighting
```

## Layout

- `assets/scripts/`: the game. `roster` (who everybody is and what their moves
  do), `fighter`, `brain` (the computer), `game` (screens and rounds), `camera`,
  `effects`.
- `tools/`: makes everything else. After a change, run what you touched:
  - `art.py` the models, `ui_art.py` the interface pictures, `audio.py` the
    sounds and songs.
  - `scene.py` the scene, stylesheet and poses, from `ui.py`, `game.weave` and
    `poses.py`. Edit those, not `assets/fighter.scene`, `assets/ui/game.weave`
    or `assets/scripts/poses.decay`.
- `tests/runtime/`: plays the game through its keys and touch screen.
- `textures/`, `docs/legacy/`: the earlier sprite art and its notes, kept but unused.
