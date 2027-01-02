import math
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from manim import (
    config, VGroup, Group, Circle, AnnularSector, Rectangle, Polygon,
    FadeOut, Transform, Circumscribe, UP, DOWN, LEFT, RIGHT, PI, rate_functions,
)
from shared.theme import DAY_INK, DAY_EMERALD, DAY_ROSE, DAY_BLUE, GLASS_CREAM, GLASS_SKY, GLASS_MINT, GLASS_ROSE, GLASS_AMBER, te_text, safe_fade_in, glass_box, make_scene_bg, day_pill
from shared.characters import safe_sfx
from shared.episode_ui import EpisodeScene, frosted_dialogue, outcome_chip, info_row

config.frame_width = 9.0
config.frame_height = 16.0
config.background_color = "#111a14"

EP_DIR = Path(__file__).resolve().parent
SCENES_DIR = EP_DIR.parents[1] / "assets" / "scenes" / "ch14-probability"


def build_spinning_wheel(radius: float = 1.48) -> VGroup:
    colors = ["#dbeafe", "#fef3c7", "#d1fae5", "#ffe4e6", "#e0e7ff", "#fde68a", "#a7f3d0", "#fecdd3"]
    slices = VGroup()
    labels = VGroup()
    step = 2 * PI / 8
    for i in range(8):
        start_a = PI / 2 - (i + 1) * step
        sec = AnnularSector(
            inner_radius=0.0,
            outer_radius=radius,
            start_angle=start_a,
            angle=step,
            fill_color=colors[i],
            fill_opacity=0.95,
            stroke_color="#0f2b4c",
            stroke_width=2.6,
        )
        mid = start_a + step / 2
        lbl = te_text(str(i + 1), size=24, color="#0f2b4c", weight="BOLD").move_to(
            [0.64 * radius * math.cos(mid), 0.64 * radius * math.sin(mid), 0]
        )
        slices.add(sec)
        labels.add(lbl)
    hub = Circle(radius=0.14, fill_color="#0f2b4c", fill_opacity=1.0, stroke_color="#ffffff", stroke_width=2)
    pointer = Polygon([0, radius - 0.08, 0], [-0.16, radius + 0.24, 0], [0.16, radius + 0.24, 0],
                      fill_color=DAY_ROSE, fill_opacity=1.0, stroke_color="#ffffff", stroke_width=2)
    return VGroup(slices, labels, hub, pointer)


