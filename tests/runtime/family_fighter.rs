//! Playing the game the way a person does: keys and fingers go in, and what is
//! on the screen is read back.

use std::path::Path;

use sindri_core::{EntityId, SceneEntityId};
use sindri_platform::{InputEvent, Key};
use sindri_runtime::ProjectRun;

const STEP: f32 = 1.0 / 60.0;
const WIDE: [f32; 2] = [1280.0, 720.0];
const SCREENS: [&str; 8] = [
    "title", "menu", "select", "versus", "hud", "result", "guide", "ending",
];

struct Game {
    run: ProjectRun,
}

impl Game {
    fn open(size: [f32; 2]) -> Self {
        let project = Path::new(env!("CARGO_MANIFEST_DIR")).join("../..");
        let run = ProjectRun::open(&project, size).expect("the game opens");
        let mut game = Self { run };
        game.play(0.4);
        game
    }

    fn step(&mut self) {
        let report = self.run.step(STEP).expect("the step runs");
        let notes = report.notes();
        assert!(notes.is_empty(), "a step went wrong: {notes:?}");
    }

    fn play(&mut self, seconds: f32) {
        let mut left = seconds;
        while left > 0.0 {
            self.step();
            left -= STEP;
        }
    }

    fn tap(&mut self, key: Key) {
        self.run.key(key, true);
        self.step();
        self.run.key(key, false);
        self.step();
    }

    fn hold(&mut self, key: Key, seconds: f32) {
        self.run.key(key, true);
        self.play(seconds);
        self.run.key(key, false);
        self.step();
    }

    fn entity(&self, id: &str) -> EntityId {
        self.run
            .world
            .entity_for_source_id(&SceneEntityId::new(id).expect("an id"))
            .unwrap_or_else(|| panic!("{id} exists"))
    }

    fn shown(&self, id: &str) -> bool {
        self.run.world.is_active(self.entity(id))
    }

    fn screen(&self) -> &'static str {
        SCREENS
            .into_iter()
            .find(|name| self.shown(&format!("screen-{name}")))
            .expect("some screen is up")
    }

    fn text(&self, id: &str) -> String {
        let data = self.run.world.get(self.entity(id)).expect("it exists");
        data.components["sindri.ui.text"]["text"]
            .as_str()
            .expect("words")
            .to_owned()
    }

    fn fill(&self, id: &str) -> f64 {
        let data = self.run.world.get(self.entity(id)).expect("it exists");
        data.components["sindri.ui.image"]["fill"]["amount"]
            .as_f64()
            .expect("an amount")
    }

    fn health(&self, side: u8) -> f64 {
        self.fill(&format!("health-{side}"))
    }

    fn live(&self) -> bool {
        self.run.board("Fight.live") > 0.0
    }

    fn until(&mut self, what: &str, seconds: f32, done: impl Fn(&Self) -> bool) {
        let mut left = seconds;
        while left > 0.0 {
            if done(self) {
                return;
            }
            self.step();
            left -= STEP;
        }
        panic!("{what} never happened; the screen is {}", self.screen());
    }

    /// Through the title and `row` rows down the menu, to choosing.
    fn choose(&mut self, row: usize) {
        self.tap(Key::J);
        self.play(1.0);
        assert_eq!(self.screen(), "menu");
        for _ in 0..row {
            self.tap(Key::ArrowDown);
        }
        self.tap(Key::J);
        self.play(1.0);
        assert_eq!(self.screen(), "select");
    }

    /// Practice as the fighter on `card`, against Dad, who only stands there.
    fn practise(card: usize) -> Self {
        Self::practise_with(card, 0)
    }

    /// The same, with the pillow `pillow` steps along the row.
    fn practise_with(card: usize, pillow: usize) -> Self {
        let mut game = Self::open(WIDE);
        game.choose(3);
        for _ in 0..card {
            game.tap(Key::D);
        }
        game.tap(Key::J);
        game.tap(Key::S);
        for _ in 0..pillow {
            game.tap(Key::D);
        }
        game.tap(Key::J);
        game.play(0.2);
        game.tap(Key::J);
        game.until("practice", 12.0, |g| g.screen() == "hud" && g.live());
        game.play(0.3);
        game
    }

    /// Yes to the fighter, to what it wears, and to the rival.
    fn accept(&mut self) {
        for _ in 0..3 {
            self.tap(Key::J);
            self.play(0.2);
        }
    }

    /// Whether something of this name is in the world and switched on.
    fn drawn_named(&self, name: &str) -> bool {
        self.run
            .world
            .entities()
            .any(|(id, data)| data.name.as_deref() == Some(name) && self.run.world.is_active(id))
    }

    /// Which outfit and pillow a side has in its hands, by what is drawn.
    fn drawn(&self, side: u8, who: &str) -> (Vec<&'static str>, Vec<&'static str>) {
        let outfits: Vec<_> = ["", "-alt", "-fun"]
            .into_iter()
            .filter(|o| self.drawn_named(&format!("p{side}-{who}{o}")))
            .collect();
        let rig = format!("p{side}-{who}{}", outfits.first().copied().unwrap_or(""));
        let pillows = ["pillow", "bolster", "cushion", "giant", "donut", "star"]
            .into_iter()
            .filter(|p| self.drawn_named(&format!("{rig}-{p}")))
            .collect();
        (outfits, pillows)
    }

    /// The least health the other side shows in the next `seconds`.
    fn lowest(&mut self, seconds: f32) -> f64 {
        let mut least = self.health(2);
        let mut left = seconds;
        while left > 0.0 {
            self.step();
            least = least.min(self.health(2));
            left -= STEP;
        }
        least
    }

    fn walk_up(&mut self) {
        self.run.key(Key::D, true);
        self.until("meeting", 4.0, |g| {
            g.run.board("Fight.x2") - g.run.board("Fight.x1") < 1.05
        });
        self.run.key(Key::D, false);
        self.play(0.3);
    }
}

