"""Zero-credit pure-Python SFX synthesizer for V R TOGETHER videos.
Generates clean WAV sound effects (coin, boing, pop, tick, ding, whoosh)
using only Python's standard library — zero external downloads or AI credits.
"""
import math
import struct
import wave
from pathlib import Path

SAMPLE_RATE = 44100


def write_wav(path: Path, samples: list[float]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        frames = bytearray()
        for s in samples:
            clamped = max(-1.0, min(1.0, s))
            frames.extend(struct.pack("<h", int(clamped * 32767)))
        wf.writeframes(frames)


def synth_sweep(f0: float, f1: float, dur: float, amp: float = 0.35, shape: str = "sine") -> list[float]:
    n = int(SAMPLE_RATE * dur)
    out = []
    phase = 0.0
    for i in range(n):
        t = i / n
        freq = f0 * ((f1 / f0) ** t) if f0 > 0 and f1 > 0 else f0 + (f1 - f0) * t
        phase += 2.0 * math.pi * freq / SAMPLE_RATE
        env = math.sin(math.pi * min(1.0, t * 12.0)) * ((1.0 - t) ** 1.4)
        if shape == "sine":
            val = math.sin(phase)
        elif shape == "tri":
            val = (2.0 / math.pi) * math.asin(math.sin(phase))
        else:
            val = 0.6 * math.sin(phase) + 0.3 * math.sin(2.0 * phase)
        out.append(val * amp * env)
    return out


def synth_ding(dur: float = 0.42) -> list[float]:
    n = int(SAMPLE_RATE * dur)
    out = []
    for i in range(n):
        t = i / SAMPLE_RATE
        p = i / n
        freq = 880.0 if t < 0.095 else 1318.5
        env = math.exp(-5.0 * p)
        val = math.sin(2 * math.pi * freq * t) + 0.25 * math.sin(4 * math.pi * freq * t)
        out.append(0.32 * env * val)
    return out


def main():
    out_dir = Path(__file__).resolve().parent
    write_wav(out_dir / "pop.wav", synth_sweep(500, 1020, 0.13, 0.38, "sine"))
    write_wav(out_dir / "coin.wav", synth_sweep(1380, 2260, 0.26, 0.32, "tri"))
    write_wav(out_dir / "boing.wav", synth_sweep(260, 110, 0.28, 0.36, "warm"))
    write_wav(out_dir / "tick.wav", synth_sweep(980, 920, 0.06, 0.22, "tri"))
    write_wav(out_dir / "ding.wav", synth_ding(0.45))
    write_wav(out_dir / "whoosh.wav", synth_sweep(180, 620, 0.22, 0.22, "tri"))
    print(f"Generated 6 zero-credit SFX WAV files in {out_dir}")


if __name__ == "__main__":
    main()
