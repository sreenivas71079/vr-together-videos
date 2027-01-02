import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from manim import config, VGroup, Group, Circle, FadeOut, Transform, Circumscribe, UP, DOWN, LEFT, RIGHT, rate_functions
from shared.theme import DAY_INK, DAY_EMERALD, DAY_ROSE, DAY_BLUE, GLASS_CREAM, GLASS_SKY, GLASS_MINT, GLASS_ROSE, GLASS_AMBER, te_text, safe_fade_in, glass_box, make_scene_bg, day_pill
from shared.characters import safe_sfx
from shared.episode_ui import EpisodeScene, frosted_dialogue, outcome_chip, info_row

config.frame_width = 9.0
config.frame_height = 16.0
config.background_color = "#111a14"

EP_DIR = Path(__file__).resolve().parent
SCENES_DIR = EP_DIR.parents[1] / "assets" / "scenes" / "ch14-probability"


def ball_dot(fill_hex: str, border_hex: str = "#ffffff", r: float = 0.25) -> Circle:
    return Circle(radius=r, fill_color=fill_hex, fill_opacity=0.96, stroke_color=border_hex, stroke_width=2.6)


class BagsMastery9x16(EpisodeScene):
    def construct(self):
        lines, total_dur = self.load_ep_timings(EP_DIR)
        ts = lambda k: float(lines[k]["actual_start"])
        te = lambda k: float(lines[k]["actual_end"])
        pill = day_pill("V R TOGETHER • CH 14 • EP 04 BAGS").move_to(UP * 6.55)

        # 01 INTRO
        bg = make_scene_bg(SCENES_DIR / "vasista_center.jpg")
        hero = glass_box(7.5, 1.95, fill=GLASS_SKY, fill_alpha=0.74).move_to(UP * 4.85)
        ht = te_text("BAGS, BALLS & UNKNOWN x\nDefective Pens  •  4-Mark Mastery", size=27, color="#0f2b4c", weight="BOLD", max_width=6.9).move_to(hero)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "Bags, Pens & x ప్రశ్నలు — సులభంగా!", "Count the TOTAL carefully and win full marks!", GLASS_CREAM, -5.25)
        self.add(bg, pill, hero, ht, d)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.wait_until(te("b01_intro"))

        # 02 ONE BAG (3 Red + 5 Black = 8)
        self.remove(bg, pill, hero, ht, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.2, 4.4, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 3.55 + RIGHT * 0.85)
        h2 = te_text("Bag: 3 Red + 5 Black = 8", size=24, color="#0f2b4c", weight="BOLD", max_width=5.7).move_to(card.get_top() + DOWN * 0.5)
        bag_tray = glass_box(5.2, 1.5, fill="#f8fafc", fill_alpha=0.92, border="#64748b", stroke_width=2.6, corner_radius=0.28).move_to(card.get_center() + UP * 0.5)
        row_r = VGroup(*[ball_dot("#e11d48", "#881337", 0.25) for _ in range(3)]).arrange(RIGHT, buff=0.2)
        row_b = VGroup(*[ball_dot("#1e293b", "#475569", 0.25) for _ in range(5)]).arrange(RIGHT, buff=0.2)
        VGroup(row_r, row_b).arrange(RIGHT, buff=0.45).move_to(bag_tray)
        rows2 = VGroup(
            info_row("P(Red) = 3/8", DAY_ROSE, "#ffe4e6", DAY_ROSE, 5.2, 0.72, 22),
            info_row("P(Not Red) = P(Black) = 5/8   (3/8 + 5/8 = 1 ✓)", DAY_INK, "#f1f5f9", "#475569", 5.2, 0.72, 18),
        ).arrange(DOWN, buff=0.16).move_to(card.get_bottom() + UP * 1.0)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "మొత్తం 8 Balls — Red 3/8, Not Red 5/8!", "Add them: 3/8 + 5/8 = 8/8 = 1 ✓", GLASS_MINT)
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h2, bag_tray, row_r, row_b, rows2), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("b02_one_bag"))

        # 03 THREE-COLOUR MARBLES (Adi Left)
        self.remove(bg, pill, card, h2, bag_tray, row_r, row_b, rows2, d)
        bg = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        card = glass_box(6.15, 4.25, fill=GLASS_MINT, fill_alpha=0.76).move_to(UP * 3.65 + RIGHT * 0.8)
        h3 = te_text("4 Red + 2 Blue + 6 Green = 12", size=22, color="#065f46", weight="BOLD", max_width=5.65).move_to(card.get_top() + DOWN * 0.5)
        marbles = VGroup(
            *[ball_dot("#e11d48", "#881337", 0.19) for _ in range(4)],
            *[ball_dot("#2563eb", "#1e3a8a", 0.19) for _ in range(2)],
            *[ball_dot("#10b981", "#065f46", 0.19) for _ in range(6)],
        ).arrange_in_grid(rows=2, cols=6, buff=0.22).move_to(card.get_center() + UP * 0.52)
        rows3 = VGroup(
            info_row("P(Red) = 4/12 = 1/3", DAY_ROSE, "#ffe4e6", DAY_ROSE, 5.35, 0.72, 21),
            info_row("P(Not Blue) = (4 + 6)/12 = 10/12 = 5/6", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.35, 0.72, 19),
        ).arrange(DOWN, buff=0.16).move_to(card.get_bottom() + UP * 0.98)
        d = frosted_dialogue("Adi", "#065f46", "Not Blue = Red + Green = 10/12 = 5/6!", "Add the other colours, then simplify!", GLASS_MINT)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h3, marbles, rows3), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("b03_three_color"))

        # 04 DEFECTIVE PENS TRAP (Mahaveer Left)
        self.remove(bg, pill, card, h3, marbles, rows3, d)
        bg = make_scene_bg(SCENES_DIR / "mahaveer_left.jpg")
        card = glass_box(6.15, 3.35, fill=GLASS_AMBER, fill_alpha=0.76).move_to(UP * 3.7 + RIGHT * 0.85)
        h4 = te_text("12 Defective + 132 Good Pens", size=24, color="#92400e", weight="BOLD", max_width=5.65).move_to(card.get_top() + DOWN * 0.55)
        trap4 = info_row("Denominator = 132 ?  లేక  144 ?", DAY_ROSE, "#ffe4e6", DAY_ROSE, 5.4, 0.95, 22).move_to(card.get_center() + DOWN * 0.1)
        note4 = te_text("Mixed together in ONE box!", size=19, color=DAY_INK, weight="BOLD").move_to(card.get_bottom() + UP * 0.5)
        d = frosted_dialogue("Mahaveer", "#92400e", "సార్, కింద 132 రాయాలా?", "Classic board exam trap — check total!", GLASS_AMBER)
        safe_sfx(self, "assets/sfx/boing.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h4, trap4, note4), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(trap4.animate.shift(RIGHT * 0.14), rate_func=rate_functions.wiggle, run_time=0.6)
        self.wait_until(te("b04_pens_trap"))

        # 05 DEFECTIVE PENS FIX (Debate Pair)
        self.remove(bg, pill, card, h4, trap4, note4, d)
        bg = make_scene_bg(SCENES_DIR / "debate_pair.jpg")
        card = glass_box(7.85, 3.65, fill=GLASS_MINT, fill_alpha=0.76).move_to(UP * 3.65)
        h5 = te_text("Always Add ALL Pens First!", size=26, color=DAY_EMERALD, weight="BOLD").move_to(card.get_top() + DOWN * 0.5)
        rows5 = VGroup(
            info_row("Total Pens = 12 + 132  =  144", DAY_BLUE, "#ffffff", DAY_BLUE, 6.8, 0.76, 22),
            info_row("P(Good Pen) = 132 / 144  =  11/12  ✓", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 6.8, 0.76, 22),
            info_row("✗  132 / 132 = 1   (Wrong — forgets defective!)", DAY_ROSE, "#ffe4e6", DAY_ROSE, 6.8, 0.72, 19),
        ).arrange(DOWN, buff=0.14).move_to(card.get_center() + DOWN * 0.28)
        d = frosted_dialogue("Mythili", "#9d174d", "మొత్తం 144! 132/144 = 11/12 ✓", "Divide numerator & denominator by 12!", GLASS_ROSE)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h5, rows5), shift_dir=UP * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(rows5[1], color=DAY_EMERALD, buff=0.05), run_time=0.8)
        self.wait_until(te("b05_pens_fix"))

        # 06 UNKNOWN x SETUP (Rama Right)
        self.remove(bg, pill, card, h5, rows5, d)
        bg = make_scene_bg(SCENES_DIR / "rama_right.jpg")
        card = glass_box(6.15, 4.05, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.75 + LEFT * 0.78)
        h6 = te_text("4-Mark Classic: Find x!", size=25, color="#1e40af", weight="BOLD").move_to(card.get_top() + DOWN * 0.5)
        rows6 = VGroup(
            info_row("Red Balls = 5", DAY_ROSE, "#ffe4e6", DAY_ROSE, 5.35, 0.72, 22),
            info_row("Blue Balls = x   ⇒   Total = 5 + x", DAY_BLUE, "#dbeafe", DAY_BLUE, 5.35, 0.72, 21),
            info_row("Given:  P(Blue) = 2 · P(Red)", DAY_INK, "#ffffff", "#475569", 5.35, 0.76, 21),
        ).arrange(DOWN, buff=0.18).move_to(card.get_center() + DOWN * 0.25)
        d = frosted_dialogue("Rama", "#1e40af", "5 Red + x Blue — P(Blue) = 2·P(Red)!", "Translate the sentence into one clean equation!", GLASS_SKY)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h6, rows6), shift_dir=RIGHT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("b06_unknown_x_setup"))

        # 07 UNKNOWN x SOLVE (Vasista Explain Left)
        self.remove(bg, pill, card, h6, rows6, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.2, 4.45, fill=GLASS_MINT, fill_alpha=0.78).move_to(UP * 3.55 + RIGHT * 0.82)
        h7 = te_text("Solve Step-by-Step!", size=25, color="#065f46", weight="BOLD").move_to(card.get_top() + DOWN * 0.48)
        steps7 = VGroup(
            info_row("x / (5 + x)  =  2 · 5 / (5 + x)", DAY_INK, "#ffffff", "#64748b", 5.45, 0.74, 21),
            info_row("Cancel (5 + x) on both sides!", DAY_BLUE, "#dbeafe", DAY_BLUE, 5.45, 0.68, 20),
            info_row("✓   x  =  10  Blue Balls!", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.45, 0.80, 23),
            info_row("Check: 10/15 = 2/3 = 2 × (5/15) ✓", DAY_INK, "#fef3c7", "#b45309", 5.45, 0.68, 19),
        ).arrange(DOWN, buff=0.14).move_to(card.get_center() + DOWN * 0.26)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "(5+x) క్యాన్సల్ చేయండి — x = 10!", "Check back inside the question — 100% safe!", GLASS_CREAM)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h7, steps7), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(steps7[2], color=DAY_EMERALD, buff=0.06), run_time=0.8)
        self.wait_until(te("b07_unknown_x_solve"))

        # 08 QUICK CHECK (Mythili Right)
        self.remove(bg, pill, card, h7, steps7, d)
        bg = make_scene_bg(SCENES_DIR / "mythili_right.jpg")
        card = glass_box(5.95, 4.15, fill=GLASS_AMBER, fill_alpha=0.76).move_to(UP * 3.6 + LEFT * 0.95)
        qh = te_text("మీ వంతు!\n3 Red + 4 White + 5 Green\nP(Not White) = ?", size=22, color="#92400e", weight="BOLD", max_width=5.4).move_to(card.get_top() + DOWN * 0.82)
        opts = VGroup(*[outcome_chip(x, False, DAY_INK, 1.4, 0.72, 22) for x in ["1/3", "2/3", "5/12"]]).arrange(RIGHT, buff=0.18).move_to(card.get_center() + DOWN * 0.14)
        ring = Circle(radius=0.44, fill_color="#fef3c7", fill_opacity=0.95, stroke_color="#b45309", stroke_width=5).move_to(card.get_bottom() + UP * 0.65)
        tnum = te_text("3", size=32, color="#92400e", weight="BOLD").move_to(ring)
        d = frosted_dialogue("Mythili", "#9d174d", "White తప్ప ఎన్ని Balls ఉన్నాయి?", "Total = 12. Simplify to lowest terms!", GLASS_ROSE)
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, qh, opts, ring, tnum), run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("b08_quiz") + 0.3)
        for n in ["2", "1"]:
            safe_sfx(self, "assets/sfx/tick.wav")
            self.wait(0.9)
            self.play(Transform(tnum, te_text(n, size=32, color="#92400e", weight="BOLD").move_to(ring)), run_time=0.15)
        self.wait_until(ts("b08_ans"))
        ans = VGroup(glass_box(5.35, 0.88, fill="#d1fae5", fill_alpha=0.96, border=DAY_EMERALD, stroke_width=2.8, corner_radius=0.22),
                     te_text("✓ (3 + 5)/12 = 8/12 = 2/3!", size=22, color=DAY_EMERALD, weight="BOLD")).move_to(card.get_bottom() + UP * 0.65)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(FadeOut(VGroup(ring, tnum)), safe_fade_in(ans, run_time=0.35), Circumscribe(opts[1], color=DAY_EMERALD, buff=0.06))
        self.wait_until(te("b08_ans"))

        # 09 CLOSE
        self.remove(bg, pill, card, qh, opts, ans, d)
        bg = make_scene_bg(SCENES_DIR / "group_all5.jpg")
        fin = glass_box(7.9, 2.4, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 4.55)
        ft1 = te_text("✓  Bags, Pens & Unknown x Complete!", size=25, color=DAY_EMERALD, weight="BOLD").move_to(fin.get_top() + DOWN * 0.48)
        ft2 = te_text("Always check TOTAL  •  Cancel (n + x) cleanly", size=21, color=DAY_INK, weight="BOLD", max_width=7.3).move_to(fin.get_center())
        ft3 = te_text("Next Episode: Complements, Calendar & Wheel!", size=20, color=DAY_BLUE, weight="BOLD", max_width=7.3).move_to(fin.get_bottom() + UP * 0.42)
        d = frosted_dialogue("V R TOGETHER", "#0f2b4c", "Think, discover, and own it.", "We are together.  •  @VRTOGETHER-VRSS", GLASS_MINT, -5.45)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(fin, ft1, ft2, ft3), shift_dir=DOWN * 0.2, run_time=0.5), safe_fade_in(d, run_time=0.45))
        self.wait_until(total_dur)
