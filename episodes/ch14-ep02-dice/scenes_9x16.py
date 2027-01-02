import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from manim import (
    config,
    VGroup,
    Group,
    Circle,
    Square,
    FadeOut,
    Transform,
    Circumscribe,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    rate_functions,
)
from shared.theme import (
    DAY_INK,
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
)
from shared.characters import safe_sfx
from shared.episode_ui import EpisodeScene, frosted_dialogue, outcome_chip, make_die, info_row

config.frame_width = 9.0
config.frame_height = 16.0
config.background_color = "#111a14"

EP_DIR = Path(__file__).resolve().parent
SCENES_DIR = EP_DIR.parents[1] / "assets" / "scenes" / "ch14-probability"


def build_grid(center, mode: str = "all"):
    grid, hi = VGroup(), VGroup()
    for r in range(1, 7):
        for c in range(1, 7):
            if mode == "sum8":
                hit = (r + c == 8)
                col, stroke = "#059669", "#065f46"
            elif mode == "dbl":
                hit = (r == c)
                col, stroke = "#d97706", "#92400e"
            elif mode == "gt10":
                hit = (r + c > 10)
                col, stroke = "#be123c", "#881337"
            elif mode == "eq10":
                hit = (r + c == 10)
                col, stroke = "#d97706", "#92400e"
            elif mode == "le4":
                hit = (r + c <= 4)
                col, stroke = "#1d4ed8", "#1e3a8a"
            else:
                hit = False
                col, stroke = "#059669", "#94a3b8"
            sq = Square(
                side_length=0.58,
                fill_color=col if hit else "#ffffff",
                fill_opacity=0.94 if hit else 0.78,
                stroke_color=stroke if hit else "#94a3b8",
                stroke_width=2.0,
            ).move_to(center + RIGHT * ((c - 3.5) * 0.64) + UP * ((3.5 - r) * 0.64))
            lbl = te_text(f"{r},{c}", size=13, color="#ffffff" if hit else DAY_INK, weight="BOLD" if hit else "NORMAL").move_to(sq)
            cell = VGroup(sq, lbl)
            grid.add(cell)
            if hit:
                hi.add(cell)
    return grid, hi


