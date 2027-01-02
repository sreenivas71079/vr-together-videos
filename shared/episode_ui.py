"""Reusable voice-building and Manim frosted-glass scene helpers shared by all
Ch 14 Probability episodes (and future chapters). Zero image credits!
"""
import asyncio
import json
import subprocess
from pathlib import Path

from manim import (
    Circle,
    Dot,
    Group,
    RoundedRectangle,
    Scene,
    VGroup,
    DOWN,
    LEFT,
    RIGHT,
    UP,
)

from shared.theme import (
    DAY_EMERALD,
    DAY_INK,
    GLASS_CREAM,
    glass_box,
    name_chip,
    te_text,
)
from shared.tts_rules import apply_tenglish_sandhi

VOICE_PROFILES = {
    "vasista":  {"voice": "te-IN-MohanNeural",  "rate": "-6%", "pitch": "-5Hz"},
    "mahaveer": {"voice": "te-IN-MohanNeural",  "rate": "+5%", "pitch": "+13Hz"},
    "mythili":  {"voice": "te-IN-ShrutiNeural", "rate": "+3%", "pitch": "+7Hz"},
    "adi":      {"voice": "te-IN-MohanNeural",  "rate": "+6%", "pitch": "+6Hz"},
    "rama":     {"voice": "te-IN-MohanNeural",  "rate": "+0%", "pitch": "+2Hz"},
}


def probe_duration(path: Path) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True,
    ).strip())


def fmt_srt(sec: float) -> str:
    ms = int(round((sec - int(sec)) * 1000))
    return f"{int(sec)//3600:02d}:{(int(sec)//60)%60:02d}:{int(sec)%60:02d},{ms:03d}"