#[test]
fn every_row_of_the_menu_leads_somewhere() {
    for (row, screen) in [
        (0, "select"),
        (1, "select"),
        (2, "select"),
        (3, "select"),
        (4, "guide"),
    ] {
        let mut game = Game::open(WIDE);
        assert_eq!(game.screen(), "title");
        game.tap(Key::J);
        game.play(1.0);
        for _ in 0..row {
            game.tap(Key::ArrowDown);
        }
        game.tap(Key::J);
        game.play(1.0);
        assert_eq!(game.screen(), screen, "row {row}");
        game.tap(Key::Escape);
        game.play(1.0);
        assert_eq!(game.screen(), "menu", "and back again");
    }
}

#[test]
fn everybody_can_be_chosen() {
    let mut game = Game::open(WIDE);
    game.choose(1);
    for name in [
        "AGNES", "AMUND", "ALMA", "MOM", "DAD", "TEDDY", "REX", "ANYBODY",
    ] {
        assert_eq!(game.text("side-name-1"), name);
        game.tap(Key::D);
        game.play(0.1);
    }
    assert_eq!(game.text("side-name-1"), "AGNES", "the row goes round");
}

/// Everybody's move on `key` takes at least this much.
fn everybody_lands(key: Key, least_loss: f64) {
    for card in 0..7 {
        let mut game = Game::practise(card);
        game.walk_up();
        assert!(game.health(2) > 0.99, "nobody has been hit yet");
        game.tap(key);
        let lost = 1.0 - game.lowest(3.6);
        assert!(lost > least_loss, "card {card} with {key:?} took {lost}");
    }
}

#[test]
fn everybodys_special_lands() {
    everybody_lands(Key::L, 0.03);
}

#[test]
fn everybodys_super_lands() {
    everybody_lands(Key::I, 0.2);
}

#[test]
fn a_string_does_more_than_one_swing() {
    let mut one = Game::practise(1);
    one.walk_up();
    one.tap(Key::J);
    let single = 1.0 - one.lowest(1.0);
    let mut three = Game::practise(1);
    three.walk_up();
    three.tap(Key::J);
    three.play(0.2);
    three.tap(Key::J);
    three.play(0.22);
    three.tap(Key::J);
    let string = 1.0 - three.lowest(1.0);
    assert!(single > 0.01, "a light swing lands: {single}");
    assert!(string > single * 2.5, "{string} against {single}");
}

