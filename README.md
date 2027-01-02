# V R TOGETHER — Video Studio (`@VRTOGETHER-VRSS`)

Zero-credit, mobile-first **Manim CE + Locked-World Character Scenes + Seamless Telugu-Script Tenglish Voice + Synthesized SFX & Ambient BGM** video studio for **AP SSC Class 10, Class 11 & Class 12 Mathematics** in **Telugu + English**.

- Companion interactive labs: [sreenivas71079/vr-together-lessons](https://github.com/sreenivas71079/vr-together-lessons)
- YouTube Channel: [youtube.com/@VRTOGETHER-VRSS](https://www.youtube.com/@VRTOGETHER-VRSS)
- Credit Rule: **`STRICT_FREE_FIRST`** — zero external AI video/image/TTS credits required.

## Complete Series: AP SSC Ch 14 — Probability (13 Marks)
See [CHAPTER_PLAN.md](episodes/ch14-probability/CHAPTER_PLAN.md):
- `episodes/ch14-probability/` — 63s Overview Hook Reel (`v4`)
- `episodes/ch14-ep01-coins/` — **Ep 01:** Coins Mastery (`1`, `2`, `3` coins, tree diagram, `At least / At most`, `1 − P(none)`)
- `episodes/ch14-ep02-dice/` — **Ep 02:** Dice Mastery (`1` die, `6×6` two-dice grid, doublets, `>` vs `≥`, 8-mark format)
- `episodes/ch14-ep03-cards/` — **Ep 03:** Playing Cards Mastery (`52` cards, `4` suits, Face vs Ace, combos, `Not a King`)
- `episodes/ch14-ep04-bags/` — **Ep 04:** Bags, Coloured Balls, Defective Pens & Unknown `x`
- `episodes/ch14-ep05-complements-traps/` — **Ep 05:** Complements (`P(E)+P(Ē)=1`), Range, Birthdays, Leap Year & Spinning Wheel
- `episodes/ch14-ep06-board-blitz/` — **Ep 06:** Full 13-Mark Revision, 6-Step Presentation Checklist & Finale

## Structure
- `shared/theme.py` — Brand palette, frosted-glass helpers, `Noto Sans Telugu` safe Pango helper (`FadeIn`, never glyph-splitting `Write`), and `9:16` safe-zone margins.
- `shared/characters.py` — Cast rigs (**Vasista Sir, Rama, Adi, Mythili, Mahaveer**) with PNG override guards, `speak_bounce`, and `safe_sfx`.
- `shared/tts_rules.py` — Seamless Telugu-script Tenglish sandhi normalizer for smooth `edge-tts` delivery.
- `shared/episode_ui.py` — Reusable `VOICE_PROFILES`, `build_episode_voice`, `frosted_dialogue`, `outcome_chip`, `make_die`, `info_row`, and `EpisodeScene` base class.
- `assets/scenes/ch14-probability/` — 8 locked golden-hour banyan-tree cricket park 9:16 plates reused across all 6 episodes.
- `assets/sfx/generate_sfx.py` & `assets/audio/generate_bgm.py` — Pure-Python stdlib WAV SFX + 32s D-major ambient BGM loop.

## Run From GitHub Mobile
1. Open **Actions → `Render V R TOGETHER Episode` → Run workflow**.
2. Fast phone preview: `episode_slug = ch14-probability`, `format = 9x16`, `quality = draft`, `burn_captions = true`, `enable_sfx = true`.
3. Final release: switch `quality = final`, `format = both`.
4. Download the rendered `.mp4` from the workflow Artifacts tab.

## Brand Closing
> **"Think, discover, and own it. We are together."**