def build_episode_voice(ep_dir: Path, lines: list[dict], default_gap: float = 0.5):
    """Synthesize multi-character Telugu-script Tenglish lines via edge-tts + assemble audio_9x16.m4a."""
    import edge_tts

    clips_dir = ep_dir / "voice_clips"
    clips_dir.mkdir(parents=True, exist_ok=True)

    async def synth_all():
        items = []
        for line in lines:
            prof = VOICE_PROFILES[line["speaker"]]
            spoken = apply_tenglish_sandhi(line["text"])
            mp3 = clips_dir / f"{line['id']}.mp3"
            comm = edge_tts.Communicate(spoken, prof["voice"], rate=prof["rate"], pitch=prof["pitch"])
            await comm.save(str(mp3))
            dur = probe_duration(mp3)
            items.append({**line, "spoken_text": spoken, "path": str(mp3), "duration": round(dur, 3)})
            print(f"OK {line['id']:16s} ({line['speaker']:8s}): {dur:5.2f}s")
        return items

    items = asyncio.run(synth_all())

    cursor = 0.25
    placed = []
    for it in items:
        st = round(cursor, 2)
        en = round(st + it["duration"], 2)
        placed.append({**it, "actual_start": st, "actual_end": en})
        cursor = en + float(it.get("gap_after", default_gap))

    total_dur = round(cursor + 1.0, 2)
    print(f"=== TOTAL {ep_dir.name}: {total_dur:.2f}s ({total_dur/60:.2f} min) ===")

    inputs = ["-f", "lavfi", "-t", f"{total_dur:.2f}", "-i", "anullsrc=r=44100:cl=mono"]
    filters, labels = [], ["[0:a]"]
    for i, it in enumerate(placed, start=1):
        inputs.extend(["-i", it["path"]])
        dms = int(round(it["actual_start"] * 1000))
        filters.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=mono,volume=1.35,adelay={dms}|{dms}[v{i}]")
        labels.append(f"[v{i}]")
    filters.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:dropout_transition=0,alimiter=limit=0.92[aout]")

    out_m4a = ep_dir / "audio_9x16.m4a"
    subprocess.run(
        ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters),
         "-map", "[aout]", "-c:a", "aac", "-b:a", "128k", str(out_m4a)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    (ep_dir / "voice_timings.json").write_text(
        json.dumps({"total_duration": total_dur, "lines": placed}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (ep_dir / "captions.srt").write_text(
        "\n".join(f"{i}\n{fmt_srt(x['actual_start'])} --> {fmt_srt(x['actual_end'])}\n{x['caption']}\n"
                  for i, x in enumerate(placed, 1)),
        encoding="utf-8",
    )
    print(f"Saved {out_m4a} ({out_m4a.stat().st_size // 1024} KB)")


def frosted_dialogue(
    speaker: str,
    chip_col: str,
    te_line: str,
    en_line: str,
    fill: str = GLASS_CREAM,
    y_pos: float = -5.4,
) -> Group:
    box = glass_box(8.0, 2.25, fill=fill, fill_alpha=0.73, border="#ffffff", border_alpha=0.94).move_to(UP * y_pos)
    chip = name_chip(speaker, color=chip_col).move_to(box.get_top() + LEFT * 2.35)
    te = te_text(te_line, size=23, color=DAY_INK, weight="BOLD", max_width=7.35).move_to(box.get_center() + UP * 0.17)
    en = te_text(en_line, size=18, color=DAY_EMERALD, weight="BOLD", max_width=7.35).move_to(box.get_bottom() + UP * 0.36)
    return Group(box, chip, te, en)


def outcome_chip(
    text_val: str,
    active: bool = False,
    accent: str = DAY_EMERALD,
    w: float = 1.68,
    h: float = 0.80,
    fsize: int = 22,
    fill_override: str | None = None,
) -> VGroup:
    bg_fill = fill_override or (
        "#d1fae5" if (active and accent == DAY_EMERALD) else ("#fef3c7" if active else "#ffffff")
    )
    return VGroup(
        glass_box(
            w, h,
            fill=bg_fill,
            fill_alpha=0.95 if active else 0.86,
            border=accent if active else "#94a3b8",
            stroke_width=3.0 if active else 2.0,
            corner_radius=0.18,
        ),
        te_text(text_val, size=fsize, color=accent if active else DAY_INK, weight="BOLD", max_width=w - 0.18),
    )


def make_die(val: int, border: str = "#065f46", pip: str = "#065f46", size: float = 0.72) -> VGroup:
    box = RoundedRectangle(
        width=size, height=size, corner_radius=0.14,
        fill_color="#fffdf5", fill_opacity=0.94,
        stroke_color=border, stroke_width=3.2,
    )
    pips_map = {
        1: [(0, 0)],
        2: [(-0.25, 0.25), (0.25, -0.25)],
        3: [(-0.25, 0.25), (0, 0), (0.25, -0.25)],
        4: [(-0.25, 0.25), (0.25, 0.25), (-0.25, -0.25), (0.25, -0.25)],
        5: [(-0.25, 0.25), (0.25, 0.25), (0, 0), (-0.25, -0.25), (0.25, -0.25)],
        6: [(-0.25, 0.28), (0.25, 0.28), (-0.25, 0), (0.25, 0), (-0.25, -0.28), (0.25, -0.28)],
    }
    dots = VGroup(*[Dot(point=[x * size, y * size, 0], radius=0.075 * size, color=pip) for x, y in pips_map[val]])
    return VGroup(box, dots)


def info_row(text_val: str, color: str = DAY_INK, fill: str = "#ffffff", border: str = "#94a3b8", w: float = 5.4, h: float = 0.88, fsize: int = 20) -> VGroup:
    return VGroup(
        glass_box(w, h, fill=fill, fill_alpha=0.94, border=border, stroke_width=2.5, corner_radius=0.18),
        te_text(text_val, size=fsize, color=color, weight="BOLD", max_width=w - 0.32),
    )


class EpisodeScene(Scene):
    """Base 9:16 scene with drift-free timing helper synced to voice_timings.json."""

    def load_ep_timings(self, ep_dir: Path):
        data = json.loads((ep_dir / "voice_timings.json").read_text(encoding="utf-8"))
        return {it["id"]: it for it in data["lines"]}, float(data["total_duration"])

    def wait_until(self, target_sec: float):
        rem = target_sec - self.time
        if rem > 0.02:
            self.wait(rem)
