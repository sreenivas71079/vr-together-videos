"""Reusable Tenglish (English + Telugu) Sandhi Normalizer for V R TOGETHER TTS.

Why this exists:
  When `edge-tts` sees an English word + space + single Telugu vowel
  (e.g., `face card ఆ?`, `chance ఆ?`, `results ఏ`), the script-switch
  creates an unnatural robotic mini-pause.

Rule:
  - Keep clean English math terms ON SCREEN for Class 10/11/12 learners.
  - Pass spoken TTS narration through `apply_tenglish_sandhi()` so joined
    Telugu vowel suffixes are pronounced as ONE seamless word.
"""
import re

# Ordered longest-phrase first so multi-word terms like "face card ఆ" match before "card ఆ"
TENGLISH_SANDHI_MAP: list[tuple[str, str]] = [
    (r"\bface\s*card\s+ఆ", "ఫేస్‌కార్డా"),
    (r"\bface\s*card\s+ఏ", "ఫేస్‌కార్డే"),
    (r"\bface\s*cards?\s+ఏ", "ఫేస్‌కార్డ్సే"),
    (r"\bimpossible\s+ఏ", "ఇంపాసిబులే"),
    (r"\bimpossible\s+ఆ", "ఇంపాసిబులా"),
    (r"\bpossible\s+ఆ", "పాసిబులా"),
    (r"\bpossible\s+ఏ", "పాసిబులే"),
    (r"\bresults?\s+ఏ", "రిజల్ట్సే"),
    (r"\bchances?\s+లు", "ఛాన్సులూ"),
    (r"\bchance\s+ఆ", "ఛాన్సా"),
    (r"\bchance\s+ఏ", "ఛాన్సే"),
    (r"\bequal\s+ఆ", "ఈక్వలా"),
    (r"\bequal\s+ఏ", "ఈక్వలే"),
    (r"\bsame\s+ఆ", "సేమా"),
    (r"\bsame\s+ఏ", "సేమే"),
    (r"\bformula\s+ఆ", "ఫార్ములానా"),
    (r"\blogic\s+ఏ\s*నా", "లాజికేనా"),
    (r"\banswer\s+ఏంటి", "ఆన్సరేంటి"),
    (r"\bdouble\s+ఆ", "డబులా"),
    (r"\bcard\s+ఆ", "కార్డా"),
    (r"\bcard\s+ఏ", "కార్డే"),
    (r"\bdice\s+ఏ", "డైసే"),
    (r"\btrap\s+ఆ", "ట్రాపా"),
    (r"\bcoin\s+ఆ", "కాయినా"),
    (r"\bzero\s+ఆ", "జీరోనా"),
    (r"\bone\s+ఆ", "వనా"),
    # Telugu transliterated forms with stray spaces before vowel suffixes
    (r"ఛాన్స్\s+ఆ", "ఛాన్సా"),
    (r"రిజల్ట్స్\s+ఏ", "రిజల్ట్సే"),
    (r"ఫేస్\s*కార్డ్\s+ఆ", "ఫేస్‌కార్డా"),
    (r"ఫేస్\s+కార్డా", "ఫేస్‌కార్డా"),
    (r"సేమ్\s+ఆ", "సేమా"),
    (r"ఈక్వల్\s+ఆ", "ఈక్వలా"),
    (r"పాసిబుల్\s+ఆ", "పాసిబులా"),
    (r"ఇంపాసిబుల్\s+ఏ", "ఇంపాసిబులే"),
    (r"ఫార్ములా\s+ఆ", "ఫార్ములానా"),
    (r"లాజిక్\s+ఏ\s*నా", "లాజికేనా"),
    (r"ఆన్సర్\s+ఏంటి", "ఆన్సరేంటి"),
]


def apply_tenglish_sandhi(text: str) -> str:
    """Join English word + standalone Telugu vowel suffix into seamless spoken Telugu."""
    out = text
    for pattern, replacement in TENGLISH_SANDHI_MAP:
        out = re.sub(pattern, replacement, out, flags=re.IGNORECASE)
    return out
