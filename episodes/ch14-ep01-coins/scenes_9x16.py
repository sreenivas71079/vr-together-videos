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
    data = json.loads((EP_DIR / "voice_timings.json").read_text(encoding="utf-8"))
    return {it["id"]: it for it in data["lines"]}, float(data["total_duration"])


def coin_disc(label: str, fill: str = "#f59e0b", stroke: str = "#fff7db", txt_col: str = "#102033", r: float = 0.42) -> VGroup:
    return VGroup(
        Circle(radius=r, fill_color=fill, fill_opacity=0.96, stroke_color=stroke, stroke_width=3.2),
        te_text(label, size=int(r * 62), color=txt_col, weight="BOLD"),
    )


def frosted_dialogue(speaker: str, chip_col: str, te_line: str, en_line: str, fill: str = GLASS_CREAM, y_pos: float = -5.4) -> Group:
    box = glass_box(8.0, 2.25, fill=fill, fill_alpha=0.72, border="#ffffff", border_alpha=0.94).move_to(UP * y_pos)
    chip = name_chip(speaker, color=chip_col).move_to(box.get_top() + LEFT * 2.35)
    te = te_text(te_line, size=23, color=DAY_INK, weight="BOLD", max_width=7.35).move_to(box.get_center() + UP * 0.17)
    en = te_text(en_line, size=18, color=DAY_EMERALD, weight="BOLD", max_width=7.35).move_to(box.get_bottom() + UP * 0.36)
    return Group(box, chip, te, en)


def outcome_chip(text_val: str, active: bool = False, accent: str = DAY_EMERALD, w: float = 1.68, h: float = 0.80, fsize: int = 23) -> VGroup:
    return VGroup(
        glass_box(
            w, h,
            fill="#d1fae5" if (active and accent == DAY_EMERALD) else ("#fef3c7" if active else "#ffffff"),
            fill_alpha=0.95 if active else 0.82,
            border=accent if active else "#94a3b8",
            stroke_width=3.0 if active else 2.0,
            corner_radius=0.18,
        ),
        te_text(text_val, size=fsize, color=accent if active else DAY_INK, weight="BOLD"),
    )


