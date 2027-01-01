import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from manim import (
    config,
    Scene,
    MovingCameraScene,
    VGroup,
    Group,
    Circle,
    Square,
    Line,
    Rectangle,
    Indicate,
    Circumscribe,
    Flash,
    FadeOut,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    rate_functions,
)
from shared.theme import (
    BG,
    CARD2,
    CYAN,
    AMBER,
    GREEN,
    CORAL,
    TEXT,
    MUTED,
    CLOSING_LINE,
    te_text,
    safe_fade_in,
    card_box,
    brand_pill,
)
from shared.characters import build_character, speak_bounce, safe_sfx

# Optional manim-slides support for classroom pause beats
try:
    from manim_slides import Slide as SlideBase
    HAS_SLIDES = True
except ImportError:
    SlideBase = Scene
    HAS_SLIDES = False

config.frame_width = 16.0
config.frame_height = 9.0
config.background_color = BG


def pause_beat(scene, seconds: float = 3.0):
    if HAS_SLIDES and hasattr(scene, "next_slide"):
        scene.next_slide()
    else:
        scene.wait(seconds)


class Scene01CoinParadox(SlideBase):
    """2-Coin Paradox: HH (25%) vs 1H+1T (50%) vs Mahaveer's 1/3 trap."""

    def construct(self):
        pill = brand_pill("V R TOGETHER • CH 14 PROBABILITY").to_edge(UP, buff=0.35)
        head = te_text(
            "2 Coins ఎగరేస్తే: HH vs 1H+1T — ఏది ఎక్కువ likely?",
            size=36, color=CYAN, weight="BOLD", max_width=13.5,
        ).next_to(pill, DOWN, buff=0.25)
        self.add(pill, head)

        tiles = VGroup(*[
            VGroup(
                card_box(2.5, 2.0, GREEN if t in ("HT", "TH") else (CORAL if t == "HH" else CYAN)),
                te_text(f"{t}\n25%", size=32, color=GREEN if t in ("HT", "TH") else TEXT, weight="BOLD"),
            )
            for t in ["HH", "HT", "TH", "TT"]
        ]).arrange(RIGHT, buff=0.45).shift(UP * 0.2)

        vas = build_character("vasista", mood="aha", radius=0.62).shift(LEFT * 5.2 + DOWN * 2.5)
        mahaveer = build_character("mahaveer", mood="trap", radius=0.62).shift(LEFT * 3.5 + DOWN * 2.5)
        myth = build_character("mythili", mood="aha", radius=0.62).shift(RIGHT * 4.5 + DOWN * 2.5)

        summary = te_text(
            "HH = 1/4 (25%)   |   1H + 1T = {HT, TH} = 2/4 (50%!)",
            size=30, color=AMBER, weight="BOLD", max_width=11.0,
        ).shift(DOWN * 2.5 + RIGHT * 0.1)

        safe_sfx(self, "assets/sfx/coin.wav")
        self.play(safe_fade_in(tiles, run_time=0.7), safe_fade_in(Group(vas, mahaveer, myth), run_time=0.5))
        speak_bounce(self, mahaveer, run_time=0.45)
        self.play(Circumscribe(tiles[1:3], color=GREEN, buff=0.14), safe_fade_in(summary, run_time=0.5))
        speak_bounce(self, myth, run_time=0.45)
        pause_beat(self, 3.0)


