"""Zero-credit multi-character Telugu + English neural voiceover builder.
Uses Microsoft Edge neural voices via `edge-tts` (no API key, no paid credits)
and applies `shared.tts_rules.apply_tenglish_sandhi()` so English + Telugu vowel
suffixes (e.g., `ఛాన్సా?`, `రిజల్ట్సే`, `ఫేస్ కార్డా?`) flow with ZERO gap.
"""
import asyncio
import json
import subprocess
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

import edge_tts
from shared.tts_rules import apply_tenglish_sandhi

# Distinct character voice profiles (te-IN neural voices handle Telugu + English terms naturally)
VOICE_PROFILES = {
    "vasista":  {"voice": "te-IN-MohanNeural",  "rate": "-4%", "pitch": "-5Hz"},
    "mahaveer": {"voice": "te-IN-MohanNeural",  "rate": "+8%", "pitch": "+14Hz"},
    "mythili":  {"voice": "te-IN-ShrutiNeural", "rate": "+6%", "pitch": "+8Hz"},
    "adi":      {"voice": "te-IN-MohanNeural",  "rate": "+9%", "pitch": "+7Hz"},
    "rama":     {"voice": "te-IN-MohanNeural",  "rate": "+2%", "pitch": "+2Hz"},
}

# Tight, natural Telugu + English lines synced to scenes_9x16.py beats.
# `text` passes through apply_tenglish_sandhi() for seamless spoken pronunciation;
# `caption` keeps crisp textbook English terms for learners on screen.
LINES = [
    {
        "id": "beat1_hook",
        "start": 0.15,
        "speaker": "vasista",
        "text": "రెండు coins ఎగరేస్తే, హెడ్-హెడ్ కి, ఒక హెడ్ ఒక టైల్ కి ఒకే chance ఆ? కాదు బాబా! ఒకటి double likely!",
        "caption": "2 Coins: HH కి, 1H+1T కి ఒకే chance ఆ? కాదు! ఒకటి DOUBLE likely!",
    },
    {
        "id": "beat2_trap",
        "start": 7.15,
        "speaker": "mahaveer",
        "text": "సార్, మూడు results ఏ కదా — హెచ్ హెచ్, హెచ్ టి, టి టి! మరి one third ఎందుకు కాదు?",
        "caption": "Mahaveer: 3 results ఏ కదా (HH, HT, TT) — 1/3 ఎందుకు కాదు?",
    },
    {
        "id": "beat2_split",
        "start": 11.4,
        "speaker": "mythili",
        "text": "ఆగు మహావీర్! HT, TH వేర్వేరు! మొత్తం నాలుగు సమాన దారులు!",
        "caption": "Mythili: ఆగు! HT & TH వేర్వేరు — మొత్తం 4 సమాన దారులు!",
    },
    {
        "id": "beat3_dice",
        "start": 15.2,
        "speaker": "mythili",
        "text": "రెండు పాచికలు అంటే 36. Sum eight కి diagonal లో five by thirty-six! Doublet అంటే one by six!",
        "caption": "రెండు పాచికలు = 36! Sum = 8 → 5/36. Doublet → 6/36 = 1/6!",
    },
    {
        "id": "beat4_pause",
        "start": 24.15,
        "speaker": "adi",
        "text": "Pause and call it! 52 cards లో ఎన్ని face cards? Ace కూడా face card ఆ?",
        "caption": "Pause & Call it! 52 Cards లో ఎన్ని Face Cards? Ace కూడానా?",
    },
    {
        "id": "beat4_ans",
        "start": 29.0,
        "speaker": "adi",
        "text": "12 మాత్రమే! Ace face card కాదు!",
        "caption": "Answer: 12 మాత్రమే! (J, Q, K × 4). Ace Face Card కాదు!",
    },
    {
        "id": "beat5_rule",
        "start": 31.2,
        "speaker": "rama",
        "text": "P of E equals n of E by n of S! ఇది ఎప్పుడూ zero మరియు one మధ్యే. 1.2 impossible ఏ!",
        "caption": "P(E) = n(E)/n(S). 0 నుండి 1 మధ్యే — 1.2 అంటే impossible!",
    },
    {
        "id": "beat6_close",
        "start": 36.15,
        "speaker": "vasista",
        "text": "P of win 0.35 అయితే P of not win ఎంత? Think, discover, and own it. We are together!",
        "caption": "P(win)=0.35 → P(not win)=? Think, discover, and own it. We are together!",
    },
]


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def fmt_srt_time(sec: float) -> str:
    ms = int(round((sec - int(sec)) * 1000))
    s = int(sec) % 60
    m = (int(sec) // 60) % 60
    h = int(sec) // 3600
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


async def synth_all(out_dir: Path):
    clips_dir = out_dir / "voice_clips"
    clips_dir.mkdir(parents=True, exist_ok=True)
    timings = []

    for line in LINES:
        prof = VOICE_PROFILES[line["speaker"]]
        spoken_text = apply_tenglish_sandhi(line["text"])
        mp3_path = clips_dir / f"{line['id']}.mp3"
        comm = edge_tts.Communicate(
            text=spoken_text,
            voice=prof["voice"],
            rate=prof["rate"],
            pitch=prof["pitch"],
        )
        await comm.save(str(mp3_path))
        dur = probe_duration(mp3_path)
        timings.append({**line, "spoken_text": spoken_text, "path": str(mp3_path), "duration": dur})
        print(f"Synthesized {line['id']} ({line['speaker']}): {dur:.2f}s | {spoken_text}")

    return timings


def assemble_track(out_dir: Path, timings: list[dict]):
    placed = []
    cursor = 0.0
    for item in timings:
        actual_start = max(item["start"], cursor + 0.12)
        actual_end = actual_start + item["duration"]
        placed.append({**item, "actual_start": actual_start, "actual_end": actual_end})
        cursor = actual_end

    total_dur = max(42.0, cursor + 0.6)
    print(f"Assembling voice track: total duration = {total_dur:.2f}s")

    inputs = ["-f", "lavfi", "-t", f"{total_dur:.2f}", "-i", "anullsrc=r=44100:cl=mono"]
    filters = []
    mix_labels = ["[0:a]"]
    for i, item in enumerate(placed, start=1):
        inputs.extend(["-i", item["path"]])
        delay_ms = int(round(item["actual_start"] * 1000))
        filters.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=mono,volume=1.35,adelay={delay_ms}|{delay_ms}[v{i}]")
        mix_labels.append(f"[v{i}]")

    filters.append(
        f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:normalize=0:dropout_transition=0,"
        f"alimiter=limit=0.92[aout]"
    )
    out_m4a = out_dir / "audio_9x16.m4a"
    subprocess.run(
        [
            "ffmpeg", "-y", *inputs,
            "-filter_complex", ";".join(filters),
            "-map", "[aout]", "-c:a", "aac", "-b:a", "128k",
            str(out_m4a),
        ],
        check=True,
    )

    (out_dir / "voice_timings.json").write_text(json.dumps(
        {"total_duration": round(total_dur, 2), "lines": placed},
        ensure_ascii=False, indent=2,
    ))

    srt_lines = []
    for idx, item in enumerate(placed, start=1):
        srt_lines.append(
            f"{idx}\n{fmt_srt_time(item['actual_start'])} --> {fmt_srt_time(item['actual_end'])}\n{item['caption']}\n"
        )
    (out_dir / "captions.srt").write_text("\n".join(srt_lines), encoding="utf-8")
    print(f"Saved {out_m4a} ({out_m4a.stat().st_size // 1024} KB), voice_timings.json, captions.srt")


def main():
    out_dir = Path(__file__).resolve().parent
    timings = asyncio.run(synth_all(out_dir))
    assemble_track(out_dir, timings)


if __name__ == "__main__":
    main()
