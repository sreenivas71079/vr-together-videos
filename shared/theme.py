from pathlib import Path
from manim import (
    FadeIn,
    ImageMobject,
    RoundedRectangle,
    Text,
    VGroup,
    UP,
    ORIGIN,
)

# Unified V R TOGETHER Palette (Dark-Navy fallback + Daylight Frosted Glass Cinema)
BG = "#060b16"
CARD = "#0e1b31"
CARD2 = "#091324"
CYAN = "#38d9ff"
AMBER = "#ffc642"
GREEN = "#34d399"
CORAL = "#fb7185"
VIOLET = "#a78bfa"
TEXT = "#f4f8ff"
MUTED = "#a9bed8"

# High-contrast daylight inks for 64–72% translucent light-pastel frosted glass cards
DAY_INK = "#0b1b30"
DAY_SUB = "#163354"
DAY_EMERALD = "#065f46"
DAY_ROSE = "#9f1239"
DAY_BLUE = "#1d4ed8"
DAY_AMBER_PILL = "#f5b82e"

# Soft pastel glass fills
GLASS_CREAM = "#fffdf5"
GLASS_SKY = "#f0f9ff"
GLASS_MINT = "#f0fdf4"
GLASS_ROSE = "#fff1f2"
GLASS_AMBER = "#fffbeb"

TELUGU_FONT = "Noto Sans Telugu"
BRAND_TAG = "V R TOGETHER • THINK • DISCOVER • GROW"
CLOSING_LINE = "Think, discover, and own it. We are together."

# 9:16 mobile safe zone inside frame_width=9.0, frame_height=16.0
SAFE_9X16_MAX_W = 7.4
SAFE_9X16_SHIFT_X = 0.0


def te_text(
    content: str,
    size: int = 34,
    color: str = TEXT,
    weight: str = "NORMAL",
    max_width: float | None = None,
) -> Text:
    """Safe Telugu + English Pango text helper."""
    mob = Text(
        content,
        font=TELUGU_FONT,
        font_size=size,
        color=color,
        weight=weight,
        line_spacing=1.26,
    )
    if max_width is not None and mob.width > max_width:
        mob.scale_to_fit_width(max_width)
    return mob


def safe_fade_in(mob, shift_dir=UP * 0.18, run_time: float = 0.5):
    """Use FadeIn instead of Write so Telugu conjuncts/ottulu never split."""
    return FadeIn(mob, shift=shift_dir, run_time=run_time)


def card_box(
    width: float,
    height: float,
    stroke_color: str = CYAN,
    fill: str = CARD,
    stroke_width: float = 3.0,
) -> RoundedRectangle:
    return RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.22,
        fill_color=fill,
        fill_opacity=0.96,
        stroke_color=stroke_color,
        stroke_opacity=0.82,
        stroke_width=stroke_width,
    )


def glass_box(
    width: float,
    height: float,
    fill: str = GLASS_CREAM,
    fill_alpha: float = 0.66,
    border: str = "#ffffff",
    border_alpha: float = 0.92,
    stroke_width: float = 2.6,
    corner_radius: float = 0.28,
) -> RoundedRectangle:
    """Frosted light-pastel glass card (~64–70% opaque) with crisp white highlight edge."""
    return RoundedRectangle(
        width=width,
        height=height,
        corner_radius=corner_radius,
        fill_color=fill,
        fill_opacity=fill_alpha,
        stroke_color=border,
        stroke_opacity=border_alpha,
        stroke_width=stroke_width,
    )


def make_scene_bg(path: str | Path, frame_w: float = 9.0, frame_h: float = 16.0) -> ImageMobject:
    """Cover-fit full-bleed natural background scene for 9:16 or 16:9."""
    bg = ImageMobject(str(path))
    bg.set_height(frame_h)
    if bg.width < frame_w:
        bg.set_width(frame_w)
    bg.move_to(ORIGIN)
    return bg


def day_pill(label: str = "V R TOGETHER • CH 14 PROBABILITY", max_width: float = 6.2) -> VGroup:
    """Warm amber top pill tuned for bright outdoor natural backgrounds."""
    txt = te_text(label, size=19, color="#102033", weight="BOLD")
    bg = RoundedRectangle(
        width=txt.width + 0.56,
        height=txt.height + 0.28,
        corner_radius=0.30,
        fill_color=DAY_AMBER_PILL,
        fill_opacity=0.95,
        stroke_color="#fff7db",
        stroke_opacity=0.95,
        stroke_width=2.0,
    )
    grp = VGroup(bg, txt.move_to(ORIGIN))
    if grp.width > max_width:
        grp.scale_to_fit_width(max_width)
    return grp


def name_chip(label: str, color: str = "#0f2b4c") -> VGroup:
    t = te_text(label.upper(), size=17, color="#ffffff", weight="BOLD")
    b = RoundedRectangle(
        width=t.width + 0.44,
        height=t.height + 0.16,
        corner_radius=0.22,
        fill_color=color,
        fill_opacity=0.92,
        stroke_width=0,
    )
    return VGroup(b, t.move_to(ORIGIN))


def brand_pill(label: str = "V R TOGETHER • CH 14", max_width: float = 5.4) -> VGroup:
    txt = te_text(label, size=20, color=BG, weight="BOLD")
    bg = RoundedRectangle(
        width=txt.width + 0.55,
        height=txt.height + 0.28,
        corner_radius=0.28,
        fill_color=AMBER,
        fill_opacity=1.0,
        stroke_width=0,
    )
    grp = VGroup(bg, txt.move_to(ORIGIN))
    if grp.width > max_width:
        grp.scale_to_fit_width(max_width)
    return grp


def asset_exists(rel_path: str) -> bool:
    return Path(rel_path).exists()