class Scene02DiceArena(MovingCameraScene):
    """8-Mark BSEAP Board Problem with animated 6x6 heatmap & camera zoom."""

    def construct(self):
        pill = brand_pill("8-MARK DICE ARENA • n(S) = 36").to_edge(UP, buff=0.3)
        self.add(pill)

        grid = VGroup()
        sum8, dbl, gt10 = VGroup(), VGroup(), VGroup()
        for r in range(1, 7):
            for c in range(1, 7):
                sq = Square(side_length=0.84, fill_color=CARD2, fill_opacity=0.95, stroke_color="#1e3a5f", stroke_width=2)
                sq.move_to(LEFT * 2.7 + RIGHT * ((c - 3.5) * 0.90) + UP * ((3.5 - r) * 0.90 - 0.35))
                lbl = te_text(f"{r},{c}", size=16, color=TEXT).move_to(sq)
                cell = VGroup(sq, lbl)
                grid.add(cell)
                if r + c == 8:
                    sum8.add(cell)
                if r == c:
                    dbl.add(cell)
                if r + c > 10:
                    gt10.add(cell)

        panel = VGroup(
            card_box(5.6, 5.2, CYAN, fill=CARD2),
            te_text(
                "2 Fair Dice (BSEAP 8m)\n\n"
                "(i) Sum = 8:\n    5/36  (≈ 0.139)\n\n"
                "(ii) Doublet:\n    6/36 = 1/6  (≈ 0.167)\n\n"
                "(iii) Sum > 10 (11,12 only!):\n    3/36 = 1/12  (≈ 0.083)",
                size=22, color=TEXT, weight="BOLD", max_width=5.0,
            ),
        ).move_to(RIGHT * 4.4 + DOWN * 0.35)

        safe_sfx(self, "assets/sfx/pop.wav")
        self.play(safe_fade_in(grid, run_time=0.8), safe_fade_in(panel, run_time=0.6))

        # Highlight (i) Sum = 8
        self.play(*[cell[0].animate.set_fill(GREEN, opacity=0.85) for cell in sum8], run_time=0.6)
        self.play(Indicate(sum8, color=AMBER), run_time=0.7)
        self.wait(1.2)
        # Highlight (ii) Doublet
        self.play(*[cell[0].animate.set_fill(CARD2, opacity=0.95) for cell in sum8], run_time=0.3)
        self.play(*[cell[0].animate.set_fill(AMBER, opacity=0.85) for cell in dbl], run_time=0.6)
        self.wait(1.2)
        # Zoom camera onto (iii) Sum > 10 corner!
        self.play(*[cell[0].animate.set_fill(CARD2, opacity=0.95) for cell in dbl], run_time=0.3)
        self.play(*[cell[0].animate.set_fill(CORAL, opacity=0.90) for cell in gt10], run_time=0.6)
        safe_sfx(self, "assets/sfx/whoosh.wav")
        self.play(self.camera.frame.animate.scale(0.62).move_to(gt10.get_center() + LEFT * 0.3), run_time=0.9)
        self.wait(1.8)
        self.play(self.camera.frame.animate.scale(1 / 0.62).move_to([0, 0, 0]), run_time=0.7)
        self.wait(1.0)


class Scene03FaceCardsTrap(SlideBase):
    """52-Card breakdown + 0 <= P(E) <= 1 sanity rule."""

    def construct(self):
        pill = brand_pill("TRAPS: FACE CARDS & RANGE RULE").to_edge(UP, buff=0.35)
        self.add(pill)

        bars = VGroup(
            VGroup(card_box(3.8, 2.2, GREEN), te_text("Face Cards\nJ, Q, K × 4\n= 12 / 52 (3/13)", size=24, color=GREEN, weight="BOLD")),
            VGroup(card_box(3.8, 2.2, CORAL), te_text("Aces (NOT Face!)\n4 Aces\n= 4 / 52 (1/13)", size=24, color=CORAL, weight="BOLD")),
            VGroup(card_box(3.8, 2.2, CYAN), te_text("Number Cards\n2 to 10 × 4\n= 36 / 52 (9/13)", size=24, color=CYAN, weight="BOLD")),
        ).arrange(RIGHT, buff=0.5).shift(UP * 0.9)

        total_lbl = te_text("Check: 12 + 4 + 36 = 52 Cards ✅", size=28, color=AMBER, weight="BOLD").shift(DOWN * 0.95)
        rule = te_text("0 ≤ P(E) ≤ 1   →   1.2 ❌ IMPOSSIBLE!", size=32, color=TEXT, weight="BOLD").shift(DOWN * 2.35)
        bad_flash = Flash(rule.get_center() + RIGHT * 2.8, color=CORAL)

        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(safe_fade_in(bars, run_time=0.7), safe_fade_in(total_lbl, run_time=0.5))
        pause_beat(self, 2.0)
        safe_sfx(self, "assets/sfx/boing.wav")
        self.play(safe_fade_in(rule, run_time=0.5), bad_flash)
        pause_beat(self, 2.5)


class Scene04ValuesAndChallenge(SlideBase):
    """Values closing & bridge to live Probability lab."""

    def construct(self):
        v = build_character("vasista", mood="happy", radius=0.72).shift(UP * 2.2)
        msg = te_text(
            "Probability భయం కాదు — స్పష్టమైన నిర్ణయం తీసుకునే శక్తి!\n"
            "Comment Challenge: P(win) = 0.35 → P(not win) = ?",
            size=30, color=AMBER, weight="BOLD", max_width=13.0,
        ).shift(UP * 0.1)
        close = te_text(CLOSING_LINE, size=34, color=GREEN, weight="BOLD", max_width=12.5).shift(DOWN * 1.55)
        lab = te_text("Live Free Lab: sreenivas71079.github.io/vr-together-lessons/probability/", size=22, color=CYAN, max_width=13.0).shift(DOWN * 2.75)

        self.play(safe_fade_in(v), safe_fade_in(msg))
        speak_bounce(self, v, run_time=0.5)
        self.play(safe_fade_in(close), safe_fade_in(lab))
        pause_beat(self, 3.0)
