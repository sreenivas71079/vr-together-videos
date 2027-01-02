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


def card_tile(label: str, color: str, border: str, w: float = 1.18, h: float = 1.48):
    return VGroup(
        glass_box(w, h, fill="#ffffff", fill_alpha=0.95, border=border, stroke_width=2.8, corner_radius=0.18),
        te_text(label, size=27, color=color, weight="BOLD"),
    )


class CardsMastery9x16(EpisodeScene):
    def construct(self):
        lines, total_dur = self.load_ep_timings(EP_DIR)
        ts = lambda k: float(lines[k]["actual_start"])
        te = lambda k: float(lines[k]["actual_end"])
        pill = day_pill("V R TOGETHER • CH 14 • EP 03 CARDS").move_to(UP * 6.55)

        # 01 INTRO
        bg = make_scene_bg(SCENES_DIR / "vasista_center.jpg")
        hero = glass_box(7.4, 1.9, fill=GLASS_SKY, fill_alpha=0.74).move_to(UP * 4.85)
        ht = te_text("PLAYING CARDS MASTERY\n52 Cards  •  4 Suits  •  Face vs Ace", size=28, color="#0f2b4c", weight="BOLD", max_width=6.8).move_to(hero)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "52 Cards ని ఒక్క Picture తో గుర్తుపెట్టుకుందాం!", "Even if you never played cards — super easy!", GLASS_CREAM, -5.25)
        self.add(bg, pill, hero, ht, d)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.wait_until(te("c01_intro"))

        # 02 COLORS & SUITS
        self.remove(bg, pill, hero, ht, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.2, 4.35, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 3.55 + RIGHT * 0.85)
        h2 = te_text("52 Cards = 26 Red + 26 Black", size=24, color="#0f2b4c", weight="BOLD", max_width=5.6).move_to(card.get_top() + DOWN * 0.5)
        suits = VGroup(
            card_tile("♥\n13", DAY_ROSE, DAY_ROSE, 1.24, 1.48),
            card_tile("♦\n13", DAY_ROSE, DAY_ROSE, 1.24, 1.48),
            card_tile("♠\n13", DAY_INK, DAY_INK, 1.24, 1.48),
            card_tile("♣\n13", DAY_INK, DAY_INK, 1.24, 1.48),
        ).arrange(RIGHT, buff=0.16).move_to(card.get_center() + UP * 0.25)
        lbl2 = VGroup(
            info_row("Red: Hearts + Diamonds = 26", DAY_ROSE, "#ffe4e6", DAY_ROSE, 5.4, 0.72, 19),
            info_row("Black: Spades + Clubs = 26", DAY_INK, "#f1f5f9", "#475569", 5.4, 0.72, 19),
        ).arrange(DOWN, buff=0.14).move_to(card.get_bottom() + UP * 0.98)
        d = frosted_dialogue("Vasista Sir", "#0f2b4c", "4 Suits × 13 Cards each = 52 Cards!", "26 Red (♥♦) + 26 Black (♠♣)", GLASS_MINT)
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h2, suits, lbl2), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("c02_colors_suits"))

        # 03 FACE CARD TRAP
        self.remove(bg, pill, card, h2, suits, lbl2, d)
        bg = make_scene_bg(SCENES_DIR / "mahaveer_left.jpg")
        card = glass_box(6.15, 3.35, fill=GLASS_AMBER, fill_alpha=0.76).move_to(UP * 3.7 + RIGHT * 0.85)
        h3 = te_text("Face Cards ఎన్ని? 12? లేక 16?", size=25, color="#92400e", weight="BOLD", max_width=5.6).move_to(card.get_top() + DOWN * 0.54)
        ct3 = VGroup(card_tile("J", DAY_EMERALD, DAY_EMERALD, 1.12, 1.38), card_tile("Q", DAY_EMERALD, DAY_EMERALD, 1.12, 1.38), card_tile("K", DAY_EMERALD, DAY_EMERALD, 1.12, 1.38), card_tile("A ?", DAY_ROSE, DAY_ROSE, 1.12, 1.38)).arrange(RIGHT, buff=0.18).move_to(card.get_center() + DOWN * 0.18)
        d = frosted_dialogue("Mahaveer", "#92400e", "సార్, Ace కూడా కలిపి 16 రాయాలా?", "Most famous card trap in Class 10!", GLASS_AMBER)
        safe_sfx(self, "assets/sfx/boing.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h3, ct3), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(ct3[3].animate.shift(RIGHT * 0.14), rate_func=rate_functions.wiggle, run_time=0.6)
        self.wait_until(te("c03_face_trap"))

        # 04 FACE CARD FIX (Debate Pair)
        self.remove(bg, pill, card, h3, ct3, d)
        bg = make_scene_bg(SCENES_DIR / "debate_pair.jpg")
        card = glass_box(7.85, 3.65, fill=GLASS_MINT, fill_alpha=0.76).move_to(UP * 3.65)
        h4 = te_text("Ace is NOT a Face Card!", size=26, color=DAY_ROSE, weight="BOLD").move_to(card.get_top() + DOWN * 0.48)
        rows4 = VGroup(
            info_row("✓ Face Cards (J, Q, K × 4)  =  12", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 6.8, 0.74, 21),
            info_row("Aces (A × 4 — separate!)  =  4", DAY_ROSE, "#ffe4e6", DAY_ROSE, 6.8, 0.74, 21),
            info_row("Number Cards (2–10 × 4)  =  36   → Total = 52 ✓", DAY_BLUE, "#ffffff", DAY_BLUE, 6.8, 0.74, 20),
        ).arrange(DOWN, buff=0.14).move_to(card.get_center() + DOWN * 0.28)
        d = frosted_dialogue("Mythili", "#9d174d", "12 Face + 4 Aces + 36 Numbers = 52!", "Only Jack, Queen & King have faces!", GLASS_ROSE)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h4, rows4), shift_dir=UP * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(rows4[0], color=DAY_EMERALD, buff=0.05), run_time=0.8)
        self.wait_until(te("c04_face_fix"))

        # 05 BASICS (Adi Left)
        self.remove(bg, pill, card, h4, rows4, d)
        bg = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        card = glass_box(6.15, 4.05, fill=GLASS_MINT, fill_alpha=0.76).move_to(UP * 3.75 + RIGHT * 0.8)
        h5 = te_text("Direct Card Probabilities", size=24, color="#065f46", weight="BOLD").move_to(card.get_top() + DOWN * 0.52)
        rows5 = VGroup(
            info_row("P(Red Card) = 26/52 = 1/2", DAY_ROSE, "#ffe4e6", DAY_ROSE, 5.45, 0.82, 21),
            info_row("P(Spade) = 13/52 = 1/4", DAY_INK, "#f1f5f9", "#475569", 5.45, 0.82, 21),
            info_row("P(Face Card) = 12/52 = 3/13", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.45, 0.82, 21),
        ).arrange(DOWN, buff=0.2).move_to(card.get_center() + DOWN * 0.28)
        d = frosted_dialogue("Adi", "#065f46", "Red = 1/2 • Spade = 1/4 • Face = 3/13!", "Reduce every fraction to lowest terms!", GLASS_MINT)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h5, rows5), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("c05_basics"))

        # 06 COMBOS (Mythili Right)
        self.remove(bg, pill, card, h5, rows5, d)
        bg = make_scene_bg(SCENES_DIR / "mythili_right.jpg")
        card = glass_box(5.75, 4.45, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.45 + LEFT * 1.1)
        h6 = te_text("Exam-Favourite Twists!", size=23, color="#0f2b4c", weight="BOLD").move_to(card.get_top() + DOWN * 0.5)
        rows6 = VGroup(
            info_row("Red Face Card (♥♦ J,Q,K)\n= 6/52  =  3/26", DAY_ROSE, "#ffe4e6", DAY_ROSE, 5.15, 0.98, 20),
            info_row("Black Queen (♠Q, ♣Q)\n= 2/52  =  1/26", DAY_INK, "#f1f5f9", "#475569", 5.15, 0.98, 20),
            info_row("Queen of Hearts (single card!)\n= 1/52", DAY_EMERALD, "#d1fae5", DAY_EMERALD, 5.15, 0.98, 20),
        ).arrange(DOWN, buff=0.18).move_to(card.get_center() + DOWN * 0.28)
        d = frosted_dialogue("Mythili", "#9d174d", "Red Face = 3/26 • Black Q = 1/26 • ♥Q = 1/52!", "Spot the exact suit + face combo!", GLASS_ROSE)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h6, rows6), run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("c06_combos"))

        # 07 NOT A KING (Rama Right)
        self.remove(bg, pill, card, h6, rows6, d)
        bg = make_scene_bg(SCENES_DIR / "rama_right.jpg")
        card = glass_box(6.15, 3.85, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.75 + LEFT * 0.78)
        h7 = te_text("“NOT a King” Shortcut!", size=25, color="#1e40af", weight="BOLD").move_to(card.get_top() + DOWN * 0.52)
        eq7 = te_text("P(Not a King)\n= (52 − 4) / 52\n= 48/52  =  12/13!", size=28, color=DAY_EMERALD, weight="BOLD").move_to(card.get_center() + DOWN * 0.12)
        sub7 = te_text("Same as  1 − 4/52 = 1 − 1/13 = 12/13", size=19, color=DAY_INK, weight="BOLD").move_to(card.get_bottom() + UP * 0.45)
        d = frosted_dialogue("Rama", "#1e40af", "4 Kings తీసేస్తే 48/52 = 12/13!", "Subtract what you DON'T want — fast & safe!", GLASS_SKY)
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, h7, eq7, sub7), shift_dir=RIGHT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(eq7, color=DAY_EMERALD, buff=0.07), run_time=0.8)
        self.wait_until(te("c07_not_card"))

        # 08 QUICK CHECK (Adi Left)
        self.remove(bg, pill, card, h7, eq7, sub7, d)
        bg = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        card = glass_box(6.2, 3.9, fill=GLASS_AMBER, fill_alpha=0.76).move_to(UP * 3.8 + RIGHT * 0.78)
        qh = te_text("మీ వంతు!\nP(Not an Ace) = ?", size=27, color="#92400e", weight="BOLD").move_to(card.get_top() + DOWN * 0.68)
        opts = VGroup(*[outcome_chip(x, False, DAY_INK, 1.45, 0.74, 22) for x in ["1/13", "12/13", "44/52"]]).arrange(RIGHT, buff=0.2).move_to(card.get_center() + DOWN * 0.02)
        ring = Circle(radius=0.46, fill_color="#fef3c7", fill_opacity=0.95, stroke_color="#b45309", stroke_width=5).move_to(card.get_bottom() + UP * 0.65)
        tnum = te_text("3", size=34, color="#92400e", weight="BOLD").move_to(ring)
        d = frosted_dialogue("Adi", "#065f46", "52 Cards లో ఎన్ని Aces ఉంటాయి?", "Subtract them from 52 and simplify!", GLASS_MINT)
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, qh, opts, ring, tnum), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(te("c08_quiz") + 0.3)
        for n in ["2", "1"]:
            safe_sfx(self, "assets/sfx/tick.wav")
            self.wait(0.9)
            self.play(Transform(tnum, te_text(n, size=34, color="#92400e", weight="BOLD").move_to(ring)), run_time=0.15)
        self.wait_until(ts("c08_ans"))
        ans = VGroup(glass_box(5.6, 0.92, fill="#d1fae5", fill_alpha=0.96, border=DAY_EMERALD, stroke_width=2.8, corner_radius=0.22),
                     te_text("✓ (52 − 4)/52 = 48/52 = 12/13!", size=22, color=DAY_EMERALD, weight="BOLD")).move_to(card.get_bottom() + UP * 0.65)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(FadeOut(VGroup(ring, tnum)), safe_fade_in(ans, run_time=0.35), Circumscribe(opts[1], color=DAY_EMERALD, buff=0.06))
        self.wait_until(te("c08_ans"))

        # 09 CLOSE
        self.remove(bg, pill, card, qh, opts, ans, d)
        bg = make_scene_bg(SCENES_DIR / "group_all5.jpg")
        fin = glass_box(7.9, 2.4, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 4.55)
        ft1 = te_text("✓  Playing Cards Mastery Complete!", size=25, color=DAY_EMERALD, weight="BOLD").move_to(fin.get_top() + DOWN * 0.48)
        ft2 = te_text("26 Red • 26 Black • 12 Face • 4 Aces • 36 Numbers", size=21, color=DAY_INK, weight="BOLD", max_width=7.3).move_to(fin.get_center())
        ft3 = te_text("Next Episode: Bags, Marbles & Unknown x!", size=20, color=DAY_BLUE, weight="BOLD", max_width=7.3).move_to(fin.get_bottom() + UP * 0.42)
        d = frosted_dialogue("V R TOGETHER", "#0f2b4c", "Think, discover, and own it.", "We are together.  •  @VRTOGETHER-VRSS", GLASS_MINT, -5.45)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(fin, ft1, ft2, ft3), shift_dir=DOWN * 0.2, run_time=0.5), safe_fade_in(d, run_time=0.45))
        self.wait_until(total_dur)
