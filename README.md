# V R TOGETHER — Video Studio (`@VRTOGETHER-VRSS`)

Zero-credit, mobile-first **Manim CE + Expressive Vector Cast + Synthesized SFX** video studio for **AP SSC Class 10, Class 11 & Class 12 Mathematics** in **Telugu + English**.

- Companion interactive labs: [sreenivas71079/vr-together-lessons](https://github.com/sreenivas71079/vr-together-lessons)
- YouTube Channel: [youtube.com/@VRTOGETHER-VRSS](https://www.youtube.com/@VRTOGETHER-VRSS)
- Credit Rule: **`STRICT_FREE_FIRST`** — zero external AI video/image/TTS credits required.

## Structure
- `shared/theme.py` — Unified dark-navy tokens, `Noto Sans Telugu` safe Pango helper (`FadeIn`, never glyph-splitting `Write`), and `9:16` Shorts safe-zone margins.
- `shared/characters.py` — Expressive flat-vector cast rigs (**Vasista Sir, Rama, Mythili, Adi, Mahaveer**) with moods (`happy`, `trap`, `aha`), automatic PNG override guards (`assets/characters/<name>.png`), `speak_bounce`, and `safe_sfx`.
- `assets/sfx/generate_sfx.py` — Pure-Python stdlib WAV synthesizer generating `coin.wav`, `boing.wav`, `pop.wav`, `tick.wav`, `ding.wav`, and `whoosh.wav` right inside CI.
- `episodes/ch14-probability/` — **Active 2.0 Pilot** (AP SSC Class 10, 13 Marks):
  - `script.md` — 4-beat retention curve + character voice guide
  - `scenes_9x16.py` — 42s vertical Shorts/Reels animation (`ProbabilityActive9x16`)
  - `scenes_16x9.py` — 16:9 lesson (`Scene01CoinParadox`, `Scene02DiceArena`, `Scene03FaceCardsTrap`, `Scene04ValuesAndChallenge`) with `MovingCameraScene` zoom and optional `manim-slides` pause beats
  - `captions.srt` — exact 1:1 timestamp-synced Telugu + English captions

## Run From GitHub Mobile
1. Open **Actions → `Render V R TOGETHER Episode` → Run workflow**.
2. Fast phone preview: `episode_slug = ch14-probability`, `format = 9x16`, `quality = draft`, `burn_captions = true`, `enable_sfx = true`.
3. Final release: switch `quality = final`, `format = both`.
4. Download the rendered `.mp4` from the workflow Artifacts tab.

## Brand Closing
> **"Think, discover, and own it. We are together."**