class DiceMastery9x16(EpisodeScene):
    def construct(self):
        lines, total_dur = self.load_ep_timings(EP_DIR)
        ts = lambda k: float(lines[k]["actual_start"])
        te = lambda k: float(lines[k]["actual_end"])
        pill = day_pill("V R TOGETHER • CH 14 • EP 02 DICE").move_to(UP * 6.55)

        # 01 INTRO (Vasista Center)
        bg = make_scene_bg(SCENES_DIR / "vasista_center.jpg")
        hero = glass_box(7.4, 1.9, fill=GLASS_SKY, fill_alpha=0.74).move_to(UP * 4.85)
        ht = te_text("DICE MASTERY\n1 Die  •  2 Dice (36)  •  8-Mark Steps", size=29, color="#0f2b4c", weight="BOLD", max_width=6.8).move_to(hero)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "పాచికల 1 mark నుండి 8 marks వరకు నేర్చుకుందాం!", "Clear 6×6 pattern — zero confusion!", GLASS_CREAM, -5.25)
        self.add(bg, pill, hero, ht, d)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.wait_until(te("d01_intro"))

        # 02 ONE DIE (Vasista Explain)
        self.remove(bg, pill, hero, ht, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.2, 4.35, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.55 + RIGHT * 0.85)
        h2 = te_text("1 Die  →  S = {1, 2, 3, 4, 5, 6}", size=23, color="#0f2b4c", weight="BOLD", max_width=5.6).move_to(card.get_top() + DOWN * 0.5)
        dice_row = VGroup(*[make_die(i, DAY_BLUE if i % 2 == 0 else DAY_EMERALD, DAY_BLUE if i % 2 == 0 else DAY_EMERALD, 0.72) for i in range(1, 7)]).arrange(RIGHT, buff=0.14).move_to(card.get_center() + UP * 0.45)
        rows2 = VGroup(
            info_row("Even {2,4,6} = 3/6 = 1/2", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.45, 0.78, 21),
            info_row("Multiple of 3 {3,6} = 2/6 = 1/3", DAY_BLUE, "#ffffff", DAY_BLUE, 5.45, 0.78, 21),
        ).arrange(DOWN, buff=0.18).move_to(card.get_bottom() + UP * 1.05)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "1 Die లో మొత్తం n(S) = 6 సమాన ఫలితాలు!", "Always simplify to the lowest fraction!", GLASS_MINT)
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h2, dice_row, rows2), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("d02_one_die"))

        # 03 PRIME TRAP (Mahaveer Left)
        self.remove(bg, pill, card, h2, dice_row, rows2, d)
        bg = make_scene_bg(SCENES_DIR / "mahaveer_left.jpg")
        card = glass_box(6.15, 3.05, fill=GLASS_AMBER, fill_alpha=0.76).move_to(UP * 3.7 + RIGHT * 0.85)
        h3 = te_text("Prime Number లో 1 కూడా ఉందా?", size=25, color="#92400e", weight="BOLD", max_width=5.6).move_to(card.get_top() + DOWN * 0.56)
        r3 = VGroup(outcome_chip("1 ?", True, DAY_ROSE, 1.35), outcome_chip("2", False, DAY_EMERALD, 1.0), outcome_chip("3", False, DAY_EMERALD, 1.0), outcome_chip("5", False, DAY_EMERALD, 1.0)).arrange(RIGHT, buff=0.16).move_to(card.get_center() + DOWN * 0.15)
        d = frosted_dialogue("Mahaveer", "#92400e", "సార్, Prime లో 1 ని కలపాలా? 4/6 ఆ?", "Super common AP SSC 1-mark trap!", GLASS_AMBER)
        safe_sfx(self, "assets/sfx/boing.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h3, r3), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(r3[0].animate.shift(RIGHT * 0.14), rate_func=rate_functions.wiggle, run_time=0.6)
        self.wait_until(te("d03_prime_trap"))

        # 04 PRIME FIX (Debate Pair)
        self.remove(bg, pill, card, h3, r3, d)
        bg = make_scene_bg(SCENES_DIR / "debate_pair.jpg")
        card = glass_box(7.85, 3.45, fill=GLASS_MINT, fill_alpha=0.76).move_to(UP * 3.65)
        h4 = te_text("1 is NEITHER Prime NOR Composite!", size=25, color=DAY_ROSE, weight="BOLD", max_width=7.2).move_to(card.get_top() + DOWN * 0.52)
        rows4 = VGroup(
            info_row("✓ Prime {2, 3, 5}  =  3/6  =  1/2", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 6.8, 0.85, 22),
            info_row("Composite {4, 6}  =  2/6  =  1/3", DAY_BLUE, "#ffffff", DAY_BLUE, 6.8, 0.85, 22),
        ).arrange(DOWN, buff=0.2).move_to(card.get_center() + DOWN * 0.32)
        d = frosted_dialogue("Mythili", "#9d174d", "ఆగు Mahaveer! 1 ప్రైమ్ కాదు, కంపోజిట్ కాదు!", "Count only {2, 3, 5} for Prime → 1/2!", GLASS_ROSE)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h4, rows4), shift_dir=UP * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(rows4[0], color=DAY_EMERALD, buff=0.05), run_time=0.8)
        self.wait_until(te("d04_prime_fix"))

        # 05 TWO DICE 6x6 GRID (Adi Left)
        self.remove(bg, pill, card, h4, rows4, d)
        bg = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        card = glass_box(5.35, 5.55, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.15 + RIGHT * 1.15)
        h5 = te_text("2 Dice → 6 × 6 = 36", size=24, color="#0f2b4c", weight="BOLD").move_to(card.get_top() + DOWN * 0.48)
        grid5, _ = build_grid(card.get_center() + DOWN * 0.25, "all")
        leg5 = te_text("n(S) = 36 equally likely pairs!", size=19, color=DAY_EMERALD, weight="BOLD").move_to(card.get_bottom() + UP * 0.32)
        d = frosted_dialogue("Adi", "#065f46", "6 × 6 = 36 జట్లు — ఇదే Magic Grid!", "Draw this grid first in every 8-mark problem!", GLASS_MINT)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h5, grid5, leg5), run_time=0.55), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("d05_two_dice"))

        # 06 SUM=8 & DOUBLET (Mythili Right)
        self.remove(bg, pill, card, h5, grid5, leg5, d)
        bg = make_scene_bg(SCENES_DIR / "mythili_right.jpg")
        card = glass_box(5.35, 5.65, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.15 + LEFT * 1.25)
        h6 = te_text("8-Mark Part (i) & (ii)", size=22, color="#0f2b4c", weight="BOLD").move_to(card.get_top() + DOWN * 0.45)
        g_s8, hi_s8 = build_grid(card.get_center() + DOWN * 0.18, "sum8")
        leg6 = te_text("Sum = 8 → 5/36  (5 diagonal pairs!)", size=19, color=DAY_EMERALD, weight="BOLD", max_width=4.85).move_to(card.get_bottom() + UP * 0.34)
        d = frosted_dialogue("Mythili", "#9d174d", "Sum = 8 → 5/36  •  Doublet → 6/36 = 1/6!", "Doublets run along the main diagonal!", GLASS_ROSE)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h6, g_s8, leg6), run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(hi_s8, color=DAY_EMERALD, buff=0.05), run_time=0.85)
        self.wait(1.8)
        g_dbl, hi_dbl = build_grid(card.get_center() + DOWN * 0.18, "dbl")
        leg6b = te_text("Doublet → 6/36 = 1/6  (1,1 to 6,6!)", size=19, color="#92400e", weight="BOLD", max_width=4.85).move_to(card.get_bottom() + UP * 0.34)
        self.play(Transform(g_s8, g_dbl), Transform(leg6, leg6b), run_time=0.5)
        self.play(Circumscribe(hi_dbl, color="#b45309", buff=0.05), run_time=0.85)
        self.wait_until(te("d06_sum8_dbl"))

        # 07 SUM > 10 vs SUM >= 10 TRAP (Vasista Explain)
        self.remove(bg, pill, card, h6, g_s8, leg6, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.25, 4.35, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 3.55 + RIGHT * 0.85)
        h7 = te_text("8-Mark Part (iii) • Trap Alert!", size=23, color=DAY_ROSE, weight="BOLD").move_to(card.get_top() + DOWN * 0.5)
        b_gt = VGroup(glass_box(5.65, 1.32, fill="#ffe4e6", fill_alpha=0.95, border=DAY_ROSE, stroke_width=2.6, corner_radius=0.2),
                      te_text("Sum > 10  (10 తీసుకోకూడదు!)\n{(5,6), (6,5), (6,6)} = 3/36 = 1/12", size=20, color=DAY_ROSE, weight="BOLD", max_width=5.25)).move_to(card.get_center() + UP * 0.5)
        b_ge = VGroup(glass_box(5.65, 1.32, fill="#d1fae5", fill_alpha=0.95, border=DAY_EMERALD, stroke_width=2.6, corner_radius=0.2),
                      te_text("Sum ≥ 10  (10 కూడా కలపాలి!)\nAdd (4,6),(5,5),(6,4) → 6/36 = 1/6", size=20, color=DAY_EMERALD, weight="BOLD", max_width=5.25)).move_to(card.get_center() + DOWN * 1.15)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "> అంటే 10 వద్దు • ≥ అంటే 10 కూడా కావాలి!", "Read that single word carefully for full marks!", GLASS_CREAM)
        safe_sfx(self, "assets/sfx/boing.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h7, b_gt, b_ge), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(b_gt, color=DAY_ROSE, buff=0.05), run_time=0.8)
        self.wait_until(te("d07_gt10_trap"))

        # 08 SUM IS PRIME & NO 6 (Rama Right)
        self.remove(bg, pill, card, h7, b_gt, b_ge, d)
        bg = make_scene_bg(SCENES_DIR / "rama_right.jpg")
        card = glass_box(6.15, 4.15, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.65 + LEFT * 0.78)
        h8 = te_text("2 Bonus Board Questions!", size=25, color="#1e40af", weight="BOLD").move_to(card.get_top() + DOWN * 0.55)
        rows8 = VGroup(
            info_row("Sum is Prime (2,3,5,7,11)\n= 15/36  =  5/12", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.5, 1.25, 21),
            info_row("No 6 appears on either die\n= 5 × 5 / 36  =  25/36", DAY_BLUE, "#ffffff", DAY_BLUE, 5.5, 1.25, 21),
        ).arrange(DOWN, buff=0.25).move_to(card.get_center() + DOWN * 0.32)
        d = frosted_dialogue("Rama", "#1e40af", "Sum Prime = 5/12  •  No 6 = 25/36!", "So at least one 6 = 1 − 25/36 = 11/36!", GLASS_SKY)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h8, rows8), shift_dir=RIGHT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("d08_prime_no6"))

        # 09 QUICK CHECK (Adi Left)
        self.remove(bg, pill, card, h8, rows8, d)
        bg = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        card = glass_box(6.2, 3.95, fill=GLASS_AMBER, fill_alpha=0.76).move_to(UP * 3.8 + RIGHT * 0.78)
        qh = te_text("మీ వంతు!\n2 Dice లో Sum ≤ 4 రావడానికి P(E)?", size=24, color="#92400e", weight="BOLD", max_width=5.6).move_to(card.get_top() + DOWN * 0.7)
        opts = VGroup(*[outcome_chip(x, False, DAY_INK, 1.38, 0.72, 22) for x in ["3/36", "1/6", "5/36"]]).arrange(RIGHT, buff=0.22).move_to(card.get_center() + DOWN * 0.02)
        ring = Circle(radius=0.46, fill_color="#fef3c7", fill_opacity=0.95, stroke_color="#b45309", stroke_width=5).move_to(card.get_bottom() + UP * 0.65)
        tnum = te_text("3", size=34, color="#92400e", weight="BOLD").move_to(ring)
        d = frosted_dialogue("Adi", "#065f46", "Sum 2, 3, లేదా 4 వచ్చే జట్లు లెక్కపెట్టండి!", "Count them before the timer ends!", GLASS_MINT)
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, qh, opts, ring, tnum), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("d09_quiz") + 0.3)
        for n in ["2", "1"]:
            safe_sfx(self, "assets/sfx/tick.wav")
            self.wait(0.9)
            self.play(Transform(tnum, te_text(n, size=34, color="#92400e", weight="BOLD").move_to(ring)), run_time=0.15)
        self.wait_until(ts("d09_ans"))
        ans = VGroup(glass_box(5.65, 0.92, fill="#d1fae5", fill_alpha=0.96, border=DAY_EMERALD, stroke_width=2.8, corner_radius=0.22),
                     te_text("✓ 6 pairs / 36  =  1/6!", size=23, color=DAY_EMERALD, weight="BOLD")).move_to(card.get_bottom() + UP * 0.65)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(FadeOut(VGroup(ring, tnum)), safe_fade_in(ans, run_time=0.35), Circumscribe(opts[1], color=DAY_EMERALD, buff=0.06))
        self.wait_until(te("d09_ans"))

        # 10 CLOSE (All 5 Together)
        self.remove(bg, pill, card, qh, opts, ans, d)
        bg = make_scene_bg(SCENES_DIR / "group_all5.jpg")
        fin = glass_box(7.9, 2.4, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 4.55)
        ft1 = te_text("✓  Dice Mastery Complete!", size=25, color=DAY_EMERALD, weight="BOLD").move_to(fin.get_top() + DOWN * 0.48)
        ft2 = te_text("1 Die: n(S)=6  •  2 Dice: n(S)=36  •  Reduce & Check!", size=21, color=DAY_INK, weight="BOLD", max_width=7.3).move_to(fin.get_center())
        ft3 = te_text("Next Episode: Playing Cards Mastery (52 Cards!)", size=20, color=DAY_BLUE, weight="BOLD", max_width=7.3).move_to(fin.get_bottom() + UP * 0.42)
        d = frosted_dialogue("V R TOGETHER", "#0f2b4c", "Think, discover, and own it.", "We are together.  •  @VRTOGETHER-VRSS", GLASS_MINT, -5.45)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(fin, ft1, ft2, ft3), shift_dir=DOWN * 0.2, run_time=0.5), safe_fade_in(d, run_time=0.45))
        self.play(Circumscribe(ft1, color=DAY_EMERALD, buff=0.07), run_time=0.8)
        self.wait_until(total_dur)