#[test]
fn a_guard_stops_what_would_have_landed() {
    // Two players: the second holds away from the first, or does not.
    let swing = |guard: bool| {
        let mut game = Game::open(WIDE);
        game.choose(2);
        for _ in 0..2 {
            game.tap(Key::F);
            game.tap(Key::J);
        }
        game.until("the fight", 14.0, Game::live);
        game.walk_up();
        if guard {
            game.run.key(Key::ArrowRight, true);
            game.play(0.2);
        }
        game.tap(Key::F);
        game.play(0.5);
        game.run.key(Key::ArrowRight, false);
        game.health(2)
    };
    assert!(swing(false) < 0.99);
    assert!(swing(true) > 0.985, "a guard keeps it out");
}

#[test]
fn the_computer_beats_somebody_who_never_swings() {
    let mut game = Game::open(WIDE);
    game.choose(1);
    game.accept();
    game.until("the fight", 14.0, Game::live);
    game.run.set_board("Cpu.level", 3.0);
    game.until("a result", 150.0, |g| g.screen() == "result");
    assert_eq!(game.text("result-name"), "DAD");
    assert_eq!(game.text("result-label-0"), "REMATCH");
    game.play(0.7);
    game.tap(Key::J);
    game.play(1.5);
    assert_eq!(game.screen(), "hud", "straight into the rematch");
    game.until("the next fight", 6.0, Game::live);
    assert!(game.health(1) > 0.9, "with health back");
}

#[test]
fn a_fight_waits_while_it_is_paused() {
    let mut game = Game::open(WIDE);
    game.choose(1);
    game.accept();
    game.until("the fight", 14.0, Game::live);
    game.play(0.5);
    game.tap(Key::Escape);
    let before = (game.text("timer-text"), game.run.board("Fight.x2"));
    game.play(3.0);
    assert!(game.shown("screen-pause"));
    assert_eq!(
        before,
        (game.text("timer-text"), game.run.board("Fight.x2"))
    );
    game.tap(Key::Escape);
    game.play(2.0);
    assert!(!game.shown("screen-pause"));
    assert_ne!(before.0, game.text("timer-text"), "and then goes on");
}

#[test]
fn thumbs_can_play_it() {
    let mut game = Game::open([844.0, 390.0]);
    let press = |game: &mut Game, id: &str| {
        let [x, y] = game.run.on_screen(game.entity(id)).expect("laid out");
        game.run
            .input
            .apply(InputEvent::TouchStarted { id: 1, x, y });
        game.play(0.1);
        game.run.input.apply(InputEvent::TouchEnded { id: 1 });
        game.play(1.2);
    };
    game.run.input.apply(InputEvent::TouchStarted {
        id: 1,
        x: 420.0,
        y: 200.0,
    });
    game.play(0.1);
    game.run.input.apply(InputEvent::TouchEnded { id: 1 });
    game.play(1.2);
    assert_eq!(game.screen(), "menu");
    press(&mut game, "menu-row-3");
    assert_eq!(game.screen(), "select");
    press(&mut game, "card-1");
    press(&mut game, "card-1");
    press(&mut game, "gear-next-1-1");
    press(&mut game, "gear-next-0-1");
    assert_eq!(game.text("gear-name-1-1"), "BOLSTER");
    assert_eq!(game.text("gear-name-0-1"), "TARTAN");
    press(&mut game, "gear-go-1");
    // Dad is already looked at, so one press settles it.
    press(&mut game, "card-4");
    game.until("practice", 14.0, |g| g.screen() == "hud" && g.live());
    assert!(game.shown("touch"), "the thumb buttons are up");
    // The left thumb walks, by dragging.
    let from = game.run.board("Fight.x1");
    game.run.input.apply(InputEvent::TouchStarted {
        id: 2,
        x: 120.0,
        y: 260.0,
    });
    game.step();
    game.run.input.apply(InputEvent::TouchMoved {
        id: 2,
        x: 190.0,
        y: 260.0,
    });
    game.play(0.4);
    assert!(game.run.board("Fight.x1") > from + 0.5, "it walked");
    game.play(0.5);
    // And the right one swings while it does.
    let [x, y] = game
        .run
        .on_screen(game.entity("touch-0"))
        .expect("laid out");
    game.run
        .input
        .apply(InputEvent::TouchStarted { id: 3, x, y });
    assert!(game.lowest(0.5) < 0.99, "and it swung");
}

