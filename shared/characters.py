from pathlib import Path
from manim import (
    Arc,
    Circle,
    Ellipse,
    Group,
    ImageMobject,
    Line,
    RoundedRectangle,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    PI,
    rate_functions,
)

CAST_STYLE = {
    "vasishta": {"color": "#38d9ff", "skin": "#c98a5f", "hair": "#1e293b", "shirt": "#10345a", "glasses": True, "beard": True},
    "rama":     {"color": "#34d399", "skin": "#d19264", "hair": "#1b1b24", "shirt": "#0f4d3b"},
    "mythili":  {"color": "#ffc642", "skin": "#d79a6b", "hair": "#251a1d", "shirt": "#594112", "pony": True},
    "aadi":     {"color": "#a78bfa", "skin": "#c48358", "hair": "#18181b", "shirt": "#34245e", "cap": True},
    "veera":    {"color": "#fb7185", "skin": "#cf8f62", "hair": "#272026", "shirt": "#5d1c2e"},
}


def build_character(
    name: str,
    mood: str = "happy",
    radius: float = 0.56,
    assets_dir: str = "assets/characters",
) -> Group:
    """Load custom PNG sprite if committed; otherwise render expressive flat-vector cast."""
    key = name.lower()
    st = CAST_STYLE.get(key, CAST_STYLE["rama"])
    ring = Circle(
        radius=radius,
        fill_color="#091324",
        fill_opacity=1.0,
        stroke_color=st["color"],
        stroke_width=4,
    )

    for candidate in (Path(assets_dir) / f"{key}_{mood}.png", Path(assets_dir) / f"{key}.png"):
        if candidate.exists():
            img = ImageMobject(str(candidate)).set_height(radius * 1.75).move_to(ring)
            return Group(ring, img)

    s = radius / 0.56
    parts = [ring]
    if st.get("pony"):
        parts.append(
            Circle(radius=0.14 * s, fill_color=st["hair"], fill_opacity=1, stroke_width=0)
            .move_to(RIGHT * 0.34 * s + UP * 0.14 * s)
        )

    shoulders = Ellipse(
        width=0.72 * s, height=0.38 * s, fill_color=st["shirt"], fill_opacity=1, stroke_width=0
    ).move_to(DOWN * 0.32 * s)
    head = Circle(radius=0.30 * s, fill_color=st["skin"], fill_opacity=1, stroke_width=0).move_to(UP * 0.04 * s)
    hair = Arc(
        radius=0.30 * s, start_angle=0.1, angle=PI - 0.2, color=st["hair"], stroke_width=14 * s
    ).move_to(UP * 0.18 * s)
    parts.extend([shoulders, head, hair])

    if st.get("cap"):
        brim = RoundedRectangle(
            width=0.40 * s, height=0.08 * s, corner_radius=0.03 * s,
            fill_color=st["color"], fill_opacity=1, stroke_width=0,
        ).move_to(UP * 0.26 * s + RIGHT * 0.14 * s)
        parts.append(brim)
    if st.get("beard"):
        parts.append(
            Arc(radius=0.22 * s, start_angle=PI + 0.25, angle=PI - 0.5, color="#e2e8f0", stroke_width=9 * s)
            .move_to(DOWN * 0.06 * s)
        )

    eye_l = Circle(radius=0.045 * s, fill_color="#0f172a", fill_opacity=1, stroke_width=0).move_to(
        LEFT * 0.11 * s + UP * 0.06 * s
    )
    eye_r = eye_l.copy().move_to(RIGHT * 0.11 * s + UP * 0.06 * s)
    parts.extend([eye_l, eye_r])

    if st.get("glasses"):
        g_l = Circle(radius=0.095 * s, stroke_color="#f8fafc", stroke_width=2.5 * s).move_to(eye_l)
        g_r = Circle(radius=0.095 * s, stroke_color="#f8fafc", stroke_width=2.5 * s).move_to(eye_r)
        parts.extend([g_l, g_r, Line(g_l.get_right(), g_r.get_left(), stroke_color="#f8fafc", stroke_width=2 * s)])

    if mood == "trap":
        brow_l = Line(LEFT * 0.18 * s + UP * 0.18 * s, LEFT * 0.05 * s + UP * 0.13 * s, color="#111827", stroke_width=2.6 * s)
        brow_r = Line(RIGHT * 0.18 * s + UP * 0.18 * s, RIGHT * 0.05 * s + UP * 0.13 * s, color="#111827", stroke_width=2.6 * s)
        mouth = Ellipse(width=0.14 * s, height=0.11 * s, fill_color="#450a0a", fill_opacity=1, stroke_width=0).move_to(
            DOWN * 0.11 * s
        )
        parts.extend([brow_l, brow_r, mouth])
    elif mood == "aha":
        parts.append(
            Arc(radius=0.11 * s, start_angle=PI + 0.15, angle=PI - 0.3, color="#fef3c7", stroke_width=4.5 * s)
            .move_to(DOWN * 0.10 * s)
        )
    else:
        parts.append(
            Arc(radius=0.10 * s, start_angle=PI + 0.3, angle=PI - 0.6, color="#111827", stroke_width=2.8 * s)
            .move_to(DOWN * 0.09 * s)
        )

    return Group(*parts)


def speak_bounce(scene, mob, run_time: float = 0.45):
    """Energetic talking pop on active character."""
    scene.play(mob.animate.scale(1.12).shift(UP * 0.14), rate_func=rate_functions.there_and_back, run_time=run_time)


def safe_sfx(scene, rel_path: str):
    """Play generated/committed WAV SFX if present; never fail when absent."""
    p = Path(rel_path)
    if p.exists():
        scene.add_sound(str(p))
