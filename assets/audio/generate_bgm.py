"""Zero-credit V R TOGETHER Brand Background Music Generator.
Produces a calm, warm, non-noisy, seamlessly looping 32-second ambient bed
(60 BPM, D Major pentatonic + subtle warm tanpura-inspired fifth drone +
felt electric piano + sparse kalimba plucks) designed to sit comfortably
under Telugu/English teaching voices in every lesson.

Uses ONLY Python's standard library — zero external APIs or credits.
"""
import math
import struct
import wave
from pathlib import Path

SAMPLE_RATE = 44100
DURATION = 32.0  # Exact 8 bars @ 60 BPM (4.0s per bar)
NUM_SAMPLES = int(SAMPLE_RATE * DURATION)


def note_freq(name: str) -> float:
    notes = {
        "C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3,
        "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8,
        "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11,
    }
    if len(name) >= 2 and name[1] in ("#", "b"):
        pitch, octave = name[:2], int(name[2:])
    else:
        pitch, octave = name[0], int(name[1:])
    midi = (octave + 1) * 12 + notes[pitch]
    return 440.0 * (2.0 ** ((midi - 69) / 12.0))


def add_circular(buf: list[float], start_sec: float, samples: list[float]):
    """Wrap tail past DURATION back to start so loop seam is 100% seamless."""
    start_idx = int(start_sec * SAMPLE_RATE) % NUM_SAMPLES
    n = NUM_SAMPLES
    for i, s in enumerate(samples):
        buf[(start_idx + i) % n] += s


def synth_pad_note(freq: float, dur: float, amp: float = 0.045) -> list[float]:
    """Soft felt pad with slow sine swell — zero harshness."""
    n = int(dur * SAMPLE_RATE)
    out = [0.0] * n
    w = 2.0 * math.pi * freq / SAMPLE_RATE
    for i in range(n):
        t = i / n
        env = math.sin(math.pi * t) ** 1.35  # smooth fade-in and fade-out
        val = (
            0.78 * math.sin(w * i)
            + 0.16 * math.sin(2.0 * w * i + 0.3)
            + 0.06 * math.sin(w * i * 1.002)  # gentle warmth chorus
        )
        out[i] = val * amp * env
    return out


def synth_felt_key(freq: float, dur: float, amp: float = 0.075) -> list[float]:
    """Warm felt electric piano chord note."""
    n = int(dur * SAMPLE_RATE)
    out = [0.0] * n
    w = 2.0 * math.pi * freq / SAMPLE_RATE
    for i in range(n):
        sec = i / SAMPLE_RATE
        attack = min(1.0, sec / 0.055)
        decay = math.exp(-0.92 * sec)
        fade_end = min(1.0, (dur - sec) / 0.25) if sec > dur - 0.25 else 1.0
        env = attack * decay * max(0.0, fade_end)
        # Keep harmonics very soft so teacher voice stays 100% clear
        val = 0.85 * math.sin(w * i) + 0.12 * math.sin(2.0 * w * i) * math.exp(-2.2 * sec) + 0.03 * math.sin(3.0 * w * i) * math.exp(-4.0 * sec)
        out[i] = val * amp * env
    return out


def synth_kalimba_pluck(freq: float, dur: float = 2.0, amp: float = 0.068) -> list[float]:
    """Delicate glassy kalimba / music-box pluck for gentle curiosity."""
    n = int(dur * SAMPLE_RATE)
    out = [0.0] * n
    w = 2.0 * math.pi * freq / SAMPLE_RATE
    for i in range(n):
        sec = i / SAMPLE_RATE
        attack = min(1.0, sec / 0.012)
        env = attack * math.exp(-2.15 * sec)
        val = (
            0.84 * math.sin(w * i)
            + 0.11 * math.sin(2.0 * w * i) * math.exp(-5.0 * sec)
            + 0.05 * math.sin(4.0 * w * i) * math.exp(-10.0 * sec)
        )
        out[i] = val * amp * env
    return out


def apply_circular_reverb(buf: list[float]) -> list[float]:
    """Warm, airy circular echo feedback (preserves seamless loop)."""
    n = len(buf)
    wet = [0.0] * n
    taps = [(int(0.31 * SAMPLE_RATE), 0.20), (int(0.59 * SAMPLE_RATE), 0.13), (int(0.97 * SAMPLE_RATE), 0.08)]
    for i in range(n):
        acc = buf[i]
        for d, g in taps:
            acc += buf[(i - d) % n] * g
        wet[i] = acc
    return wet


