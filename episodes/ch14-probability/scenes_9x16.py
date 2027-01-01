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
    Flash,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    rate_functions,
)
from shared.theme import (
    DAY_INK,
    DAY_SUB,
    DAY_EMERALD,
    DAY_ROSE,
    DAY_BLUE,
    GLASS_CREAM,
    GLASS_SKY,
    GLASS_MINT,
    GLASS_ROSE,
    GLASS_AMBER,
    te_text,
    safe_fade_in,
    glass_box,
    make_scene_bg,
    day_pill,
    name_chip,
)
from shared.characters import safe_sfx

config.frame_width = 9.0
config.frame_height = 16.0
config.background_color = "#111a14"

EP_DIR = Path(__file__).resolve().parent
SCENES_DIR = EP_DIR.parents[1] / "assets" / "scenes" / "ch14-probability"


def load_timings():
    p = EP_DIR / "voice_timings.json"
    if p.exists():
        data = json.loads(p.read_text(encoding="utf-8"))
        return {item["id"]: item for item in data["lines"]}, float(data["total_duration"])
    return {}, 63.15


def make_die(val: int, border: str = "#065f46", pip: str = "#065f46", size: float = 0.72) -> VGroup:
    box = RoundedRectangle(
        width=size, height=size, corner_radius=0.14,
        fill_color="#fffdf5", fill_opacity=0.92,
        stroke_color=border, stroke_width=3.2,
    )
    pips_map = {
        1: [(0, 0)],
        2: [(-0.25, 0.25), (0.25, -0.25)],
        3: [(-0.25, 0.25), (0, 0), (0.25, -0.25)],
        4: [(-0.25, 0.25), (0.25, 0.25), (-0.25, -0.25), (0.25, -0.25)],
        5: [(-0.25, 0.25), (0.25, 0.25), (0, 0), (-0.25, -0.25), (0.25, -0.25)],
        6: [(-0.25, 0.28), (0.25, 0.28), (-0.25, 0), (0.25, 0), (-0.25, -0.28), (0.25, -0.28)],
    }
    dots = VGroup(*[Dot(point=[x * size, y * size, 0], radius=0.075 * size, color=pip) for x, y in pips_map[val]])
    return VGroup(box, dots)


def frosted_dialogue(speaker: str, chip_col: str, te_line: str, en_line: str, fill: str = GLASS_CREAM, y_pos: float = -5.25) -> Group:
    box = glass_box(7.95, 2.25, fill=fill, fill_alpha=0.70, border="#ffffff", border_alpha=0.92).move_to(UP * y_pos)
    chip = name_chip(speaker, color=chip_col).move_to(box.get_top() + LEFT * 2.35)
    te = te_text(te_line, size=25, color=DAY_INK, weight="BOLD", max_width=7.3).move_to(box.get_center() + UP * 0.17)
    en = te_text(en_line, size=19, color=DAY_EMERALD, weight="BOLD", max_width=7.3).move_to(box.get_bottom() + UP * 0.36)
    return Group(box, chip, te, en)


