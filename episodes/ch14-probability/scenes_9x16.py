import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from manim import (
    config,
    Scene,
    VGroup,
    Circle,
    Square,
    RoundedRectangle,
    Dot,
    Line,
    FadeOut,
    Transform,
    Circumscribe,
    Indicate,
    Flash,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    rate_functions,
)
from shared.theme import (
    BG,
    CYAN,
    AMBER,
    GREEN,
    CORAL,
    TEXT,
    SAFE_9X16_MAX_W,
    SAFE_9X16_SHIFT_X,
    te_text,
    safe_fade_in,
    card_box,
    brand_pill,
)
from shared.characters import build_character, speak_bounce, safe_sfx

config.frame_width = 9.0
config.frame_height = 16.0
config.background_color = BG


def make_die(val: int, color: str = GREEN, size: float = 1.0) -> VGroup:
    box = RoundedRectangle(
        width=size,
        height=size,
        corner_radius=0.18,
        fill_color="#0e1b31",
        fill_opacity=1,
        stroke_color=color,
        stroke_width=4,
    )
    pips_map = {
        1: [(0, 0)],
        2: [(-0.26, 0.26), (0.26, -0.26)],
        3: [(-0.26, 0.26), (0, 0), (0.26, -0.26)],
        4: [(-0.26, 0.26), (0.26, 0.26), (-0.26, -0.26), (0.26, -0.26)],
        5: [(-0.26, 0.26), (0.26, 0.26), (0, 0), (-0.26, -0.26), (0.26, -0.26)],
        6: [(-0.26, 0.28), (0.26, 0.28), (-0.26, 0), (0.26, 0), (-0.26, -0.28), (0.26, -0.28)],
    }
    dots = VGroup(*[Dot(point=[x * size, y * size, 0], radius=0.08 * size, color=color) for x, y in pips_map[val]])
    return VGroup(box, dots)


