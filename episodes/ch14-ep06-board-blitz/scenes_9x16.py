import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from manim import config, VGroup, Group, Circumscribe, UP, DOWN, LEFT, RIGHT
from shared.theme import DAY_INK, DAY_EMERALD, DAY_ROSE, DAY_BLUE, GLASS_CREAM, GLASS_SKY, GLASS_MINT, GLASS_ROSE, GLASS_AMBER, te_text, safe_fade_in, glass_box, make_scene_bg, day_pill
from shared.characters import safe_sfx
from shared.episode_ui import EpisodeScene, frosted_dialogue, info_row

config.frame_width = 9.0
config.frame_height = 16.0
config.background_color = "#111a14"

EP_DIR = Path(__file__).resolve().parent
SCENES_DIR = EP_DIR.parents[1] / "assets" / "scenes" / "ch14-probability"


class BoardBlitz9x16(EpisodeScene):
    def construct(self):
        lines, total_dur = self.load_ep_timings(EP_DIR)
        te = lambda k: float(lines[k]["actual_end"])
        pill = day_pill("V R TOGETHER • CH 14 • EP 06 FINALE").move_to(UP * 6.55)

        # 01 INTRO
        bg = make_scene_bg(SCENES_DIR / "vasista_center.jpg")
        hero = glass_box(7.6, 2.0, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 4.85)
        ht = te_text("13-MARK FINAL REVISION\n& COURAGE CHECK", size=28, color="#0f2b4c", weight="BOLD", max_width=7.0).move_to(hero)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "Coins • Dice • Cards • Bags • Traps — All Done!", "One peaceful 13-mark check — you are ready!", GLASS_CREAM, -5.25)
        self.add(bg, pill, hero, ht, d)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.wait_until(te("f01_intro"))

        # 02 BLUEPRINT
        self.remove(bg, pill, hero, ht, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.2, 4.15, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 3.6 + RIGHT * 0.82)
        h2 = te_text("Your 13-Mark Game Plan", size=24, color="#0f2b4c", weight="BOLD").move_to(card.get_top() + DOWN * 0.5)
        rows2 = VGroup(
            info_row("5 Key Board Questions (Q1 – Q5)", DAY_BLUE, "#dbeafe", DAY_BLUE, 5.45, 0.78, 20),
            info_row("6-Step 8-Mark Answer Checklist", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.45, 0.78, 20),
            info_row("Goal: Calm Mind  +  Clean Steps  =  13/13!", "#92400e", "#fef3c7", "#b45309", 5.45, 0.78, 19),
        ).arrange(DOWN, buff=0.18).move_to(card.get_center() + DOWN * 0.22)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "ఒక్క భయం వద్దు — ప్రతీ Step మీకు తెలుసు!", "Let's walk through 5 classic questions calmly!", GLASS_MINT)
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h2, rows2), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("f02_blueprint"))

        # 03 Q1 VALID PROBABILITY (Mahaveer Left)
        self.remove(bg, pill, card, h2, rows2, d)
        bg = make_scene_bg(SCENES_DIR / "mahaveer_left.jpg")
        card = glass_box(6.15, 3.85, fill=GLASS_AMBER, fill_alpha=0.76).move_to(UP * 3.7 + RIGHT * 0.82)
        h3 = te_text("Q1 (1m): Valid Probability?", size=24, color="#92400e", weight="BOLD").move_to(card.get_top() + DOWN * 0.5)
        rows3 = VGroup(
            info_row("0.7 ✓    and    15% (= 0.15) ✓", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.4, 0.78, 21),
            info_row("−0.5 ✗   and   1.2 ✗", DAY_ROSE, "#ffe4e6", DAY_ROSE, 5.4, 0.78, 22),
            info_row("Reason:  Always  0 ≤ P(E) ≤ 1", DAY_INK, "#ffffff", "#64748b", 5.4, 0.72, 20),
        ).arrange(DOWN, buff=0.16).move_to(card.get_center() + DOWN * 0.24)
        d = frosted_dialogue("Mahaveer", "#92400e", "−0.5 & 1.2 కుదరవు — 0 ≤ P(E) ≤ 1!", "Easy 1 mark secured in 5 seconds!", GLASS_AMBER)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h3, rows3), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("f03_q1_valid"))

        # 04 Q2 COMPLEMENT (Adi Left)
        self.remove(bg, pill, card, h3, rows3, d)
        bg = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        card = glass_box(6.15, 3.65, fill=GLASS_MINT, fill_alpha=0.76).move_to(UP * 3.75 + RIGHT * 0.8)
        h4 = te_text("Q2 (1m): Complement", size=25, color="#065f46", weight="BOLD").move_to(card.get_top() + DOWN * 0.52)
        eq4 = te_text("Given:  P(E) = 0.28\nP(not E) = 1 − 0.28\n=  0.72  ✓", size=27, color=DAY_EMERALD, weight="BOLD").move_to(card.get_center() + DOWN * 0.16)
        d = frosted_dialogue("Adi", "#065f46", "1 − 0.28 = 0.72!", "Check: 0.28 + 0.72 = 1.00 ✓", GLASS_MINT)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h4, eq4), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(eq4, color=DAY_EMERALD, buff=0.06), run_time=0.75)
        self.wait_until(te("f04_q2_comp"))

        # 05 Q3 CARDS (Mythili Right)
        self.remove(bg, pill, card, h4, eq4, d)
        bg = make_scene_bg(SCENES_DIR / "mythili_right.jpg")
        card = glass_box(5.9, 3.85, fill=GLASS_ROSE, fill_alpha=0.76).move_to(UP * 3.65 + LEFT * 0.95)
        h5 = te_text("Q3 (2m/4m): Cards", size=25, color="#9d174d", weight="BOLD").move_to(card.get_top() + DOWN * 0.5)
        rows5 = VGroup(
            info_row("Red Face: ♥(J,Q,K) + ♦(J,Q,K) = 6", DAY_ROSE, "#ffe4e6", DAY_ROSE, 5.25, 0.78, 19),
            info_row("P(Red Face) = 6/52 = 3/26 ✓", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.25, 0.86, 21),
        ).arrange(DOWN, buff=0.22).move_to(card.get_center() + DOWN * 0.2)
        d = frosted_dialogue("Mythili", "#9d174d", "Red Face = 6/52 = 3/26!", "Remember: Ace is NOT a face card!", GLASS_ROSE)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h5, rows5), run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("f05_q3_cards"))

        # 06 Q4 TWO DICE (Rama Right)
        self.remove(bg, pill, card, h5, rows5, d)
        bg = make_scene_bg(SCENES_DIR / "rama_right.jpg")
        card = glass_box(6.2, 4.05, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.7 + LEFT * 0.78)
        h6 = te_text("Q4 (4m): Two Dice  (n(S) = 36)", size=23, color="#1e40af", weight="BOLD", max_width=5.65).move_to(card.get_top() + DOWN * 0.5)
        rows6 = VGroup(
            info_row("Sum = 9:\n{(3,6),(4,5),(5,4),(6,3)} = 4/36 = 1/9 ✓", DAY_BLUE, "#dbeafe", DAY_BLUE, 5.5, 1.05, 19),
            info_row("Doublet:\n{(1,1)..(6,6)} = 6/36 = 1/6 ✓", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.5, 1.05, 19),
        ).arrange(DOWN, buff=0.18).move_to(card.get_center() + DOWN * 0.24)
        d = frosted_dialogue("Rama", "#1e40af", "Sum=9 ⇒ 1/9  •  Doublet ⇒ 1/6!", "Always simplify both fractions cleanly!", GLASS_SKY)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h6, rows6), shift_dir=RIGHT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("f06_q4_dice"))

        # 07 Q5 UNKNOWN x (Vasista Explain Left)
        self.remove(bg, pill, card, h6, rows6, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.2, 4.35, fill=GLASS_MINT, fill_alpha=0.78).move_to(UP * 3.55 + RIGHT * 0.82)
        h7 = te_text("Q5 (4m/8m): Find x", size=25, color="#065f46", weight="BOLD").move_to(card.get_top() + DOWN * 0.48)
        rows7 = VGroup(
            info_row("4 Red + x Green  |  Total = 4 + x", DAY_INK, "#ffffff", "#64748b", 5.45, 0.72, 20),
            info_row("x/(4+x) = 3 · 4/(4+x)", DAY_BLUE, "#dbeafe", DAY_BLUE, 5.45, 0.72, 21),
            info_row("✓   x  =  12  Green Balls!", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.45, 0.80, 22),
            info_row("Check: 12/16 = 3/4 = 3 × (4/16) ✓", DAY_INK, "#fef3c7", "#b45309", 5.45, 0.68, 19),
        ).arrange(DOWN, buff=0.14).move_to(card.get_center() + DOWN * 0.25)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "P(G) = 3·P(R)  ⇒  x = 12!", "Verify your answer in 2 seconds!", GLASS_CREAM)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h7, rows7), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(rows7[2], color=DAY_EMERALD, buff=0.06), run_time=0.8)
        self.wait_until(te("f07_q5_x"))

        # 08 6-STEP CHECKLIST (Vasista Explain Left)
        self.remove(bg, pill, card, h7, rows7, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.25, 5.15, fill=GLASS_CREAM, fill_alpha=0.80).move_to(UP * 3.25 + RIGHT * 0.8)
        h8 = te_text("6-Step Full-Marks Format", size=24, color="#0f2b4c", weight="BOLD").move_to(card.get_top() + DOWN * 0.45)
        steps8 = VGroup(
            info_row("1.  Write Sample Space S & n(S)", DAY_INK, "#ffffff", "#64748b", 5.55, 0.58, 19),
            info_row("2.  Formula:  P(E) = n(E) / n(S)", DAY_BLUE, "#dbeafe", DAY_BLUE, 5.55, 0.58, 19),
            info_row("3.  List matching outcomes E & n(E)", DAY_INK, "#ffffff", "#64748b", 5.55, 0.58, 19),
            info_row("4.  Substitute & reduce fraction", DAY_INK, "#ffffff", "#64748b", 5.55, 0.58, 19),
            info_row("5.  Check  0 ≤ P(E) ≤ 1", "#92400e", "#fef3c7", "#b45309", 5.55, 0.58, 19),
            info_row("6.  Box your final answer clearly ✓", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.55, 0.58, 19),
        ).arrange(DOWN, buff=0.11).move_to(card.get_center() + DOWN * 0.25)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "ఈ 6 మెట్లు రాస్తే ఫుల్ 8/8 మార్క్స్!", "Neat presentation earns every mark calmly!", GLASS_MINT)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h8, steps8), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("f08_checklist"))

        # 09 ALL-5 GRAND FINALE
        self.remove(bg, pill, card, h8, steps8, d)
        bg = make_scene_bg(SCENES_DIR / "group_all5.jpg")
        fin = glass_box(8.0, 2.75, fill=GLASS_CREAM, fill_alpha=0.78).move_to(UP * 4.45)
        ft1 = te_text("✓  CH 14 PROBABILITY — MASTERED!", size=26, color=DAY_EMERALD, weight="BOLD").move_to(fin.get_top() + DOWN * 0.52)
        ft2 = te_text("Ep 01 Coins • Ep 02 Dice • Ep 03 Cards\nEp 04 Bags • Ep 05 Traps • Ep 06 Blitz", size=21, color=DAY_INK, weight="BOLD", max_width=7.4).move_to(fin.get_center() + DOWN * 0.04)
        ft3 = te_text("Go write your exam with courage & joy!", size=20, color=DAY_BLUE, weight="BOLD", max_width=7.4).move_to(fin.get_bottom() + UP * 0.42)
        d = frosted_dialogue("V R TOGETHER", "#0f2b4c", "Think, discover, and own it.", "We are together.  •  @VRTOGETHER-VRSS", GLASS_MINT, -5.45)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(fin, ft1, ft2, ft3), shift_dir=DOWN * 0.2, run_time=0.5), safe_fade_in(d, run_time=0.45))
        self.play(Circumscribe(fin, color=DAY_EMERALD, buff=0.06), run_time=0.9)
        self.wait_until(total_dur)