class ProbabilityActive9x16(Scene):
    """Locked-world golden-hour banyan cricket park edition (63.15s voice-synced)."""

    def wait_until(self, target_sec: float):
        rem = target_sec - self.time
        if rem > 0.02:
            self.wait(rem)

    def push_in_until(self, bg_mob, target_sec: float, scale_factor: float = 1.04):
        rem = target_sec - self.time
        if rem > 0.15:
            self.play(bg_mob.animate.scale(scale_factor), run_time=rem, rate_func=rate_functions.linear)
        elif rem > 0.02:
            self.wait(rem)

    def construct(self):
        lines, total_dur = load_timings()

        def t_start(key: str, fallback: float) -> float:
            return float(lines[key]["actual_start"]) if key in lines else fallback

        def t_end(key: str, fallback: float) -> float:
            return float(lines[key]["actual_end"]) if key in lines else fallback

        pill = day_pill("V R TOGETHER • CH 14 PROBABILITY").move_to(UP * 6.55)

        # ====================================================================
        # BEAT 1A (0.0 -> 4.8s): VASISTA CENTER — HOOK QUESTION
        # ====================================================================
        bg1 = make_scene_bg(SCENES_DIR / "vasista_center.jpg")
        d1_box = frosted_dialogue(
            "Vasista Sir", "#0f2b4c",
            "క్రికెట్ టాస్ లో 2 Coins ఎగరేస్తే —\nHH కి, 1H+1T కి ఒకే chance ఆ?",
            "Same chance? NO — watch carefully!",
            fill=GLASS_CREAM, y_pos=-4.9,
        )
        self.add(bg1, pill, d1_box)
        safe_sfx(self, "assets/sfx/coin.wav")
        self.push_in_until(bg1, 4.5, 1.045)

        # ====================================================================
        # BEAT 1B (4.8 -> 9.85s): VASISTA LEFT EXPLAINING — 2 COINS CARD
        # ====================================================================
        bg1b = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        sky1 = glass_box(5.95, 2.95, fill=GLASS_SKY, fill_alpha=0.70).move_to(UP * 3.55 + RIGHT * 1.05)
        s1_h = te_text("2 Coins → 4 సమాన దారులు", size=24, color="#0f2b4c", weight="BOLD", max_width=5.45).move_to(sky1.get_top() + DOWN * 0.48)
        c_h = VGroup(Circle(radius=0.44, fill_color="#f59e0b", fill_opacity=0.96, stroke_color="#fff7db", stroke_width=3), te_text("H", size=28, color="#102033", weight="BOLD"))
        c_t = VGroup(Circle(radius=0.44, fill_color="#0284c7", fill_opacity=0.96, stroke_color="#e0f2fe", stroke_width=3), te_text("T", size=28, color="#ffffff", weight="BOLD"))
        coins = VGroup(c_h, te_text("+", size=28, color=DAY_INK, weight="BOLD"), c_t).arrange(RIGHT, buff=0.25).move_to(sky1.get_center() + UP * 0.08)
        s1_hh = te_text("HH = 1/4 (25%)", size=23, color=DAY_ROSE, weight="BOLD").move_to(sky1.get_bottom() + UP * 0.82)
        s1_ht = te_text("1H + 1T = 2/4 (50%!)", size=24, color=DAY_EMERALD, weight="BOLD").move_to(sky1.get_bottom() + UP * 0.36)
        d1b = frosted_dialogue(
            "Vasista Sir", "#0f2b4c",
            "కాదు బాబా! ఒక దానికి DOUBLE chance!",
            "1 Head & 1 Tail happens TWICE as often!",
            fill=GLASS_MINT, y_pos=-5.35,
        )
        self.play(FadeOut(d1_box), safe_fade_in(bg1b, shift_dir=RIGHT * 0.0, run_time=0.4), run_time=0.4)
        self.add(pill)
        self.play(safe_fade_in(Group(sky1, s1_h, coins, s1_hh, s1_ht), shift_dir=LEFT * 0.25, run_time=0.45), safe_fade_in(d1b, run_time=0.4))
        self.play(c_h.animate.shift(UP * 0.32), c_t.animate.shift(UP * 0.32), rate_func=rate_functions.there_and_back, run_time=0.65)
        self.play(Circumscribe(s1_ht, color=DAY_EMERALD, buff=0.07), Flash(s1_ht.get_center(), color="#34d399"), run_time=0.8)
        self.push_in_until(bg1b, t_end("beat1_hook", 9.85), 1.035)

        # ====================================================================
        # BEAT 2A (9.97 -> 17.05s): MAHAVEER LEFT — 1/3 TRAP
        # ====================================================================
        bg2a = make_scene_bg(SCENES_DIR / "mahaveer_left.jpg")
        trap_card = glass_box(6.1, 2.75, fill=GLASS_AMBER, fill_alpha=0.70).move_to(UP * 3.55 + RIGHT * 0.95)
        t_head = te_text("Mahaveer's Guess: 3 Results?", size=23, color="#92400e", weight="BOLD", max_width=5.6).move_to(trap_card.get_top() + DOWN * 0.48)
        t_row = VGroup(*[
            VGroup(
                glass_box(1.55, 1.05, fill=GLASS_ROSE if x == "HT" else "#ffffff", fill_alpha=0.88, border=DAY_ROSE if x == "HT" else "#94a3b8", stroke_width=2.6, corner_radius=0.2),
                te_text(x, size=29, color=DAY_ROSE if x == "HT" else DAY_INK, weight="BOLD"),
            )
            for x in ["HH", "HT", "TT"]
        ]).arrange(RIGHT, buff=0.25).move_to(trap_card.get_center() + DOWN * 0.05)
        t_q = te_text("మరి 1/3 ఎందుకు కాదు సార్?!", size=24, color=DAY_ROSE, weight="BOLD", max_width=5.5).move_to(trap_card.get_bottom() + UP * 0.42)
        d2a = frosted_dialogue(
            "Mahaveer", "#92400e",
            "సార్! 3 results ఏ కదా — HH, HT, TT!",
            "Great question — almost everyone falls for this!",
            fill=GLASS_AMBER, y_pos=-5.35,
        )

        safe_sfx(self, "assets/sfx/boing.wav")
        self.remove(bg1b, sky1, s1_h, coins, s1_hh, s1_ht, d1b, pill)
        self.add(bg2a, pill)
        self.play(safe_fade_in(Group(trap_card, t_head, t_row, t_q), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d2a, run_time=0.4))
        self.play(t_row[1].animate.shift(RIGHT * 0.14), rate_func=rate_functions.wiggle, run_time=0.65)
        self.push_in_until(bg2a, t_end("beat2_trap", 17.05), 1.038)

        # ====================================================================
        # BEAT 2B (17.17 -> 23.36s): TWO-CHARACTER DEBATE (MAHAVEER + MYTHILI)
        # ====================================================================
        bg2b = make_scene_bg(SCENES_DIR / "debate_pair.jpg")
        sp_box = glass_box(7.75, 2.95, fill=GLASS_MINT, fill_alpha=0.72).move_to(UP * 3.75)
        sp_h = te_text("HT & TH వేర్వేరు! మొత్తం 4 సమాన దారులు!", size=25, color="#065f46", weight="BOLD", max_width=7.1).move_to(sp_box.get_top() + DOWN * 0.5)
        sp_tiles = VGroup(*[
            VGroup(
                glass_box(1.55, 1.35, fill="#d1fae5" if x in ("HT", "TH") else "#ffffff", fill_alpha=0.92, border=DAY_EMERALD if x in ("HT", "TH") else "#94a3b8", stroke_width=2.8, corner_radius=0.2),
                te_text(f"{x}\n25%", size=25, color=DAY_EMERALD if x in ("HT", "TH") else DAY_INK, weight="BOLD"),
            )
            for x in ["HH", "HT", "TH", "TT"]
        ]).arrange(RIGHT, buff=0.22).move_to(sp_box.get_center() + DOWN * 0.22)
        d2b = frosted_dialogue(
            "Mythili", "#9d174d",
            "ఆగు Mahaveer! Coin 1 & Coin 2 వేర్వేరు!",
            "HT + TH = 2 of 4 equal ways = 50%!",
            fill=GLASS_ROSE, y_pos=-5.45,
        )

        safe_sfx(self, "assets/sfx/ding.wav")
        self.remove(bg2a, pill, trap_card, t_head, t_row, t_q, d2a)
        self.add(bg2b, pill)
        self.play(safe_fade_in(Group(sp_box, sp_h, sp_tiles), shift_dir=UP * 0.2, run_time=0.45), safe_fade_in(d2b, run_time=0.4))
        self.play(Circumscribe(sp_tiles[1:3], color=DAY_EMERALD, buff=0.08), run_time=0.95)
        self.push_in_until(bg2b, t_end("beat2_split", 23.36), 1.035)

        # ====================================================================
        # BEAT 3 (23.48 -> 32.09s): MYTHILI RIGHT — 8-MARK 6x6 DICE ARENA
        # ====================================================================
        bg3 = make_scene_bg(SCENES_DIR / "mythili_right.jpg")
        dice_card = glass_box(5.35, 6.05, fill=GLASS_SKY, fill_alpha=0.72).move_to(UP * 3.05 + LEFT * 1.35)
        d1 = make_die(3, DAY_EMERALD, DAY_EMERALD, 0.68).move_to(dice_card.get_top() + DOWN * 0.58 + LEFT * 0.62)
        d2 = make_die(5, "#b45309", "#b45309", 0.68).move_to(dice_card.get_top() + DOWN * 0.58 + RIGHT * 0.62)
        d_title = te_text("2 Dice → n(S) = 36", size=23, color="#0f2b4c", weight="BOLD", max_width=4.8).move_to(dice_card.get_top() + DOWN * 1.24)

        grid = VGroup()
        sum8, dbl = VGroup(), VGroup()
        for r in range(1, 7):
            for c in range(1, 7):
                is_s8 = (r + c == 8)
                is_db = (r == c)
                sq = Square(
                    side_length=0.58,
                    fill_color="#059669" if is_s8 else ("#fef3c7" if is_db else "#ffffff"),
                    fill_opacity=0.94 if is_s8 else (0.90 if is_db else 0.72),
                    stroke_color="#065f46" if is_s8 else ("#b45309" if is_db else "#94a3b8"),
                    stroke_width=2.0,
                )
                sq.move_to(dice_card.get_center() + DOWN * 0.54 + RIGHT * ((c - 3.5) * 0.64) + UP * ((3.5 - r) * 0.64))
                lbl = te_text(f"{r},{c}", size=13, color="#ffffff" if is_s8 else DAY_INK, weight="BOLD" if (is_s8 or is_db) else "NORMAL").move_to(sq)
                cell = VGroup(sq, lbl)
                grid.add(cell)
                if is_s8:
                    sum8.add(cell)
                if is_db:
                    dbl.add(cell)

        d_leg = te_text("Sum 8: 5/36  |  Doublet: 1/6", size=20, color=DAY_EMERALD, weight="BOLD", max_width=4.85).move_to(dice_card.get_bottom() + UP * 0.34)
        d3 = frosted_dialogue(
            "Mythili", "#9d174d",
            "Sum = 8 → 5/36 • Doublet → 6/36 = 1/6!",
            "Spot the diagonal pattern — zero rote!",
            fill=GLASS_ROSE, y_pos=-5.4,
        )

        safe_sfx(self, "assets/sfx/pop.wav")
        self.remove(bg2b, pill, sp_box, sp_h, sp_tiles, d2b)
        self.add(bg3, pill)
        self.play(safe_fade_in(Group(dice_card, d1, d2, d_title, d_leg), run_time=0.45), safe_fade_in(d3, run_time=0.4))
        self.play(safe_fade_in(grid, run_time=0.75))
        self.play(Circumscribe(sum8, color=DAY_EMERALD, buff=0.05), run_time=0.95)
        self.play(Circumscribe(dbl, color="#b45309", buff=0.05), run_time=0.85)
        self.push_in_until(bg3, t_end("beat3_dice", 32.09), 1.035)

        # ====================================================================
        # BEAT 4 (32.21 -> 42.80s): ADI LEFT — 52 CARDS ACTIVE-RECALL PAUSE
        # ====================================================================
        bg4 = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        q_card = glass_box(6.2, 3.85, fill=GLASS_MINT, fill_alpha=0.72).move_to(UP * 3.85 + RIGHT * 0.75)
        q_head = te_text("PAUSE & CALL IT!\n52 Cards లో ఎన్ని Face Cards?", size=25, color="#065f46", weight="BOLD", max_width=5.6).move_to(q_card.get_top() + DOWN * 0.68)
        cards = VGroup(*[
            VGroup(
                glass_box(1.12, 1.42, fill="#ffffff", fill_alpha=0.95, border=DAY_EMERALD if ch != "A♣" else DAY_ROSE, stroke_width=2.8, corner_radius=0.18),
                te_text(ch, size=27, color=DAY_INK if ch in ("J♠", "A♣") else DAY_ROSE, weight="BOLD"),
            )
            for ch in ["J♠", "Q♥", "K♦", "A♣"]
        ]).arrange(RIGHT, buff=0.18).move_to(q_card.get_center() + DOWN * 0.08)
        ring = Circle(radius=0.45, fill_color="#fef3c7", fill_opacity=0.92, stroke_color="#b45309", stroke_width=5).move_to(q_card.get_bottom() + UP * 0.62)
        tnum = te_text("5", size=32, color="#92400e", weight="BOLD").move_to(ring)
        d4 = frosted_dialogue(
            "Adi", "#065f46",
            "Ace కూడా Face Card ఆ? 4? 12? 16?",
            "Pick your answer before the timer hits 0!",
            fill=GLASS_MINT, y_pos=-5.4,
        )

        self.remove(bg3, pill, dice_card, d1, d2, d_title, grid, d_leg, d3)
        self.add(bg4, pill)
        self.play(safe_fade_in(Group(q_card, q_head, cards, ring, tnum), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d4, run_time=0.4))
        for n in ["4", "3", "2", "1"]:
            safe_sfx(self, "assets/sfx/tick.wav")
            self.wait(0.85)
            self.play(Transform(tnum, te_text(n, size=32, color="#92400e", weight="BOLD").move_to(ring)), run_time=0.15)
        self.wait_until(t_start("beat4_ans", 39.25))

        ans_badge = VGroup(
            glass_box(5.55, 0.86, fill="#d1fae5", fill_alpha=0.96, border=DAY_EMERALD, stroke_width=2.8, corner_radius=0.22),
            te_text("✓ 12 మాత్రమే! (J,Q,K × 4) • Ace NO!", size=21, color=DAY_EMERALD, weight="BOLD", max_width=5.15),
        ).move_to(q_card.get_bottom() + UP * 0.60)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(FadeOut(VGroup(ring, tnum)), safe_fade_in(ans_badge, run_time=0.35), Circumscribe(cards[3], color=DAY_ROSE, buff=0.07))
        self.push_in_until(bg4, t_end("beat4_ans", 42.80), 1.032)

        # ====================================================================
        # BEAT 5 (42.92 -> 52.18s): RAMA RIGHT — GOLDEN FORMULA & 1.2 TRAP
        # ====================================================================
        bg5 = make_scene_bg(SCENES_DIR / "rama_right.jpg")
        r_card = glass_box(6.15, 3.70, fill=GLASS_SKY, fill_alpha=0.72).move_to(UP * 3.85 + LEFT * 0.75)
        r_eq = te_text("P(E) = n(E) / n(S)", size=34, color=DAY_BLUE, weight="BOLD", max_width=5.5).move_to(r_card.get_top() + DOWN * 0.72)
        bar = Line(r_card.get_center() + LEFT * 2.2 + DOWN * 0.02, r_card.get_center() + RIGHT * 2.2 + DOWN * 0.02, color=DAY_EMERALD, stroke_width=10)
        b_lbl = te_text("0  ──────  0.5  ──────  1", size=22, color=DAY_INK, weight="BOLD", max_width=5.2).next_to(bar, DOWN, buff=0.20)
        bad = VGroup(
            glass_box(4.85, 0.84, fill="#ffe4e6", fill_alpha=0.96, border=DAY_ROSE, stroke_width=2.6, corner_radius=0.22),
            te_text("✗  1.2  NOT POSSIBLE!", size=23, color=DAY_ROSE, weight="BOLD"),
        ).move_to(r_card.get_bottom() + UP * 0.62)
        d5 = frosted_dialogue(
            "Rama", "#1e40af",
            "Probability ఎప్పుడూ 0 నుండి 1 మధ్యే!",
            "Sanity check: 1.2 or −0.3 can never exist!",
            fill=GLASS_SKY, y_pos=-5.4,
        )

        safe_sfx(self, "assets/sfx/pop.wav")
        self.remove(bg4, pill, q_card, q_head, cards, ans_badge, d4)
        self.add(bg5, pill)
        self.play(safe_fade_in(Group(r_card, r_eq, bar, b_lbl), shift_dir=RIGHT * 0.2, run_time=0.45), safe_fade_in(d5, run_time=0.4))
        self.wait(1.6)
        safe_sfx(self, "assets/sfx/boing.wav")
        self.play(safe_fade_in(bad, run_time=0.35))
        self.play(bad.animate.shift(RIGHT * 0.14), rate_func=rate_functions.wiggle, run_time=0.6)
        self.push_in_until(bg5, t_end("beat5_rule", 52.18), 1.036)

        # ====================================================================
        # BEAT 6 (52.30 -> 63.15s): ALL-5 GROUP FINALE!
        # ====================================================================
        bg6 = make_scene_bg(SCENES_DIR / "group_all5.jpg")
        chal_card = glass_box(7.85, 2.25, fill=GLASS_CREAM, fill_alpha=0.72).move_to(UP * 4.55)
        c_head = te_text("Comment Challenge!", size=22, color="#92400e", weight="BOLD").move_to(chal_card.get_top() + DOWN * 0.42)
        c_q = te_text("P(win) = 0.35  →  P(not win) = ?", size=27, color=DAY_INK, weight="BOLD", max_width=7.1).move_to(chal_card.get_center() + DOWN * 0.02)
        c_link = te_text("Try Free Phone Lab: vr-together-lessons/probability/", size=18, color=DAY_BLUE, weight="BOLD", max_width=7.2).move_to(chal_card.get_bottom() + UP * 0.36)

        d6 = frosted_dialogue(
            "V R TOGETHER", "#0f2b4c",
            "Think, discover, and own it.",
            "We are together.  •  @VRTOGETHER-VRSS",
            fill=GLASS_MINT, y_pos=-5.45,
        )

        safe_sfx(self, "assets/sfx/ding.wav")
        self.remove(bg5, pill, r_card, r_eq, bar, b_lbl, bad, d5)
        self.add(bg6, pill)
        self.play(safe_fade_in(Group(chal_card, c_head, c_q, c_link), shift_dir=DOWN * 0.2, run_time=0.5), safe_fade_in(d6, run_time=0.45))
        self.play(Circumscribe(c_q, color="#b45309", buff=0.08), run_time=0.9)
        self.push_in_until(bg6, total_dur, 1.045)
