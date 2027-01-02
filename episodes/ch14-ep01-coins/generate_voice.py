"""Zero-credit Telugu-script Tenglish voiceover builder for Ch 14 Ep 01: Coins Mastery.
Covers 1 Coin, 2 Coins (At least / At most), 3 Coins (n(S) = 2^n), Shortcut 1 - P(none),
and a confidence-building quick check — calm unhurried teacher pace!
"""
import asyncio
import json
import subprocess
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

import edge_tts
from shared.tts_rules import apply_tenglish_sandhi

VOICE_PROFILES = {
    "vasista":  {"voice": "te-IN-MohanNeural",  "rate": "-6%", "pitch": "-5Hz"},
    "mahaveer": {"voice": "te-IN-MohanNeural",  "rate": "+5%", "pitch": "+13Hz"},
    "mythili":  {"voice": "te-IN-ShrutiNeural", "rate": "+3%", "pitch": "+7Hz"},
    "adi":      {"voice": "te-IN-MohanNeural",  "rate": "+6%", "pitch": "+6Hz"},
    "rama":     {"voice": "te-IN-MohanNeural",  "rate": "+0%", "pitch": "+2Hz"},
}

LINES = [
    {
        "id": "b01_intro",
        "speaker": "vasista",
        "text": "నమస్కారం పిల్లలూ! ఈరోజు క్రికెట్ టాస్‌తో కాయిన్ ప్రాబబిలిటీని పూర్తిగా నేర్చుకుందాం! ఒక కాయిన్ నుండి మూడు కాయిన్స్ వరకు, ఎగ్జామ్‌లో ఏ ప్రశ్న వచ్చినా భయం లేకుండా చేసేలా ఒక్కో స్టెప్ చూద్దాం!",
        "caption": "1 Coin నుండి 3 Coins వరకు — Step by Step పూర్తిగా నేర్చుకుందాం!",
    },
    {
        "id": "b02_one_coin",
        "speaker": "vasista",
        "text": "ప్రాబబిలిటీ అంటే చాలా సింపుల్ బాబా! కోరుకున్న అవకాశాలు బై మొత్తం అవకాశాలు! ఒక కాయిన్ ఎగరేస్తే హెడ్ లేదా టైల్ — మొత్తం రెండే! అందుకే హెడ్ రావడానికి ఛాన్స్ వన్ బై టూ, అంటే యాభై శాతం!",
        "caption": "P(E) = కోరుకున్నవి / మొత్తం • 1 Coin: P(H) = 1/2 = 0.5 = 50%",
    },
    {
        "id": "b03_sure_imp",
        "speaker": "rama",
        "text": "కాయిన్ ఎగరేస్తే హెడ్ లేదా టైల్ ఖచ్చితంగా వస్తుంది కాబట్టి టూ బై టూ ఈక్వల్స్ వన్! అదే కాయిన్ మీద సిక్స్ రావడం అసాధ్యం — జీరో బై టూ ఈక్వల్స్ జీరో! ప్రాబబిలిటీ ఎప్పుడూ జీరో మరియు వన్ మధ్యే ఉంటుంది!",
        "caption": "Sure Event = 1  |  Impossible Event = 0  |  0 ≤ P(E) ≤ 1",
    },
    {
        "id": "b04_two_trap",
        "speaker": "mahaveer",
        "text": "సార్, రెండు కాయిన్స్ ఎగరేస్తే మూడు రిజల్ట్సే కదా కనిపిస్తాయి — రెండు హెడ్స్, ఒక హెడ్ ఒక టైల్, రెండు టైల్స్! మరి ఒక్కోదానికి వన్‌థర్డ్ కాదా?",
        "caption": "Mahaveer: 2 Coins లో HH, HT, TT — 1/3 ఎందుకు కాదు?",
    },
    {
        "id": "b05_two_split",
        "speaker": "mythili",
        "text": "ఆగు మహావీర్! రెండు కాయిన్స్ వేర్వేరు! మొదటి కాయిన్ హెడ్, రెండోది టైల్ రావడం వేరు — మొదటిది టైల్, రెండోది హెడ్ రావడం వేరు! అందుకే మొత్తం నాలుగు సమాన దారులు — హెచ్‌హెచ్, హెచ్‌టి, టిహెచ్, టిటి!",
        "caption": "Mythili: HT ≠ TH! మొత్తం S = {HH, HT, TH, TT} → n(S) = 4",
    },
    {
        "id": "b06_two_exact",
        "speaker": "mythili",
        "text": "ఇప్పుడు ఎగ్జామ్ ప్రశ్నలు చాలా ఈజీ! సరిగ్గా రెండు హెడ్స్ అంటే వన్ బై ఫోర్! సరిగ్గా ఒక హెడ్ అంటే హెచ్‌టి, టిహెచ్ — టూ బై ఫోర్, అంటే వన్ బై టూ! హెడ్ లేకపోవడం అంటే టిటి — వన్ బై ఫోర్!",
        "caption": "2 Heads = 1/4  |  Exactly 1 Head = 2/4 = 1/2  |  No Head = 1/4",
    },
    {
        "id": "b07_atleast_most",
        "speaker": "vasista",
        "text": "ఈ రెండు పదాల దగ్గరే చాలామంది తప్పు చేస్తారు! కనీసం ఒక హెడ్ — అంటే ఎట్ లీస్ట్ వన్ హెడ్ — ఒకటైనా ఉండొచ్చు, రెండైనా ఉండొచ్చు! త్రీ బై ఫోర్! గరిష్టంగా ఒక హెడ్ — అంటే ఎట్ మోస్ట్ వన్ హెడ్ — జీరో లేదా ఒక హెడ్ మాత్రమే! అది కూడా త్రీ బై ఫోర్!",
        "caption": "At least 1 Head = {HH, HT, TH} = 3/4  |  At most 1 = {HT, TH, TT} = 3/4",
    },
    {
        "id": "b08_three_coins",
        "speaker": "adi",
        "text": "ఇప్పుడు మూడు కాయిన్స్! ఒక షార్ట్‌కట్ గుర్తుపెట్టుకోండి — ఎన్‌ కాయిన్స్‌కి మొత్తం దారులు టూ పవర్ ఎన్! ఒక కాయిన్ టూ, రెండు కాయిన్స్ ఫోర్, మూడు కాయిన్స్ ఎయిట్! ఇవే ఆ ఎనిమిది జట్లు!",
        "caption": "Shortcut: n Coins → n(S) = 2ⁿ  (1→2, 2→4, 3→8 outcomes!)",
    },
    {
        "id": "b09_three_qs",
        "speaker": "mythili",
        "text": "చూడండి ఎంత క్లియర్‌గా ఉందో! అన్నీ ఒకేలా రావడం — హెచ్‌హెచ్‌హెచ్, టిటిటి — టూ బై ఎయిట్, అంటే వన్ బై ఫోర్! సరిగ్గా రెండు హెడ్స్ — మూడు దారులు, త్రీ బై ఎయిట్! కనీసం రెండు హెడ్స్ — నాలుగు దారులు, వన్ బై టూ!",
        "caption": "All same = 2/8 = 1/4  |  Exactly 2H = 3/8  |  At least 2H = 4/8 = 1/2",
    },
    {
        "id": "b10_shortcut",
        "speaker": "rama",
        "text": "సూపర్ ట్రిక్ చూడండి! కనీసం ఒక హెడ్ అడిగితే ఏడు లెక్కపెట్టక్కర్లేదు! మొత్తం వన్ లో నుండి హెడ్ లేని ఒక్క కేసు టిటిటి తీసేయండి! వన్ మైనస్ వన్ బై ఎయిట్ ఈక్వల్స్ సెవెన్ బై ఎయిట్!",
        "caption": "Smart Trick: P(at least 1H) = 1 − P(no H) = 1 − 1/8 = 7/8!",
    },
    {
        "id": "b11_quiz",
        "speaker": "adi",
        "text": "ఇప్పుడు మీ వంతు! మూడు కాయిన్స్ ఎగరేస్తే, సరిగ్గా ఒక హెడ్ రావడానికి ప్రాబబిలిటీ ఎంత? ఒక్కసారి లెక్కపెట్టండి!",
        "caption": "మీ వంతు! 3 Coins లో Exactly 1 Head రావడానికి P(E) = ?",
        "gap_after": 3.4,  # Real calm thinking pause for students!
    },
    {
        "id": "b11_ans",
        "speaker": "adi",
        "text": "కరెక్ట్! హెచ్‌టిటి, టిహెచ్‌టి, టిటిహెచ్ — మొత్తం మూడు దారులు! ఆన్సర్ త్రీ బై ఎయిట్!",
        "caption": "✓ {HTT, THT, TTH} → Answer = 3/8!",
    },
    {
        "id": "b12_close",
        "speaker": "vasista",
        "text": "భలేగా చేశారు పిల్లలూ! ఇప్పుడు కాయిన్స్ సమస్య ఏది వచ్చినా మీరు ధైర్యంగా చేయగలరు! నెక్స్ట్ ఎపిసోడ్‌లో డైస్ గురించి పూర్తిగా చూద్దాం! థింక్, డిస్కవర్, అండ్ ఓన్ ఇట్. వి ఆర్ టుగెదర్!",
        "caption": "Next: Dice Mastery (1 & 2 Dice) • Think, discover, and own it. We are together!",
    },
]