class ProbabilityActive9x16(Scene):
    """Exact 42.0s Active 2.0 Reel synced with captions.srt & live probability lab."""

    def construct(self):
        sx = RIGHT * SAFE_9X16_SHIFT_X
        pill = brand_pill("V R TOGETHER • CH 14", max_width=5.4).move_to(UP * 5.2 + sx)
        self.add(pill)

        # --- 0.0 -> 7.0s: FRAME-0 COIN PARADOX ---
        head = te_text(
            "2 Coins: HH vs 1H+1T\nసేమ్ chance ఆ? కాదు!",
            size=35, color=AMBER, weight="BOLD", max_width=SAFE_9X16_MAX_W,
        ).move_to(UP * 3.55 + sx)
        c1 = VGroup(
            Circle(radius=0.72, fill_color="#f59e0b", fill_opacity=1, stroke_color="#fef3c7", stroke_width=4),
            te_text("H", size=44, color=BG, weight="BOLD"),
        ).move_to(LEFT * 1.15 + UP * 1.45 + sx)
        c2 = VGroup(
            Circle(radius=0.72, fill_color="#0284c7", fill_opacity=1, stroke_color="#e0f2fe", stroke_width=4),
            te_text("T", size=44, color=BG, weight="BOLD"),
        ).move_to(RIGHT * 1.15 + UP * 1.45 + sx)
        b_hh = VGroup(
            card_box(3.0, 1.5, CORAL),
            te_text("HH = 1/4\n(25%)", size=27, color=CORAL, weight="BOLD"),
        ).move_to(LEFT * 1.7 + DOWN * 0.55 + sx)
        b_ht = VGroup(
            card_box(3.0, 1.5, GREEN),
            te_text("1H+1T = 2/4\n(50%!)", size=27, color=GREEN, weight="BOLD"),
        ).move_to(RIGHT * 1.7 + DOWN * 0.55 + sx)
        vas = build_character("vasista", mood="aha", radius=0.58).move_to(DOWN * 2.9 + LEFT * 1.8 + sx)
        lbl_v = te_text("ఒకటి DOUBLE likely!", size=26, color=CYAN, weight="BOLD", max_width=4.0).next_to(vas, RIGHT, buff=0.25)

        self.add(head, c1, c2, b_hh, b_ht, vas, lbl_v)
        safe_sfx(self, "assets/sfx/coin.wav")
        self.play(
            c1.animate.shift(UP * 0.7).rotate(3.14),
            c2.animate.shift(UP * 0.7).rotate(-3.14),
            rate_func=rate_functions.there_and_back, run_time=0.85,
        )
        self.play(Indicate(b_ht, color=GREEN, scale_factor=1.12), Flash(b_ht.get_center(), color=GREEN), run_time=0.75)
        speak_bounce(self, vas, run_time=0.5)
        self.wait(4.9)  # t = 7.0s

        # --- 7.0 -> 15.0s: VEERA TRAP & MYTHILI SPLIT ---
        self.play(FadeOut(VGroup(head, c1, c2, b_hh, b_ht, lbl_v)), FadeOut(vas), run_time=0.4)
        mahaveer = build_character("mahaveer", mood="trap", radius=0.60).move_to(UP * 3.1 + LEFT * 2.1 + sx)
        vq = te_text("Mahaveer:\nHH, HT, TT — 1/3 కదా?", size=27, color=CORAL, weight="BOLD", max_width=4.2).next_to(mahaveer, RIGHT, buff=0.2)
        self.play(safe_fade_in(mahaveer, run_time=0.35), safe_fade_in(vq, run_time=0.35))
        safe_sfx(self, "assets/sfx/boing.wav")
        self.play(vq.animate.shift(RIGHT * 0.14), rate_func=rate_functions.wiggle, run_time=0.6)
        self.wait(1.7)

        tiles = VGroup(*[
            VGroup(
                card_box(1.42, 1.35, GREEN if t in ("HT", "TH") else CYAN),
                te_text(t, size=28, color=GREEN if t in ("HT", "TH") else TEXT, weight="BOLD"),
            )
            for t in ["HH", "HT", "TH", "TT"]
        ]).arrange(RIGHT, buff=0.18).move_to(UP * 0.65 + sx)
        split_msg = te_text("HT & TH వేర్వేరు! 4 సమాన దారులు!", size=27, color=AMBER, weight="BOLD", max_width=SAFE_9X16_MAX_W).move_to(DOWN * 1.0 + sx)
        myth = build_character("mythili", mood="aha", radius=0.56).move_to(DOWN * 2.8 + sx)

        self.play(safe_fade_in(tiles, run_time=0.55), safe_fade_in(split_msg, run_time=0.45), safe_fade_in(myth, run_time=0.4))
        self.play(Circumscribe(tiles[1:3], color=GREEN, buff=0.1), run_time=0.9)
        self.wait(2.7)  # t = 15.0s

        # --- 15.0 -> 24.0s: 8-MARK DICE ARENA (6x6 GLOWING DIAGONAL) ---
        self.play(FadeOut(VGroup(vq, tiles, split_msg)), FadeOut(mahaveer), FadeOut(myth), run_time=0.4)
        d1 = make_die(3, GREEN, 0.95).move_to(LEFT * 0.8 + UP * 3.5 + sx)
        d2 = make_die(5, AMBER, 0.95).move_to(RIGHT * 0.8 + UP * 3.5 + sx)
        d_head = te_text("2 Dice → n(S) = 36", size=31, color=CYAN, weight="BOLD", max_width=SAFE_9X16_MAX_W).move_to(UP * 2.45 + sx)

        grid = VGroup()
        hits = VGroup()
        for r in range(1, 7):
            for c in range(1, 7):
                is_sum8 = (r + c == 8)
                is_dbl = (r == c)
                sq = Square(
                    side_length=0.72,
                    fill_color=GREEN if is_sum8 else (AMBER if is_dbl else "#0e1b31"),
                    fill_opacity=0.88 if is_sum8 else (0.28 if is_dbl else 0.95),
                    stroke_color=GREEN if is_sum8 else (AMBER if is_dbl else "#1e3a5f"),
                    stroke_width=2,
                )
                sq.move_to(RIGHT * ((c - 3.5) * 0.78) + UP * ((3.5 - r) * 0.78 - 0.15) + sx)
                lbl = te_text(f"{r},{c}", size=14, color=BG if is_sum8 else TEXT, weight="BOLD" if is_sum8 else "NORMAL").move_to(sq)
                cell = VGroup(sq, lbl)
                grid.add(cell)
                if is_sum8:
                    hits.add(cell)

        sum_tag = te_text("Sum = 8 → 5/36  |  Doublet → 6/36 = 1/6", size=24, color=GREEN, weight="BOLD", max_width=SAFE_9X16_MAX_W).move_to(DOWN * 3.35 + sx)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.play(safe_fade_in(d1, run_time=0.4), safe_fade_in(d2, run_time=0.4), safe_fade_in(d_head, run_time=0.4))
        self.play(safe_fade_in(grid, run_time=0.8), safe_fade_in(sum_tag, run_time=0.45))
        self.play(Indicate(hits, color=AMBER, scale_factor=1.18), run_time=1.0)
        self.wait(5.55)  # t = 24.0s

        # --- 24.0 -> 31.0s: 5s ACTIVE-RECALL PAUSE (FACE CARDS TRAP) ---
        self.play(FadeOut(VGroup(d1, d2, d_head, grid, sum_tag)), run_time=0.4)
        q_txt = te_text(
            "PAUSE & CALL IT!\n52 Cards లో ఎన్ని Face Cards?\nAce కూడా Face Card ఆ?",
            size=30, color=AMBER, weight="BOLD", max_width=SAFE_9X16_MAX_W,
        ).move_to(UP * 2.5 + sx)
        cards = VGroup(*[
            VGroup(
                card_box(1.18, 1.55, GREEN if ch != "A♣" else CORAL),
                te_text(ch, size=27, color=GREEN if ch != "A♣" else CORAL, weight="BOLD"),
            )
            for ch in ["J♠", "Q♥", "K♦", "A♣"]
        ]).arrange(RIGHT, buff=0.22).move_to(UP * 0.4 + sx)
        ring = Circle(radius=0.52, stroke_color=AMBER, stroke_width=6).move_to(DOWN * 1.45 + sx)
        tnum = te_text("5", size=34, color=AMBER, weight="BOLD").move_to(ring)
        self.play(safe_fade_in(q_txt, run_time=0.4), safe_fade_in(cards, run_time=0.4), safe_fade_in(VGroup(ring, tnum), run_time=0.3))
        for n in ["4", "3", "2", "1"]:
            safe_sfx(self, "assets/sfx/tick.wav")
            self.wait(0.75)
            self.play(Transform(tnum, te_text(n, size=34, color=AMBER, weight="BOLD").move_to(ring)), run_time=0.15)
        ans = te_text(
            "✅ 12 మాత్రమే! (J, Q, K × 4)\nAce is NOT a face card!",
            size=27, color=GREEN, weight="BOLD", max_width=SAFE_9X16_MAX_W,
        ).move_to(DOWN * 2.85 + sx)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(safe_fade_in(ans, run_time=0.4), Indicate(cards[3], color=CORAL))
        self.wait(1.5)  # t = 31.0s

        # --- 31.0 -> 36.0s: GOLDEN RULE & 1.2 TRAP ---
        self.play(FadeOut(VGroup(q_txt, cards, ring, tnum, ans)), run_time=0.35)
        rule = VGroup(card_box(6.1, 1.5, CYAN), te_text("P(E) = n(E) / n(S)", size=36, color=TEXT, weight="BOLD")).move_to(UP * 1.9 + sx)
        bar = Line(LEFT * 2.6 + DOWN * 0.2 + sx, RIGHT * 2.6 + DOWN * 0.2 + sx, color=GREEN, stroke_width=10)
        b_lbl = te_text("0  ────────  0.5  ────────  1", size=24, color=AMBER, weight="BOLD", max_width=6.2).next_to(bar, DOWN, buff=0.25)
        bad = te_text("1.2 ❌ IMPOSSIBLE!", size=31, color=CORAL, weight="BOLD").move_to(DOWN * 1.65 + sx)
        self.play(safe_fade_in(rule, run_time=0.45), safe_fade_in(VGroup(bar, b_lbl), run_time=0.45), safe_fade_in(bad, run_time=0.4))
        self.play(bad.animate.shift(RIGHT * 0.14), rate_func=rate_functions.wiggle, run_time=0.55)
        self.wait(2.8)  # t = 36.0s

        # --- 36.0 -> 42.0s: CHALLENGE & VALUES SIGN-OFF ---
        self.play(FadeOut(VGroup(rule, bar, b_lbl, bad)), run_time=0.35)
        chal = te_text("Comment Challenge:\nP(win) = 0.35 → P(not win) = ?", size=30, color=AMBER, weight="BOLD", max_width=SAFE_9X16_MAX_W).move_to(UP * 1.6 + sx)
        close = te_text("Think, discover, and own it.\nWe are together.", size=32, color=GREEN, weight="BOLD", max_width=SAFE_9X16_MAX_W).move_to(DOWN * 0.6 + sx)
        link = te_text("Try live lab: vr-together-lessons/probability/", size=21, color=CYAN, max_width=SAFE_9X16_MAX_W).move_to(DOWN * 2.3 + sx)
        self.play(safe_fade_in(chal, run_time=0.45), safe_fade_in(close, run_time=0.45), safe_fade_in(link, run_time=0.4))
        self.wait(4.35)  # t = 42.0s