#[test]
fn every_window_shape_can_be_laid_out() {
    for size in [
        [390.0, 844.0],
        [320.0, 700.0],
        [1024.0, 768.0],
        [2560.0, 720.0],
    ] {
        let mut game = Game::open(size);
        game.choose(1);
        game.accept();
        game.until("the fight", 14.0, Game::live);
        game.hold(Key::D, 0.5);
        game.tap(Key::Escape);
        game.play(0.2);
    }
}

#[test]
fn an_outfit_and_a_pillow_can_be_picked_and_are_remembered() {
    let mut game = Game::open(WIDE);
    game.choose(1);
    game.tap(Key::J);
    assert!(game.shown("gear-1-1"), "dressing");
    assert_eq!(game.drawn(1, "agnes"), (vec![""], vec!["pillow"]));
    game.tap(Key::A);
    assert_eq!(game.drawn(1, "agnes").0, ["-fun"], "the row goes round");
    game.tap(Key::S);
    let reach = game.fill("reach-1");
    for (name, slug) in [
        ("BOLSTER", "bolster"),
        ("CUSHION", "cushion"),
        ("GIANT", "giant"),
        ("DONUT", "donut"),
        ("STAR", "star"),
        ("CLASSIC", "pillow"),
        ("BOLSTER", "bolster"),
    ] {
        game.tap(Key::D);
        assert_eq!(game.text("gear-name-1-1"), name);
        assert_eq!(game.drawn(1, "agnes"), (vec!["-fun"], vec![slug]));
    }
    assert!(game.fill("reach-1") > reach + 0.1, "the bars follow");
    game.tap(Key::J);
    assert!(game.shown("side-ok-1"));
    // Back out to the menu, look away, and look again.
    for _ in 0..3 {
        game.tap(Key::Escape);
    }
    game.play(1.0);
    assert_eq!(game.screen(), "menu");
    game.tap(Key::J);
    game.play(1.0);
    game.tap(Key::D);
    game.tap(Key::A);
    assert_eq!(game.drawn(1, "agnes"), (vec!["-fun"], vec!["bolster"]));
    // And it is what goes into the fight.
    game.accept();
    game.until("the fight", 14.0, Game::live);
    assert_eq!(game.drawn(1, "agnes"), (vec!["-fun"], vec!["bolster"]));
    assert_eq!(game.drawn(2, "dad"), (vec![""], vec!["giant"]));
}

#[test]
fn twins_never_dress_the_same() {
    let mut game = Game::open(WIDE);
    game.choose(2);
    // The second player walks from Dad back to Agnes.
    game.tap(Key::ArrowLeft);
    game.tap(Key::ArrowLeft);
    game.tap(Key::F);
    game.tap(Key::J);
    for _ in 0..4 {
        assert_ne!(game.drawn(1, "agnes").0, game.drawn(2, "agnes").0);
        game.tap(Key::ArrowRight);
        assert_ne!(game.drawn(1, "agnes").0, game.drawn(2, "agnes").0);
        game.tap(Key::D);
    }
    game.tap(Key::F);
    game.tap(Key::J);
    game.until("the fight", 14.0, Game::live);
    assert_ne!(game.drawn(1, "agnes").0, game.drawn(2, "agnes").0);
}

#[test]
fn pillows_change_how_a_swing_lands() {
    let hit = |pillow: usize| {
        let mut game = Game::practise_with(1, pillow);
        game.walk_up();
        game.tap(Key::K);
        let lost = 1.0 - game.lowest(1.4);
        assert!(lost > 0.01, "pillow {pillow} lands: {lost}");
        lost
    };
    let classic = hit(0);
    assert!(hit(3) > classic * 1.15, "the giant one hits harder");
    assert!(hit(4) < classic * 0.97, "the donut softer");
    assert!(hit(5) < classic * 0.97, "and so does the star");
}