def probe_duration(path: Path) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True,
    ).strip())


def fmt_srt(sec: float) -> str:
    ms = int(round((sec - int(sec)) * 1000))
    return f"{int(sec)//3600:02d}:{(int(sec)//60)%60:02d}:{int(sec)%60:02d},{ms:03d}"


async def synth_all(out_dir: Path):
    clips_dir = out_dir / "voice_clips"
    clips_dir.mkdir(parents=True, exist_ok=True)
    items = []
    for line in LINES:
        prof = VOICE_PROFILES[line["speaker"]]
        spoken = apply_tenglish_sandhi(line["text"])
        mp3 = clips_dir / f"{line['id']}.mp3"
        comm = edge_tts.Communicate(spoken, prof["voice"], rate=prof["rate"], pitch=prof["pitch"])
        await comm.save(str(mp3))
        dur = probe_duration(mp3)
        items.append({**line, "spoken_text": spoken, "path": str(mp3), "duration": round(dur, 3)})
        print(f"OK {line['id']:16s} ({line['speaker']:8s}): {dur:5.2f}s")
    return items


def assemble(out_dir: Path, items: list[dict]):
    cursor = 0.25
    placed = []
    for it in items:
        st = round(cursor, 2)
        en = round(st + it["duration"], 2)
        placed.append({**it, "actual_start": st, "actual_end": en})
        cursor = en + float(it.get("gap_after", 0.55))

    total_dur = round(cursor + 1.0, 2)
    print(f"=== TOTAL EP 01 DURATION: {total_dur:.2f}s ({total_dur/60:.2f} min) ===")

    inputs = ["-f", "lavfi", "-t", f"{total_dur:.2f}", "-i", "anullsrc=r=44100:cl=mono"]
    filters, labels = [], ["[0:a]"]
    for i, it in enumerate(placed, start=1):
        inputs.extend(["-i", it["path"]])
        dms = int(round(it["actual_start"] * 1000))
        filters.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=mono,volume=1.35,adelay={dms}|{dms}[v{i}]")
        labels.append(f"[v{i}]")
    filters.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:dropout_transition=0,alimiter=limit=0.92[aout]")

    out_m4a = out_dir / "audio_9x16.m4a"
    subprocess.run(
        ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters),
         "-map", "[aout]", "-c:a", "aac", "-b:a", "128k", str(out_m4a)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    (out_dir / "voice_timings.json").write_text(
        json.dumps({"total_duration": total_dur, "lines": placed}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (out_dir / "captions.srt").write_text(
        "\n".join(f"{i}\n{fmt_srt(x['actual_start'])} --> {fmt_srt(x['actual_end'])}\n{x['caption']}\n"
                  for i, x in enumerate(placed, 1)),
        encoding="utf-8",
    )
    print(f"Saved {out_m4a} ({out_m4a.stat().st_size // 1024} KB), voice_timings.json, captions.srt")


def main():
    out_dir = Path(__file__).resolve().parent
    items = asyncio.run(synth_all(out_dir))
    assemble(out_dir, items)


if __name__ == "__main__":
    main()