class CoinsMastery9x16(Scene):
    """Ch 14 • Episode 01: Complete Coins Mastery (1, 2 & 3 Coins) in locked banyan park."""

    def wait_until(self, target_sec: float):
        rem = target_sec - self.time
        if rem > 0.02:
            self.wait(rem)

    def push_until(self, bg_mob, target_sec: float, scale_factor: float = 1.032):
        # Static hold keeps 3m+ renders super fast (<60s) and crisp on free CI runners.
        self.wait_until(target_sec)

    def construct(self):
        lines, total_dur = load_timings()
        t_start = lambda k: float(lines[k]["actual_start"])
        t_end = lambda k: float(lines[k]["actual_end"])

        pill = day_pill("V R TOGETHER • CH 14 • EP 01 COINS").move_to(UP * 6.55)

        # ==============================================================
        # BEAT 01 — INTRO (Vasista Center)
        # ==============================================================
        bg = make_scene_bg(SCENES_DIR / "vasista_center.jpg")
        hero = glass_box(7.35, 1.85, fill=GLASS_SKY, fill_alpha=0.72).move_to(UP * 4.85)
        h_t = te_text("COINS MASTERY\n1 Coin  •  2 Coins  •  3 Coins", size=31, color="#0f2b4c", weight="BOLD", max_width=6.8).move_to(hero)
        d = frosted_dialogue(
            "Vasista Sir", "#0f2b4c",
            "క్రికెట్ టాస్‌తో కాయిన్ ప్రాబబిలిటీ నేర్చుకుందాం!",
            "One clear episode — zero fear in exams!",
            fill=GLASS_CREAM, y_pos=-5.25,
        )
        self.add(bg, pill, hero, h_t, d)
        safe_sfx(self, "assets/sfx/coin.wav")
        self.push_until(bg, t_end("b01_intro"), 1.04)

        # ==============================================================
        # BEAT 02 — FORMULA + 1 COIN (Vasista Left Explaining)
        # ==============================================================
        self.remove(bg, pill, hero, h_t, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.2, 4.25, fill=GLASS_SKY, fill_alpha=0.74).move_to(UP * 3.55 + RIGHT * 0.85)
        f_txt = te_text("P(E) = కోరుకున్నవి / మొత్తం", size=24, color=DAY_BLUE, weight="BOLD", max_width=5.6).move_to(card.get_top() + DOWN * 0.56)
        c_h = coin_disc("H", "#f59e0b", "#fff7db", "#102033", 0.50).move_to(card.get_center() + LEFT * 1.15 + UP * 0.35)
        c_t = coin_disc("T", "#0284c7", "#e0f2fe", "#ffffff", 0.50).move_to(card.get_center() + RIGHT * 1.15 + UP * 0.35)
        l_n = te_text("1 Coin  →  S = { H, T }   n(S) = 2", size=22, color=DAY_INK, weight="BOLD", max_width=5.6).move_to(card.get_center() + DOWN * 0.55)
        l_p = te_text("P(H) = 1/2 = 0.5 = 50%   •   P(T) = 1/2", size=21, color=DAY_EMERALD, weight="BOLD", max_width=5.7).move_to(card.get_bottom() + UP * 0.55)
        d = frosted_dialogue(
            "Vasista Sir", "#0f2b4c",
            "కోరుకున్న అవకాశాలు / మొత్తం అవకాశాలు!",
            "1 Coin has only 2 equal outcomes: H or T",
            fill=GLASS_MINT,
        )
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, f_txt, c_h, c_t, l_n, l_p), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(c_h.animate.shift(UP * 0.34), c_t.animate.shift(UP * 0.34), rate_func=rate_functions.there_and_back, run_time=0.7)
        self.push_until(bg, t_end("b02_one_coin"), 1.032)

        # ==============================================================
        # BEAT 03 — SURE & IMPOSSIBLE EVENTS (Rama Right)
        # ==============================================================
        self.remove(bg, pill, card, f_txt, c_h, c_t, l_n, l_p, d)
        bg = make_scene_bg(SCENES_DIR / "rama_right.jpg")
        card = glass_box(6.15, 4.15, fill=GLASS_SKY, fill_alpha=0.74).move_to(UP * 3.65 + LEFT * 0.78)
        r_h = te_text("Sure vs Impossible Event", size=25, color="#1e40af", weight="BOLD", max_width=5.6).move_to(card.get_top() + DOWN * 0.52)
        b_sure = VGroup(
            glass_box(5.4, 1.0, fill="#d1fae5", fill_alpha=0.95, border=DAY_EMERALD, stroke_width=2.6, corner_radius=0.2),
            te_text("H లేదా T రావడం = 2/2 = 1  (Sure!)", size=22, color=DAY_EMERALD, weight="BOLD", max_width=5.0),
        ).move_to(card.get_center() + UP * 0.52)
        b_imp = VGroup(
            glass_box(5.4, 1.0, fill="#ffe4e6", fill_alpha=0.95, border=DAY_ROSE, stroke_width=2.6, corner_radius=0.2),
            te_text("6 రావడం = 0/2 = 0  (Impossible!)", size=22, color=DAY_ROSE, weight="BOLD", max_width=5.0),
        ).move_to(card.get_center() + DOWN * 0.62)
        bar_lbl = te_text("ఎప్పుడూ:  0  ≤  P(E)  ≤  1", size=24, color=DAY_INK, weight="BOLD").move_to(card.get_bottom() + UP * 0.45)
        d = frosted_dialogue(
            "Rama", "#1e40af",
            "ఖచ్చితంగా జరిగితే 1 • అసాధ్యమైతే 0!",
            "Probability always stays between 0 and 1!",
            fill=GLASS_SKY,
        )
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, r_h, b_sure, b_imp, bar_lbl), shift_dir=RIGHT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(b_sure, color=DAY_EMERALD, buff=0.05), run_time=0.75)
        self.play(Circumscribe(b_imp, color=DAY_ROSE, buff=0.05), run_time=0.75)
        self.push_until(bg, t_end("b03_sure_imp"), 1.032)

        # ==============================================================
        # BEAT 04 — 2 COINS TRAP (Mahaveer Left)
        # ==============================================================
        self.remove(bg, pill, card, r_h, b_sure, b_imp, bar_lbl, d)
        bg = make_scene_bg(SCENES_DIR / "mahaveer_left.jpg")
        card = glass_box(6.15, 3.05, fill=GLASS_AMBER, fill_alpha=0.74).move_to(UP * 3.7 + RIGHT * 0.85)
        mh = te_text("2 Coins లో 3 రిజల్ట్సే కదా?", size=25, color="#92400e", weight="BOLD", max_width=5.6).move_to(card.get_top() + DOWN * 0.52)
        mrow = VGroup(outcome_chip("HH", False, DAY_INK, 1.5), outcome_chip("HT", True, DAY_ROSE, 1.5), outcome_chip("TT", False, DAY_INK, 1.5)).arrange(RIGHT, buff=0.25).move_to(card.get_center() + DOWN * 0.05)
        mq = te_text("మరి ఒక్కోదానికి 1/3 కాదా సార్?", size=24, color=DAY_ROSE, weight="BOLD", max_width=5.5).move_to(card.get_bottom() + UP * 0.45)
        d = frosted_dialogue(
            "Mahaveer", "#92400e",
            "రెండు coins వేస్తే HH, HT, TT — 1/3 ఆ?",
            "Almost everyone thinks this at first — watch why not!",
            fill=GLASS_AMBER,
        )
        safe_sfx(self, "assets/sfx/boing.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, mh, mrow, mq), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(mrow[1].animate.shift(RIGHT * 0.14), rate_func=rate_functions.wiggle, run_time=0.6)
        self.push_until(bg, t_end("b04_two_trap"), 1.032)

        # ==============================================================
        # BEAT 05 — 2 COINS TREE DIAGRAM (Mahaveer + Mythili Two-Shot!)
        # ==============================================================
        self.remove(bg, pill, card, mh, mrow, mq, d)
        bg = make_scene_bg(SCENES_DIR / "debate_pair.jpg")
        card = glass_box(7.9, 3.85, fill=GLASS_MINT, fill_alpha=0.76).move_to(UP * 3.55)
        th = te_text("Coin 1  ×  Coin 2  →  n(S) = 4  (HT ≠ TH!)", size=24, color=DAY_EMERALD, weight="BOLD", max_width=7.3).move_to(card.get_top() + DOWN * 0.46)

        # Clean tree branches
        c1_h = coin_disc("H", "#f59e0b", "#fff7db", "#102033", 0.34).move_to(card.get_center() + LEFT * 2.0 + UP * 0.55)
        c1_t = coin_disc("T", "#0284c7", "#e0f2fe", "#ffffff", 0.34).move_to(card.get_center() + RIGHT * 2.0 + UP * 0.55)
        leaves = VGroup(
            outcome_chip("HH", False, DAY_INK, 1.38, 0.72, 23).move_to(card.get_bottom() + LEFT * 2.75 + UP * 0.72),
            outcome_chip("HT", True, DAY_EMERALD, 1.38, 0.72, 23).move_to(card.get_bottom() + LEFT * 0.95 + UP * 0.72),
            outcome_chip("TH", True, DAY_EMERALD, 1.38, 0.72, 23).move_to(card.get_bottom() + RIGHT * 0.95 + UP * 0.72),
            outcome_chip("TT", False, DAY_INK, 1.38, 0.72, 23).move_to(card.get_bottom() + RIGHT * 2.75 + UP * 0.72),
        )
        branches = VGroup(
            Line(c1_h.get_bottom(), leaves[0].get_top(), color="#475569", stroke_width=3),
            Line(c1_h.get_bottom(), leaves[1].get_top(), color=DAY_EMERALD, stroke_width=4),
            Line(c1_t.get_bottom(), leaves[2].get_top(), color=DAY_EMERALD, stroke_width=4),
            Line(c1_t.get_bottom(), leaves[3].get_top(), color="#475569", stroke_width=3),
        )
        d = frosted_dialogue(
            "Mythili", "#9d174d",
            "ఆగు Mahaveer! మొదటి Coin & రెండో Coin వేర్వేరు!",
            "S = { HH, HT, TH, TT }  →  4 equally likely outcomes",
            fill=GLASS_ROSE,
        )
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, th, c1_h, c1_t, branches, leaves), shift_dir=UP * 0.2, run_time=0.55), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(leaves[1:3], color=DAY_EMERALD, buff=0.07), run_time=0.95)
        self.push_until(bg, t_end("b05_two_split"), 1.032)

        # ==============================================================
        # BEAT 06 — 2 COINS EXACT CASES (Mythili Right)
        # ==============================================================
        self.remove(bg, pill, card, th, c1_h, c1_t, branches, leaves, d)
        bg = make_scene_bg(SCENES_DIR / "mythili_right.jpg")
        card = glass_box(5.65, 4.7, fill=GLASS_SKY, fill_alpha=0.75).move_to(UP * 3.35 + LEFT * 1.15)
        eh = te_text("2 Coins • S = {HH, HT, TH, TT}", size=21, color="#0f2b4c", weight="BOLD", max_width=5.15).move_to(card.get_top() + DOWN * 0.5)
        r1 = VGroup(glass_box(5.05, 0.98, fill="#ffffff", fill_alpha=0.92, border="#94a3b8", stroke_width=2.2, corner_radius=0.18),
                    te_text("2 Heads {HH}  =  1/4", size=23, color=DAY_BLUE, weight="BOLD", max_width=4.7)).move_to(card.get_center() + UP * 0.65)
        r2 = VGroup(glass_box(5.05, 0.98, fill="#d1fae5", fill_alpha=0.95, border=DAY_EMERALD, stroke_width=2.6, corner_radius=0.18),
                    te_text("Exactly 1H {HT,TH} = 2/4 = 1/2", size=21, color=DAY_EMERALD, weight="BOLD", max_width=4.7)).move_to(card.get_center() + DOWN * 0.45)
        r3 = VGroup(glass_box(5.05, 0.98, fill="#ffe4e6", fill_alpha=0.92, border=DAY_ROSE, stroke_width=2.2, corner_radius=0.18),
                    te_text("No Head {TT}  =  1/4", size=23, color=DAY_ROSE, weight="BOLD", max_width=4.7)).move_to(card.get_center() + DOWN * 1.55)
        d = frosted_dialogue(
            "Mythili", "#9d174d",
            "సరిగ్గా 2H = 1/4  •  సరిగ్గా 1H = 1/2!",
            "Always count from the 4 equal outcomes!",
            fill=GLASS_ROSE,
        )
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, eh, r1, r2, r3), run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(r2, color=DAY_EMERALD, buff=0.05), run_time=0.8)
        self.push_until(bg, t_end("b06_two_exact"), 1.032)

        # ==============================================================
        # BEAT 07 — AT LEAST vs AT MOST (Vasista Left Explaining)
        # ==============================================================
        self.remove(bg, pill, card, eh, r1, r2, r3, d)
        bg = make_scene_bg(SCENES_DIR / "vasista_explain_left.jpg")
        card = glass_box(6.25, 4.45, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 3.55 + RIGHT * 0.85)
        ah = te_text("ఎగ్జామ్‌లో కీలక పదాలు!", size=25, color="#0f2b4c", weight="BOLD").move_to(card.get_top() + DOWN * 0.5)
        al_box = VGroup(
            glass_box(5.65, 1.35, fill="#d1fae5", fill_alpha=0.95, border=DAY_EMERALD, stroke_width=2.6, corner_radius=0.2),
            te_text("కనీసం 1 Head (At least 1)\n= 1 లేదా 2 Heads\n{HH, HT, TH}  →  3/4", size=20, color=DAY_EMERALD, weight="BOLD", max_width=5.25),
        ).move_to(card.get_center() + UP * 0.55)
        am_box = VGroup(
            glass_box(5.65, 1.35, fill="#fef3c7", fill_alpha=0.95, border="#b45309", stroke_width=2.6, corner_radius=0.2),
            te_text("గరిష్టంగా 1 Head (At most 1)\n= 0 లేదా 1 Head మాత్రమే\n{HT, TH, TT}  →  3/4", size=20, color="#92400e", weight="BOLD", max_width=5.25),
        ).move_to(card.get_center() + DOWN * 1.15)
        d = frosted_dialogue(
            "Vasista Sir", "#0f2b4c",
            "At least = అంతకంటే ఎక్కువ • At most = అంతకంటే తక్కువ!",
            "Once you read these words clearly, 2 marks are yours!",
            fill=GLASS_MINT,
        )
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, ah, al_box, am_box), shift_dir=LEFT * 0.2, run_time=0.5), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(al_box, color=DAY_EMERALD, buff=0.05), run_time=0.8)
        self.wait(1.2)
        self.play(Circumscribe(am_box, color="#b45309", buff=0.05), run_time=0.8)
        self.push_until(bg, t_end("b07_atleast_most"), 1.032)

        # ==============================================================
        # BEAT 08 — 3 COINS & n(S) = 2^n (Adi Left)
        # ==============================================================
        self.remove(bg, pill, card, ah, al_box, am_box, d)
        bg = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        card = glass_box(6.25, 4.15, fill=GLASS_MINT, fill_alpha=0.76).move_to(UP * 3.75 + RIGHT * 0.78)
        sh = te_text("Shortcut:  n Coins  →  n(S) = 2ⁿ", size=24, color=DAY_EMERALD, weight="BOLD", max_width=5.7).move_to(card.get_top() + DOWN * 0.48)
        pwr = te_text("1 Coin = 2   |   2 Coins = 4   |   3 Coins = 8", size=20, color="#0f2b4c", weight="BOLD", max_width=5.7).move_to(card.get_top() + DOWN * 1.02)
        octets = ["HHH", "HHT", "HTH", "THH", "HTT", "THT", "TTH", "TTT"]
        grid8 = VGroup(*[outcome_chip(x, False, DAY_EMERALD, 1.28, 0.80, 21) for x in octets]).arrange_in_grid(rows=2, cols=4, buff=0.18).move_to(card.get_center() + DOWN * 0.48)
        d = frosted_dialogue(
            "Adi", "#065f46",
            "3 Coins = 2³ = 8 సమాన దారులు!",
            "Notice the clean pattern: 3H → 2H → 1H → 0H!",
            fill=GLASS_MINT,
        )
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, sh, pwr, grid8), shift_dir=LEFT * 0.2, run_time=0.5), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(grid8, color=DAY_EMERALD, buff=0.06), run_time=0.85)
        self.push_until(bg, t_end("b08_three_coins"), 1.032)

        # ==============================================================
        # BEAT 09 — 3 COINS WORKED QUESTIONS (Mythili Right)
        # ==============================================================
        self.remove(bg, pill, card, sh, pwr, grid8, d)
        bg = make_scene_bg(SCENES_DIR / "mythili_right.jpg")
        card = glass_box(5.75, 4.75, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.35 + LEFT * 1.12)
        q3h = te_text("3 Coins • Board Exam Questions", size=22, color="#0f2b4c", weight="BOLD", max_width=5.2).move_to(card.get_top() + DOWN * 0.48)
        q_rows = VGroup(
            VGroup(glass_box(5.2, 1.05, fill="#fef3c7", fill_alpha=0.95, border="#b45309", stroke_width=2.5, corner_radius=0.18),
                   te_text("All Same {HHH, TTT}\n2/8  =  1/4", size=20, color="#92400e", weight="BOLD")),
            VGroup(glass_box(5.2, 1.05, fill="#ffffff", fill_alpha=0.94, border=DAY_BLUE, stroke_width=2.5, corner_radius=0.18),
                   te_text("Exactly 2H {HHT, HTH, THH}\n3/8", size=20, color=DAY_BLUE, weight="BOLD")),
            VGroup(glass_box(5.2, 1.05, fill="#d1fae5", fill_alpha=0.95, border=DAY_EMERALD, stroke_width=2.5, corner_radius=0.18),
                   te_text("At least 2H (2 or 3 Heads)\n4/8  =  1/2", size=20, color=DAY_EMERALD, weight="BOLD")),
        ).arrange(DOWN, buff=0.22).move_to(card.get_center() + DOWN * 0.32)
        d = frosted_dialogue(
            "Mythili", "#9d174d",
            "అన్నీ ఒకేలా = 1/4 • సరిగ్గా 2H = 3/8!",
            "At least 2 Heads = 4/8 = 1/2 — super clean!",
            fill=GLASS_ROSE,
        )
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, q3h, q_rows), run_time=0.5), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(q_rows[2], color=DAY_EMERALD, buff=0.05), run_time=0.8)
        self.push_until(bg, t_end("b09_three_qs"), 1.032)

        # ==============================================================
        # BEAT 10 — SMART SHORTCUT: 1 - P(none) (Rama Right)
        # ==============================================================
        self.remove(bg, pill, card, q3h, q_rows, d)
        bg = make_scene_bg(SCENES_DIR / "rama_right.jpg")
        card = glass_box(6.15, 3.85, fill=GLASS_SKY, fill_alpha=0.76).move_to(UP * 3.75 + LEFT * 0.78)
        tr_h = te_text("Smart Trick • Complement!", size=25, color="#1e40af", weight="BOLD").move_to(card.get_top() + DOWN * 0.55)
        tr_eq = te_text("P(at least 1 Head)\n=  1  −  P(no Head)\n=  1  −  1/8   =   7/8!", size=27, color=DAY_EMERALD, weight="BOLD", max_width=5.5).move_to(card.get_center() + DOWN * 0.15)
        tr_sub = te_text("Works even for 5 or 10 coins!", size=20, color=DAY_INK, weight="BOLD").move_to(card.get_bottom() + UP * 0.45)
        d = frosted_dialogue(
            "Rama", "#1e40af",
            "ఏడు లెక్కపెట్టక్కర్లేదు — 1 − 1/8 = 7/8!",
            "Subtract the one case {TTT} with zero Heads!",
            fill=GLASS_SKY,
        )
        safe_sfx(self, "assets/sfx/pop.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, tr_h, tr_eq, tr_sub), shift_dir=RIGHT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.play(Circumscribe(tr_eq, color=DAY_EMERALD, buff=0.08), Flash(tr_eq.get_center(), color="#34d399"), run_time=0.85)
        self.push_until(bg, t_end("b10_shortcut"), 1.032)

        # ==============================================================
        # BEAT 11 — YOUR TURN: QUICK CHECK (Adi Left)
        # ==============================================================
        self.remove(bg, pill, card, tr_h, tr_eq, tr_sub, d)
        bg = make_scene_bg(SCENES_DIR / "adi_left.jpg")
        card = glass_box(6.25, 4.0, fill=GLASS_AMBER, fill_alpha=0.76).move_to(UP * 3.8 + RIGHT * 0.78)
        qh = te_text("మీ వంతు!\n3 Coins లో సరిగ్గా 1 Head?", size=26, color="#92400e", weight="BOLD", max_width=5.7).move_to(card.get_top() + DOWN * 0.72)
        hints = VGroup(*[outcome_chip(x, False, DAY_INK, 1.38, 0.72, 22) for x in ["1/8", "3/8", "1/2"]]).arrange(RIGHT, buff=0.22).move_to(card.get_center() + DOWN * 0.05)
        ring = Circle(radius=0.46, fill_color="#fef3c7", fill_opacity=0.95, stroke_color="#b45309", stroke_width=5).move_to(card.get_bottom() + UP * 0.65)
        tnum = te_text("3", size=34, color="#92400e", weight="BOLD").move_to(ring)
        d = frosted_dialogue(
            "Adi", "#065f46",
            "సరిగ్గా 1 Head వచ్చే జట్లు లెక్కపెట్టండి!",
            "Count them in your head before the timer ends!",
            fill=GLASS_MINT,
        )
        self.add(bg, pill)
        self.play(safe_fade_in(Group(card, qh, hints, ring, tnum), shift_dir=LEFT * 0.2, run_time=0.45), safe_fade_in(d, run_time=0.4))
        self.wait_until(t_end("b11_quiz") + 0.3)
        for n in ["2", "1"]:
            safe_sfx(self, "assets/sfx/tick.wav")
            self.wait(0.9)
            self.play(Transform(tnum, te_text(n, size=34, color="#92400e", weight="BOLD").move_to(ring)), run_time=0.15)
        self.wait_until(t_start("b11_ans"))

        ans = VGroup(
            glass_box(5.65, 0.95, fill="#d1fae5", fill_alpha=0.96, border=DAY_EMERALD, stroke_width=2.8, corner_radius=0.22),
            te_text("✓ {HTT, THT, TTH}  →  3/8!", size=24, color=DAY_EMERALD, weight="BOLD"),
        ).move_to(card.get_bottom() + UP * 0.65)
        safe_sfx(self, "assets/sfx/ding.wav")
        self.play(FadeOut(VGroup(ring, tnum)), safe_fade_in(ans, run_time=0.35), Circumscribe(hints[1], color=DAY_EMERALD, buff=0.06))
        self.push_until(bg, t_end("b11_ans"), 1.032)

        # ==============================================================
        # BEAT 12 — COURAGE CLOSING (All 5 Together!)
        # ==============================================================
        self.remove(bg, pill, card, qh, hints, ans, d)
        bg = make_scene_bg(SCENES_DIR / "group_all5.jpg")
        fin = glass_box(7.9, 2.45, fill=GLASS_CREAM, fill_alpha=0.76).move_to(UP * 4.55)
        ft1 = te_text("✓  Coins Mastery Complete!", size=25, color=DAY_EMERALD, weight="BOLD").move_to(fin.get_top() + DOWN * 0.48)
        ft2 = te_text("n(S) = 2ⁿ  •  P(E) = n(E)/n(S)  •  1 − P(none)", size=22, color=DAY_INK, weight="BOLD", max_width=7.3).move_to(fin.get_center() + DOWN * 0.02)
        ft3 = te_text("Next Episode: Dice Mastery (1 & 2 Dice — 8 Marks!)", size=20, color=DAY_BLUE, weight="BOLD", max_width=7.3).move_to(fin.get_bottom() + UP * 0.42)
        d = frosted_dialogue(
            "V R TOGETHER", "#0f2b4c",
            "Think, discover, and own it.",
            "We are together.  •  @VRTOGETHER-VRSS",
            fill=GLASS_MINT, y_pos=-5.45,
        )
        safe_sfx(self, "assets/sfx/ding.wav")
        self.add(bg, pill)
        self.play(safe_fade_in(Group(fin, ft1, ft2, ft3), shift_dir=DOWN * 0.2, run_time=0.5), safe_fade_in(d, run_time=0.45))
        self.play(Circumscribe(ft1, color=DAY_EMERALD, buff=0.07), run_time=0.85)
        self.push_until(bg, total_dur, 1.045)
