from pathlib import Path
from manim import (
    FadeIn,
    RoundedRectangle,
    Text,
    VGroup,
    UP,
    ORIGIN,
)

# Unified V R TOGETHER Palette (matches vr-together-lessons)
BG = "#060b16"
CARD = "#0e1b31"
CARD2 = "#091324"
CYAN = "#38d9ff"    # Vasishta / Structure
AMBER = "#ffc642"   # Brand Pill / Aha! / Mythili
GREEN = "#34d399"   # Verified Truth / Rama
CORAL = "#fb7185"   # Intuition Trap / Veera
VIOLET = "#a78bfa"  # Cricket Analogy / Aadi
TEXT = "#f4f8ff"
MUTED = "#a9bed8"

TELUGU_FONT = "Noto Sans Telugu"
BRAND_TAG = "V R TOGETHER • THINK • DISCOVER • GROW"
CLOSING_LINE = "Think, discover, and own it. We are together."

# 9:16 mobile safe zone inside frame_width=9.0, frame_height=16.0
# Avoids Shorts/Reels top chrome, bottom caption bar, and right icon column
SAFE_9X16_MAX_W = 6.8
SAFE_9X16_SHIFT_X = -0.35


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
        line_spacing=1.28,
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