def one_pole_lowpass(buf: list[float], cutoff_hz: float = 2200.0) -> list[float]:
    """Gentle warmth filter so BGM never clashes with voice consonants."""
    rc = 1.0 / (2.0 * math.pi * cutoff_hz)
    dt = 1.0 / SAMPLE_RATE
    alpha = dt / (rc + dt)
    out = [0.0] * len(buf)
    prev = 0.0
    # Warm up from tail so loop seam has zero filter jump
    for i in range(int(0.25 * SAMPLE_RATE)):
        s = buf[len(buf) - int(0.25 * SAMPLE_RATE) + i]
        prev = prev + alpha * (s - prev)
    for i, s in enumerate(buf):
        prev = prev + alpha * (s - prev)
        out[i] = prev
    return out


def build_bgm(out_path: Path):
    buf = [0.0] * NUM_SAMPLES

    # 1. Subtle warm tanpura-inspired D2 + A2 drone across full loop
    for start in (0.0, 16.0):
        add_circular(buf, start, synth_pad_note(note_freq("D2"), 18.0, amp=0.052))
        add_circular(buf, start + 2.0, synth_pad_note(note_freq("A2"), 16.0, amp=0.036))

    # 2. 8-bar calm uplifting progression (4.0s per bar)
    chords = [
        ("Dmaj7",  ["D3", "A3", "C#4", "F#4"]),
        ("Bm7",    ["B2", "F#3", "A3", "D4"]),
        ("Gmaj7",  ["G2", "D3", "F#3", "B3"]),
        ("A6sus4", ["A2", "E3", "A3", "D4"]),
        ("Dmaj7",  ["D3", "A3", "C#4", "F#4"]),
        ("Bm7",    ["B2", "F#3", "A3", "D4"]),
        ("Gmaj7",  ["G2", "D3", "F#3", "B3"]),
        ("A",      ["A2", "E3", "A3", "C#4"]),
    ]
    for bar, (_, notes) in enumerate(chords):
        bar_t = bar * 4.0
        for j, nm in enumerate(notes):
            # Very soft rolling arpeggio feel
            add_circular(buf, bar_t + j * 0.14, synth_felt_key(note_freq(nm), 4.8, amp=0.068))
            add_circular(buf, bar_t + 0.05, synth_pad_note(note_freq(nm), 4.6, amp=0.022))

    # 3. Sparse soothing D-major pentatonic kalimba motif (leaves space for speech!)
    melody = [
        (0.5,  "F#4"), (2.0,  "A4"),  (3.2,  "B4"),
        (4.5,  "A4"),  (6.2,  "F#4"), (7.4,  "E4"),
        (8.5,  "D4"),  (10.0, "F#4"), (11.5, "A4"),
        (12.5, "B4"),  (14.0, "A4"),  (15.2, "F#4"),
        # Second phrase — gentle lift
        (16.5, "A4"),  (18.0, "B4"),  (19.0, "D5"),
        (20.5, "B4"),  (22.0, "A4"),  (23.3, "F#4"),
        (24.5, "G4"),  (26.0, "F#4"), (27.2, "E4"),
        (28.5, "F#4"), (30.0, "E4"),  (31.1, "D4"),
    ]
    for t_sec, nm in melody:
        add_circular(buf, t_sec, synth_kalimba_pluck(note_freq(nm), dur=2.2, amp=0.062))

    # 4. Airy reverb + gentle voice-friendly lowpass filter
    buf = apply_circular_reverb(buf)
    buf = one_pole_lowpass(buf, cutoff_hz=2100.0)

    # 5. Soft mastering: normalize peak to ~0.48 (-6.4 dB) so it's never loud/harsh
    peak = max(abs(x) for x in buf) or 1.0
    target_peak = 0.48
    gain = target_peak / peak

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        frames = bytearray()
        for s in buf:
            v = max(-1.0, min(1.0, s * gain))
            frames.extend(struct.pack("<h", int(v * 32767)))
        wf.writeframes(frames)

    print(f"Generated soothing brand BGM loop: {out_path} ({DURATION:.1f}s, {out_path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    build_bgm(Path(__file__).resolve().parent / "vr_together_bgm_loop.wav")