class ComplementsMastery9x16(EpisodeScene):
    def construct(self):
        lines, total_dur = self.load_ep_timings(EP_DIR)
        ts = lambda k: float(lines[k]["actual_start"])
        te = lambda k: float(lines[k]["actual_end"])
        pill = day_pill("V R TOGETHER • CH 14 • EP 05 COMPLEMENTS").move_to(UP * 6.55)

        # 01 INTRO
        bg = make_scene_bg(SCENES_DIR / "vasista_center.jpg")
        hero = glass_box(7.6, 1.95, fill=GLASS_SKY, fill_alpha=0.74).move_to(UP * 4.85)
        ht = te_text("COMPLEMENTS, CALENDAR\n& SPINNING WHEEL", size=27, color="#0f2b4c", weight="BOLD", max_width=7.0).move_to(hero)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "తక్కువ టైమ్‌లో ఫుల్ మార్క్స్ తెచ్చే Concepts!", "P(E)+P(Ē)=1 • Birthdays • Leap Year • Wheel", GLASS_CREAM, -5.25)
        self.add(bg, pill, hero, ht, d)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.wait_until(te("p01_intro"))

        # 02 COMPLEMENT RULE
        self.remove(bg, pill, hero, ht, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.2, 4.15, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 3.6 + RIGHT * 0.85)
        h2 = te_text("P(E) + P(Ē) = 1", size=28, color=DAY_EMERALD, weight="BOLD").move_to(card.get_top() + DOWN * 0.55)
        bar_w = 5.1
        w_part = bar_w * 0.62
        l_part = bar_w * 0.38
        b_win = Rectangle(width=w_part, height=0.82, fill_color="#34d399", fill_opacity=0.95, stroke_color="#065f46", stroke_width=2.5)
        b_los = Rectangle(width=l_part, height=0.82, fill_color="#fda4af", fill_opacity=0.95, stroke_color="#9f1239", stroke_width=2.5)
        bar = VGroup(b_win, b_los).arrange(RIGHT, buff=0.0).move_to(card.get_center() + UP * 0.35)
        t_win = te_text("0.62", size=22, color="#065f46", weight="BOLD").move_to(b_win)
        t_los = te_text("0.38", size=22, color="#9f1239", weight="BOLD").move_to(b_los)
        rows2 = VGroup(
            info_row("P(Sangeetha wins) = 0.62", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.2, 0.70, 20),
            info_row("P(Reshma wins) = 1 − 0.62 = 0.38 ✓", DAY_ROSE, "#ffe4e6", DAY_ROSE, 5.2, 0.70, 20),
        ).arrange(DOWN, buff=0.14).move_to(card.get_bottom() + UP * 0.96)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "P(not E) = 1 − P(E)!", "1 − 0.62 = 0.38  •  Always adds up to 1!", GLASS_MINT)
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h2, bar, t_win, t_los, rows2), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("p02_comp"))

        # 03 RANGE TRAP (Mahaveer Left)
        self.remove(bg, pill, card, h2, bar, t_win, t_los, rows2, d)
        bg = make_scene_bg(SCENES_DIR / "mahaveer_left.jpg")
        card = glass_box(6.15, 3.3, fill=GLASS_AMBER, fill_alpha=0.76).move_to(UP * 3.7 + RIGHT * 0.85)
        h3 = te_text("ఏవి Valid Probabilities?", size=25, color="#92400e", weight="BOLD").move_to(card.get_top() + DOWN * 0.55)
        chips3 = VGroup(
            outcome_chip("1.5 ?", False, DAY_INK, 1.28, 0.82, 22),
            outcome_chip("−0.3 ?", False, DAY_INK, 1.32, 0.82, 21),
            outcome_chip("15% ?", False, DAY_INK, 1.32, 0.82, 21),
            outcome_chip("2/3 ?", False, DAY_INK, 1.28, 0.82, 22),
        ).arrange(RIGHT, buff=0.12).move_to(card.get_center() + DOWN * 0.16)
        d = frosted_dialogue("Mahaveer", "#92400e", "1.5, −0.3, 15%, 2/3 — ఏవి కరెక్ట్?", "Classic 1-mark AP SSC exam favourite!", GLASS_AMBER)
        safe_sfx(self, "assets/sfx/boing.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h3, chips3), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("p03_range_trap"))

        # 04 RANGE FIX (Debate Pair)
        self.remove(bg, pill, card, h3, chips3, d)
        bg = make_scene_bg(SCENES_DIR / "debate_pair.jpg")
        card = glass_box(7.85, 3.85, fill=GLASS_MINT, fill_alpha=0.76).move_to(UP * 3.6)
        h4 = te_text("Golden Rule:  0  ≤  P(E)  ≤  1", size=26, color="#0f2b4c", weight="BOLD").move_to(card.get_top() + DOWN * 0.5)
        rows4 = VGroup(
            info_row("✗  1.5  —  greater than 1 (impossible!)", DAY_ROSE, "#ffe4e6", DAY_ROSE, 6.8, 0.64, 20),
            info_row("✗  −0.3  —  negative (never allowed!)", DAY_ROSE, "#ffe4e6", DAY_ROSE, 6.8, 0.64, 20),
            info_row("✓  15%  =  0.15   (between 0 and 1!)", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 6.8, 0.64, 20),
            info_row("✓  2/3  ≈  0.67   (between 0 and 1!)", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 6.8, 0.64, 20),
        ).arrange(DOWN, buff=0.12).move_to(card.get_center() + DOWN * 0.26)
        d = frosted_dialogue("Mythili", "#9d174d", "0 = Impossible • 1 = Sure Event!", "Percentages & proper fractions are valid!", GLASS_ROSE)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h4, rows4), shift_dir=UP * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("p04_range_fix"))

        # 05 BIRTHDAYS (Rama Right)
        self.remove(bg, pill, card, h4, rows4, d)
        bg = make_scene_bg(SCENES_DIR / "rama_right.jpg")
        card = glass_box(6.15, 3.85, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.75 + LEFT * 0.78)
        h5 = te_text("2 Friends' Birthdays (365 Days)", size=23, color="#1e40af", weight="BOLD", max_width=5.65).move_to(card.get_top() + DOWN * 0.52)
        rows5 = VGroup(
            info_row("P(Same Birthday) = 1 / 365", DAY_BLUE, "#dbeafe", DAY_BLUE, 5.4, 0.82, 21),
            info_row("P(Different Birthdays)\n= 1 − 1/365  =  364 / 365 ✓", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.4, 1.05, 20),
        ).arrange(DOWN, buff=0.2).move_to(card.get_center() + DOWN * 0.22)
        d = frosted_dialogue("Rama", "#1e40af", "Same = 1/365 • Different = 364/365!", "Complement saves all the hard counting!", GLASS_SKY)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h5, rows5), shift_dir=RIGHT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("p05_birthdays"))

        # 06 53 SUNDAYS NON-LEAP (Adi Left)
        self.remove(bg, pill, card, h5, rows5, d)
        bg = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        card = glass_box(6.2, 3.95, fill=GLASS_MINT, fill_alpha=0.76).move_to(UP * 3.75 + RIGHT * 0.8)
        h6 = te_text("53 Sundays: Non-Leap Year", size=23, color="#065f46", weight="BOLD", max_width=5.65).move_to(card.get_top() + DOWN * 0.5)
        days6 = te_text("365 days = 52 weeks + 1 extra day", size=20, color=DAY_INK, weight="BOLD", max_width=5.6).move_to(card.get_center() + UP * 0.58)
        chips6 = VGroup(*[outcome_chip(x, x == "Sun", DAY_EMERALD if x == "Sun" else DAY_INK, 0.72, 0.62, 16) for x in ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]]).arrange(RIGHT, buff=0.06).move_to(card.get_center() + DOWN * 0.14)
        ans6 = info_row("P(53 Sundays) = 1 / 7 ✓", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.2, 0.74, 22).move_to(card.get_bottom() + UP * 0.62)
        d = frosted_dialogue("Adi", "#065f46", "365 = 52 weeks + 1 day ⇒ 1/7!", "7 possible days — only 1 is Sunday!", GLASS_MINT)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h6, days6, chips6, ans6), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("p06_nonleap"))

        # 07 53 SUNDAYS LEAP YEAR (Vasista Explain Left)
        self.remove(bg, pill, card, h6, days6, chips6, ans6, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.25, 4.45, fill=GLASS_CREAM, fill_alpha=0.78).move_to(UP * 3.55 + RIGHT * 0.8)
        h7 = te_text("53 Sundays: Leap Year (366)", size=23, color="#0f2b4c", weight="BOLD", max_width=5.7).move_to(card.get_top() + DOWN * 0.48)
        days7 = te_text("366 = 52 weeks + 2 consecutive days", size=19, color=DAY_INK, weight="BOLD", max_width=5.7).move_to(card.get_center() + UP * 0.96)
        pairs_list = ["(Sun,Mon)", "(Mon,Tue)", "(Tue,Wed)", "(Wed,Thu)", "(Thu,Fri)", "(Fri,Sat)", "(Sat,Sun)"]
        p_chips = VGroup(*[
            outcome_chip(p, "Sun" in p, DAY_EMERALD if "Sun" in p else DAY_INK, 1.32, 0.56, 15)
            for p in pairs_list
        ])
        row_a = VGroup(*p_chips[:4]).arrange(RIGHT, buff=0.08)
        row_b = VGroup(*p_chips[4:]).arrange(RIGHT, buff=0.08)
        grid7 = VGroup(row_a, row_b).arrange(DOWN, buff=0.14).move_to(card.get_center() + DOWN * 0.08)
        ans7 = info_row("2 winning pairs  ⇒  P = 2 / 7 ✓", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.4, 0.78, 22).move_to(card.get_bottom() + UP * 0.66)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "Leap Year లో 2 జతల్లో Sunday ⇒ 2/7!", "(Sun,Mon) & (Sat,Sun) — super clear!", GLASS_CREAM)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h7, days7, grid7, ans7), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(ans7, color=DAY_EMERALD, buff=0.05), run_time=0.8)
        self.wait_until(te("p07_leap"))

        # 08 SPINNING WHEEL (Mythili Right)
        self.remove(bg, pill, card, h7, days7, grid7, ans7, d)
        bg = make_scene_bg(SCENES_DIR / "mythili_right.jpg")
        card = glass_box(5.95, 5.35, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.15 + LEFT * 0.95)
        h8 = te_text("8-Sector Spinning Wheel", size=23, color="#0f2b4c", weight="BOLD").move_to(card.get_top() + DOWN * 0.44)
        wheel = build_spinning_wheel(1.28).move_to(card.get_center() + UP * 0.56)
        rows8 = VGroup(
            info_row("P(8) = 1/8   |   P(odd) = 4/8 = 1/2", DAY_BLUE, "#ffffff", DAY_BLUE, 5.3, 0.66, 19),
            info_row("P(> 5) = {6, 7, 8}  =  3 / 8 ✓", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.3, 0.66, 20),
        ).arrange(DOWN, buff=0.12).move_to(card.get_bottom() + UP * 0.9)
        d = frosted_dialogue("Mythili", "#9d174d", "P(8)=1/8 • P(odd)=1/2 • P(>5)=3/8!", "Count matching sectors out of 8!", GLASS_ROSE)
        safe_sfx(self, "assets/sfx/whoosh.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h8, wheel, rows8), run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("p08_wheel"))

        # 09 QUICK CHECK (Adi Left)
        self.remove(bg, pill, card, h8, wheel, rows8, d)
        bg = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        card = glass_box(6.15, 3.85, fill=GLASS_AMBER, fill_alpha=0.76).move_to(UP * 3.8 + RIGHT * 0.78)
        qh = te_text("మీ వంతు!\nIf P(E) = 0.05,  P(not E) = ?", size=25, color="#92400e", weight="BOLD", max_width=5.6).move_to(card.get_top() + DOWN * 0.68)
        opts = VGroup(*[outcome_chip(x, False, DAY_INK, 1.45, 0.74, 22) for x in ["0.50", "0.95", "0.05"]]).arrange(RIGHT, buff=0.2).move_to(card.get_center() + DOWN * 0.02)
        ring = Circle(radius=0.44, fill_color="#fef3c7", fill_opacity=0.95, stroke_color="#b45309", stroke_width=5).move_to(card.get_bottom() + UP * 0.65)
        tnum = te_text("3", size=32, color="#92400e", weight="BOLD").move_to(ring)
        d = frosted_dialogue("Adi", "#065f46", "1 లో నుండి 0.05 తీసేస్తే ఎంత?", "Subtract from 1 — watch the decimal!", GLASS_MINT)
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, qh, opts, ring, tnum), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("p09_quiz") + 0.3)
        for n in ["2", "1"]:
            safe_sfx(self, "assets/sfx/tick.wav")
            self.wait(0.9)
            self.play(Transform(tnum, te_text(n, size=32, color="#92400e", weight="BOLD").move_to(ring)), run_time=0.15)
        self.wait_until(ts("p09_ans"))
        ans = VGroup(glass_box(5.2, 0.88, fill="#d1fae5", fill_alpha=0.96, border=DAY_EMERALD, stroke_width=2.8, corner_radius=0.22),
                     te_text("✓  1 − 0.05  =  0.95!", size=24, color=DAY_EMERALD, weight="BOLD")).move_to(card.get_bottom() + UP * 0.65)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(FadeOut(VGroup(ring, tnum)), safe_fade_in(ans, run_time=0.35), Circumscribe(opts[1], color=DAY_EMERALD, buff=0.06))
        self.wait_until(te("p09_ans"))

        # 10 CLOSE
        self.remove(bg, pill, card, qh, opts, ans, d)
        bg = make_scene_bg(SCENES_DIR / "group_all5.jpg")
        fin = glass_box(7.9, 2.4, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 4.55)
        ft1 = te_text("✓  Complements, Calendar & Wheel Done!", size=24, color=DAY_EMERALD, weight="BOLD").move_to(fin.get_top() + DOWN * 0.48)
        ft2 = te_text("0 ≤ P(E) ≤ 1  •  Non-Leap 1/7  •  Leap 2/7", size=21, color=DAY_INK, weight="BOLD", max_width=7.3).move_to(fin.get_center())
        ft3 = te_text("Final Episode: Full 13-Mark Revision Blitz!", size=20, color=DAY_BLUE, weight="BOLD", max_width=7.3).move_to(fin.get_bottom() + UP * 0.42)
        d = frosted_dialogue("V R TOGETHER", "#0f2b4c", "Think, discover, and own it.", "We are together.  •  @VRTOGETHER-VRSS", GLASS_MINT, -5.45)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(fin, ft1, ft2, ft3), shift_dir=DOWN * 0.2, run_time=0.5), safe_fade_in(d, run_time=0.45))
        self.wait_until(total_dur)
