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

# Official V R TOGETHER cast poster spellings & accent colors
CAST_ALIASES = {
    "vasishta": "vasista",
    "aadi": "adi",
    "veera": "mahaveer",
}

CAST_STYLE = {
    "vasista":  {"label": "Vasista",  "color": "#38d9ff", "skin": "#c98a5f", "hair": "#1e293b", "shirt": "#10345a", "glasses": True, "beard": True},
    "rama":     {"label": "Rama",     "color": "#60a5fa", "skin": "#d19264", "hair": "#1b1b24", "shirt": "#0f4d3b"},
    "adi":      {"label": "Adi",      "color": "#34d399", "skin": "#c48358", "hair": "#18181b", "shirt": "#34245e", "cap": True},
    "mythili":  {"label": "Mythili",  "color": "#f472b6", "skin": "#d79a6b", "hair": "#251a1d", "shirt": "#594112", "pony": True},
    "mahaveer": {"label": "Mahaveer", "color": "#ffc642", "skin": "#cf8f62", "hair": "#272026", "shirt": "#5d1c2e"},
}


def resolve_name(name: str) -> str:
    low = name.strip().lower()
    return CAST_ALIASES.get(low, low)


def build_character(
    name: str,
    mood: str = "happy",
    radius: float = 0.62,
    assets_dir: str = "assets/characters",
    variant: str = "avatar",
) -> Group:
    """Load real cropped PNG portrait from assets/characters/; fallback to vector rig if absent.

    variant:
      - 'avatar': circular headshot with glowing role ring (default for scenes)
      - 'bust': taller portrait card for intros/outros
    """
    key = resolve_name(name)
    st = CAST_STYLE.get(key, CAST_STYLE["rama"])

    candidates = []
    if variant == "bust":
        candidates.extend([
            Path(assets_dir) / f"{key}_{mood}_bust.png",
            Path(assets_dir) / f"{key}_bust.png",
        ])
    candidates.extend([
        Path(assets_dir) / f"{key}_{mood}.png",
        Path(assets_dir) / f"{key}.png",
    ])

    for png in candidates:
        if png.exists():
            img = ImageMobject(str(png))
            if variant == "bust":
                img.set_height(radius * 3.1)
                frame = RoundedRectangle(
                    width=img.width + 0.14,
                    height=img.height + 0.14,
                    corner_radius=0.22,
                    fill_color="#091324",
                    fill_opacity=1.0,
                    stroke_color=st["color"],
                    stroke_width=4.5,
                ).move_to(img)
                return Group(frame, img)

            img.set_height(radius * 1.92)
            ring = Circle(
                radius=radius,
                fill_color="#091324",
                fill_opacity=0.0,
                stroke_color=st["color"],
                stroke_width=5.0,
            ).move_to(img)
            return Group(img, ring)

    # Zero-crash fallback vector character (only used if PNGs are missing)
    ring = Circle(
        radius=radius, fill_color="#091324", fill_opacity=1.0,
        stroke_color=st["color"], stroke_width=4,
    )
    s = radius / 0.56
    parts = [
        ring,
        Ellipse(width=0.72 * s, height=0.38 * s, fill_color=st["shirt"], fill_opacity=1, stroke_width=0).move_to(DOWN * 0.32 * s),
        Circle(radius=0.30 * s, fill_color=st["skin"], fill_opacity=1, stroke_width=0).move_to(UP * 0.04 * s),
        Arc(radius=0.30 * s, start_angle=0.1, angle=PI - 0.2, color=st["hair"], stroke_width=14 * s).move_to(UP * 0.18 * s),
    ]
    return Group(*parts)


def speak_bounce(scene, mob, run_time: float = 0.45):
    """Energetic talking pop on active character."""
    scene.play(
        mob.animate.scale(1.12).shift(UP * 0.14),
        rate_func=rate_functions.there_and_back,
        run_time=run_time,
    )


def safe_sfx(scene, rel_path: str):
    """Play generated/committed WAV SFX if present; never fail when absent."""
    p = Path(rel_path)
    if p.exists():
        scene.add_sound(str(p))
