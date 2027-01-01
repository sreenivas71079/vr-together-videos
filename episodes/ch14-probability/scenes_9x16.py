import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from manim import (
    config,
    Scene,
    VGroup,
    Group,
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
    CARD2,
    CYAN,
    AMBER,
    GREEN,
    CORAL,
    TEXT,
    MUTED,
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

EP_DIR = Path(__file__).resolve().parent


def load_timings() -> dict:
    p = EP_DIR / "voice_timings.json"
    if p.exists():
        data = json.loads(p.read_text(encoding="utf-8"))
        return {item["id"]: item for item in data["lines"]}, float(data["total_duration"])
    return {}, 63.0


def make_die(val: int, color: str = GREEN, size: float = 0.95) -> VGroup:
    box = RoundedRectangle(
        width=size, height=size, corner_radius=0.18,
        fill_color="#0e1b31", fill_opacity=1,
        stroke_color=color, stroke_width=4,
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


def speaker_bubble(speaker_name: str, accent: str, te_line: str, en_line: str, sx) -> Group:
    box = card_box(6.6, 1.85, stroke_color=accent, fill=CARD2, stroke_width=3.2).move_to(DOWN * 2.15 + sx)
    who = te_text(speaker_name.upper(), size=19, color=accent, weight="BOLD").move_to(box.get_top() + DOWN * 0.28)
    te = te_text(te_line, size=23, color=TEXT, weight="BOLD", max_width=6.05).move_to(box.get_center() + DOWN * 0.04)
    en = te_text(en_line, size=18, color=MUTED, max_width=6.05).move_to(box.get_bottom() + UP * 0.26)
    return Group(box, who, te, en)


def cast_strip(active: str, sx) -> Group:
    order = [("vasista", CYAN), ("rama", "#60a5fa"), ("adi", GREEN), ("mythili", "#f472b6"), ("mahaveer", AMBER)]
    items = []
    for key, col in order:
        is_act = (key == active)
        r = 0.44 if is_act else 0.34
        ch = build_character(key, mood="happy", radius=r)
        if not is_act:
            ch.set_opacity(0.45)
        items.append(ch)
    grp = Group(*items).arrange(RIGHT, buff=0.28).move_to(DOWN * 3.85 + sx)
    return grp


class ProbabilityActive9x16(Scene):
    """Exact voice-synced Active 2.0 vertical reel starring the real V R TOGETHER cast."""

    def wait_until(self, target_sec: float):
        rem = target_sec - self.time
        if rem > 0.02:
            self.wait(rem)

    def construct(self):
        lines, total_dur = load_timings()
        sx = RIGHT * SAFE_9X16_SHIFT_X

        def t_start(key: str, fallback: float) -> float:
            return float(lines[key]["actual_start"]) if key in lines else fallback

        def t_end(key: str, fallback: float) -> float:
            return float(lines[key]["actual_end"]) if key in lines else fallback

        # Persistent subtle top brand pill (inside 9:16 safe zone)
        pill = brand_pill("V R TOGETHER • CH 14 PROBABILITY", max_width=5.8).move_to(UP * 5.35 + sx)
        self.add(pill)

        # ==========================================================
        # BEAT 1: FRAME-0 COIN PARADOX (Vasista Sir)
        # ==========================================================
        head = te_text(
            "2 Coins: HH vs 1H+1T\nసేమ్ chance ఆ? కాదు!",
            size=34, color=AMBER, weight="BOLD", max_width=SAFE_9X16_MAX_W,
        ).move_to(UP * 3.9 + sx)
        c1 = VGroup(
            Circle(radius=0.72, fill_color="#f59e0b", fill_opacity=1, stroke_color="#fef3c7", stroke_width=4),
            te_text("H", size=44, color=BG, weight="BOLD"),
        ).move_to(LEFT * 1.15 + UP * 1.9 + sx)
        c2 = VGroup(
            Circle(radius=0.72, fill_color="#0284c7", fill_opacity=1, stroke_color="#e0f2fe", stroke_width=4),
            te_text("T", size=44, color=BG, weight="BOLD"),
        ).move_to(RIGHT * 1.15 + UP * 1.9 + sx)
        b_hh = VGroup(
            card_box(3.0, 1.45, CORAL),
            te_text("HH = 1/4\n(25%)", size=27, color=CORAL, weight="BOLD"),
        ).move_to(LEFT * 1.65 + UP * 0.05 + sx)
        b_ht = VGroup(
            card_box(3.0, 1.45, GREEN),
            te_text("1H+1T = 2/4\n(50%!)", size=27, color=GREEN, weight="BOLD"),
        ).move_to(RIGHT * 1.65 + UP * 0.05 + sx)

        bub1 = speaker_bubble(
            "Vasista Sir", CYAN,
            "2 Coins: HH కి, 1H+1T కి ఒకే chance ఆ?",
            "No! One result is TWICE as likely!", sx,
        )
        cast1 = cast_strip("vasista", sx)

        self.add(head, c1, c2, b_hh, b_ht, bub1, cast1)
        safe_sfx(self, "assets/sfx/coin.wav")
        self.play(
            c1.animate.shift(UP * 0.65).rotate(3.14),
            c2.animate.shift(UP * 0.65).rotate(-3.14),
            rate_func=rate_functions.there_and_back, run_time=0.95,
        )
        self.play(Indicate(b_ht, color=GREEN, scale_factor=1.12), Flash(b_ht.get_center(), color=GREEN), run_time=0.85)
        speak_bounce(self, cast1[0], run_time=0.5)
        self.wait(1.0)
        self.play(
            c1.animate.shift(UP * 0.5).rotate(-3.14),
            c2.animate.shift(UP * 0.5).rotate(3.14),
            rate_func=rate_functions.there_and_back, run_time=0.9,
        )
        self.wait_until(t_end("beat1_hook", 9.85))

        # ==========================================================
        # BEAT 2A: MAHAVEER FALLS FOR 1/3 TRAP
        # ==========================================================
        self.play(FadeOut(Group(head, c1, c2, b_hh, b_ht, bub1, cast1)), run_time=0.35)
        m_bust = build_character("mahaveer", radius=0.90, variant="bust").move_to(UP * 2.85 + sx)
        trap_row = VGroup(*[
            VGroup(card_box(1.78, 1.25, CORAL if t == "HT" else CYAN), te_text(t, size=31, color=CORAL if t == "HT" else TEXT, weight="BOLD"))
            for t in ["HH", "HT", "TT"]
        ]).arrange(RIGHT, buff=0.28).move_to(UP * 0.45 + sx)
        trap_tag = te_text("3 results → 1/3 కదా సార్?!", size=27, color=CORAL, weight="BOLD", max_width=6.0).move_to(DOWN * 0.62 + sx)
        bub2a = speaker_bubble(
            "Mahaveer", AMBER,
            "HH, HT, TT — 1/3 ఎందుకు కాదు సార్?",
            "Classic trap! Are all 3 equally likely?", sx,
        )
        cast2a = cast_strip("mahaveer", sx)

        safe_sfx(self, "assets/sfx/boing.wav")
        self.play(safe_fade_in(m_bust, run_time=0.4), safe_fade_in(trap_row, run_time=0.4), safe_fade_in(trap_tag, run_time=0.4), safe_fade_in(Group(bub2a, cast2a), run_time=0.35))
        self.play(trap_row[1].animate.shift(RIGHT * 0.16), rate_func=rate_functions.wiggle, run_time=0.65)
        self.wait_until(t_end("beat2_trap", 17.05))

        # ==========================================================
        # BEAT 2B: MYTHILI SPLITS HT & TH
        # ==========================================================
        self.play(FadeOut(Group(m_bust, trap_row, trap_tag, bub2a, cast2a)), run_time=0.32)
        my_bust = build_character("mythili", radius=0.90, variant="bust").move_to(UP * 2.95 + sx)
        split_tiles = VGroup(*[
            VGroup(
                card_box(1.42, 1.35, GREEN if t in ("HT", "TH") else CYAN),
                te_text(f"{t}\n25%", size=25, color=GREEN if t in ("HT", "TH") else TEXT, weight="BOLD"),
            )
            for t in ["HH", "HT", "TH", "TT"]
        ]).arrange(RIGHT, buff=0.18).move_to(UP * 0.42 + sx)
        split_tag = te_text("HT & TH వేర్వేరు! మొత్తం 4 సమాన దారులు!", size=24, color=GREEN, weight="BOLD", max_width=6.3).move_to(DOWN * 0.68 + sx)
        bub2b = speaker_bubble(
            "Mythili", "#f472b6",
            "ఆగు Mahaveer! HT & TH వేర్వేరు!",
            "4 equally likely ways → 1H+1T = 2/4 = 50%!", sx,
        )
        cast2b = cast_strip("mythili", sx)

        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(safe_fade_in(my_bust, run_time=0.4), safe_fade_in(split_tiles, run_time=0.45), safe_fade_in(split_tag, run_time=0.35), safe_fade_in(Group(bub2b, cast2b), run_time=0.35))
        self.play(Circumscribe(split_tiles[1:3], color=GREEN, buff=0.1), run_time=0.9)
        self.wait_until(t_end("beat2_split", 23.36))

        # ==========================================================
        # BEAT 3: 8-MARK DICE ARENA (6x6 GLOWING HEATMAP)
        # ==========================================================
        self.play(FadeOut(Group(my_bust, split_tiles, split_tag, bub2b, cast2b)), run_time=0.32)
        d1 = make_die(3, GREEN, 0.85).move_to(LEFT * 0.72 + UP * 4.2 + sx)
        d2 = make_die(5, AMBER, 0.85).move_to(RIGHT * 0.72 + UP * 4.2 + sx)
        d_head = te_text("2 Dice → n(S) = 6 × 6 = 36", size=28, color=CYAN, weight="BOLD", max_width=SAFE_9X16_MAX_W).move_to(UP * 3.35 + sx)

        grid = VGroup()
        sum8, dbl = VGroup(), VGroup()
        for r in range(1, 7):
            for c in range(1, 7):
                is_s8 = (r + c == 8)
                is_db = (r == c)
                sq = Square(
                    side_length=0.64,
                    fill_color=GREEN if is_s8 else (AMBER if is_db else "#0e1b31"),
                    fill_opacity=0.88 if is_s8 else (0.28 if is_db else 0.95),
                    stroke_color=GREEN if is_s8 else (AMBER if is_db else "#1e3a5f"),
                    stroke_width=2,
                )
                sq.move_to(RIGHT * ((c - 3.5) * 0.70) + UP * ((3.5 - r) * 0.70 + 1.05) + sx)
                lbl = te_text(f"{r},{c}", size=13, color=BG if is_s8 else TEXT, weight="BOLD" if is_s8 else "NORMAL").move_to(sq)
                cell = VGroup(sq, lbl)
                grid.add(cell)
                if is_s8:
                    sum8.add(cell)
                if is_db:
                    dbl.add(cell)

        bub3 = speaker_bubble(
            "Mythili", "#f472b6",
            "Sum = 8 → 5/36  |  Doublet → 6/36 = 1/6",
            "Spot the glowing diagonal — zero rote!", sx,
        )
        cast3 = cast_strip("mythili", sx)

        safe_sfx(self, "assets/sfx/pop.wav")
        self.play(safe_fade_in(d1, run_time=0.35), safe_fade_in(d2, run_time=0.35), safe_fade_in(d_head, run_time=0.35), safe_fade_in(Group(bub3, cast3), run_time=0.3))
        self.play(safe_fade_in(grid, run_time=0.75))
        self.play(Circumscribe(sum8, color=AMBER, buff=0.05), run_time=1.0)
        self.play(Circumscribe(dbl, color=CYAN, buff=0.05), run_time=0.9)
        self.wait_until(t_end("beat3_dice", 32.09))

        # ==========================================================
        # BEAT 4: ACTIVE-RECALL PAUSE (FACE CARDS TRAP - Adi)
        # ==========================================================
        self.play(FadeOut(Group(d1, d2, d_head, grid, bub3, cast3)), run_time=0.32)
        q_txt = te_text(
            "PAUSE & CALL IT!\n52 Cards లో ఎన్ని Face Cards?",
            size=31, color=AMBER, weight="BOLD", max_width=SAFE_9X16_MAX_W,
        ).move_to(UP * 3.85 + sx)
        cards = VGroup(*[
            VGroup(
                card_box(1.30, 1.72, GREEN if ch != "A♣" else CORAL),
                te_text(ch, size=31, color=GREEN if ch != "A♣" else CORAL, weight="BOLD"),
            )
            for ch in ["J♠", "Q♥", "K♦", "A♣"]
        ]).arrange(RIGHT, buff=0.22).move_to(UP * 1.85 + sx)
        ring = Circle(radius=0.55, stroke_color=AMBER, stroke_width=6).move_to(UP * 0.1 + sx)
        tnum = te_text("5", size=38, color=AMBER, weight="BOLD").move_to(ring)
        bub4 = speaker_bubble(
            "Adi", GREEN,
            "Ace కూడా Face Card ఆ? 4? 12? 16?",
            "Lock your answer before the timer ends!", sx,
        )
        cast4 = cast_strip("adi", sx)

        self.play(safe_fade_in(q_txt, run_time=0.35), safe_fade_in(cards, run_time=0.4), safe_fade_in(VGroup(ring, tnum), run_time=0.3), safe_fade_in(Group(bub4, cast4), run_time=0.3))
        for n in ["4", "3", "2", "1"]:
            safe_sfx(self, "assets/sfx/tick.wav")
            self.wait(0.85)
            self.play(Transform(tnum, te_text(n, size=38, color=AMBER, weight="BOLD").move_to(ring)), run_time=0.15)
        self.wait_until(t_start("beat4_ans", 39.25))

        ans = VGroup(
            card_box(6.1, 1.15, GREEN),
            te_text("✅ 12 మాత్రమే! (J, Q, K × 4) • Ace NO!", size=24, color=GREEN, weight="BOLD", max_width=5.7),
        ).move_to(UP * 0.1 + sx)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(FadeOut(VGroup(ring, tnum)), safe_fade_in(ans, run_time=0.35), Circumscribe(cards[3], color=CORAL, buff=0.06))
        self.wait_until(t_end("beat4_ans", 42.80))

        # ==========================================================
        # BEAT 5: GOLDEN FORMULA & 1.2 TRAP (Rama)
        # ==========================================================
        self.play(FadeOut(Group(q_txt, cards, ans, bub4, cast4)), run_time=0.32)
        r_bust = build_character("rama", radius=0.84, variant="bust").move_to(UP * 3.3 + sx)
        rule = VGroup(card_box(5.9, 1.2, CYAN), te_text("P(E) = n(E) / n(S)", size=34, color=TEXT, weight="BOLD")).move_to(UP * 1.18 + sx)
        bar = Line(LEFT * 2.5 + UP * 0.15 + sx, RIGHT * 2.5 + UP * 0.15 + sx, color=GREEN, stroke_width=10)
        b_lbl = te_text("0  ──────  0.5  ──────  1", size=23, color=AMBER, weight="BOLD", max_width=6.0).next_to(bar, DOWN, buff=0.16)
        bad = te_text("1.2 ❌ IMPOSSIBLE!", size=28, color=CORAL, weight="BOLD").move_to(DOWN * 0.65 + sx)
        bub5 = speaker_bubble(
            "Rama", "#60a5fa",
            "Probability ఎప్పుడూ 0 నుండి 1 మధ్యే!",
            "Sanity check: 1.2 or −0.3 can never exist!", sx,
        )
        cast5 = cast_strip("rama", sx)

        safe_sfx(self, "assets/sfx/pop.wav")
        self.play(safe_fade_in(r_bust, run_time=0.35), safe_fade_in(rule, run_time=0.4), safe_fade_in(VGroup(bar, b_lbl), run_time=0.4), safe_fade_in(Group(bub5, cast5), run_time=0.35))
        self.wait(1.5)
        safe_sfx(self, "assets/sfx/boing.wav")
        self.play(safe_fade_in(bad, run_time=0.35))
        self.play(bad.animate.shift(RIGHT * 0.16), rate_func=rate_functions.wiggle, run_time=0.6)
        self.wait_until(t_end("beat5_rule", 52.18))

        # ==========================================================
        # BEAT 6: VALUES CLOSING & INTERACTIVE LAB BRIDGE (Vasista Sir)
        # ==========================================================
        self.play(FadeOut(Group(r_bust, rule, bar, b_lbl, bad, bub5, cast5)), run_time=0.32)
        v_bust = build_character("vasista", radius=0.86, variant="bust").move_to(UP * 3.35 + sx)
        chal = VGroup(
            card_box(6.3, 1.32, AMBER),
            te_text("Comment Challenge:\nP(win) = 0.35  →  P(not win) = ?", size=25, color=AMBER, weight="BOLD", max_width=5.8),
        ).move_to(UP * 1.15 + sx)
        close = te_text("Think, discover, and own it.\nWe are together.", size=27, color=GREEN, weight="BOLD", max_width=6.2).move_to(DOWN * 0.32 + sx)
        bub6 = speaker_bubble(
            "Vasista Sir", CYAN,
            "Comment your answer below! Free Lab Live!",
            "vr-together-lessons/probability/", sx,
        )
        cast6 = cast_strip("vasista", sx)

        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(safe_fade_in(v_bust, run_time=0.4), safe_fade_in(chal, run_time=0.4), safe_fade_in(close, run_time=0.4), safe_fade_in(Group(bub6, cast6), run_time=0.35))
        self.play(Circumscribe(chal, color=AMBER, buff=0.06), run_time=0.8)
        self.wait_until(total_dur)
