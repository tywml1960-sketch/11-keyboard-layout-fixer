"""Arabic <-> QWERTY conversion using the standard Arabic (101) keyboard map.

If you type an Arabic word while the keyboard is in English, you get
"اثممخ" for "hello" style gibberish. This module undoes that in both
directions, because the mistake happens both ways.
"""

from __future__ import annotations

import re

# key on the QWERTY keyboard -> the Arabic letter that key types
KEY_TO_ARABIC = {
    "q": "ض", "w": "ص", "e": "ث", "r": "ق", "t": "ف", "y": "غ", "u": "ع",
    "i": "ه", "o": "خ", "p": "ح", "[": "ج", "]": "د",
    "a": "ش", "s": "س", "d": "ي", "f": "ب", "g": "ل", "h": "ا", "j": "ت",
    "k": "ن", "l": "م", ";": "ك", "'": "ط",
    "z": "ئ", "x": "ء", "c": "ؤ", "v": "ر", "b": "لا", "n": "ى", "m": "ة",
    ",": "و", ".": "ز", "/": "ظ",
    "`": "ذ", "\\": "\\",
}

ARABIC_TO_KEY = {arabic: key for key, arabic in KEY_TO_ARABIC.items() if len(arabic) == 1}

ARABIC_RE = re.compile(r"[\u0600-\u06ff]")
LATIN_RE = re.compile(r"[A-Za-z]")


def detect_direction(text: str) -> str:
    """Guess what the writer meant: 'to_arabic', 'to_latin' or 'unknown'.

    Arabic letters present means the text was typed on an Arabic keyboard and
    the intent was Latin (otherwise it would already read correctly). Latin
    letters present with no Arabic means the opposite.
    """
    arabic = len(ARABIC_RE.findall(text))
    latin = len(LATIN_RE.findall(text))
    if arabic and not latin:
        return "to_latin"
    if latin and not arabic:
        return "to_arabic"
    if arabic and latin:
        return "mixed"
    return "unknown"


def _to_latin(text: str) -> str:
    out = []
    for char in text:
        lower = char.lower()
        if lower in ARABIC_TO_KEY:
            key = ARABIC_TO_KEY[lower]
            out.append(key.upper() if char.isupper() else key)
        else:
            out.append(char)
    return "".join(out)


def _to_arabic(text: str) -> str:
    out = []
    for char in text:
        key = char.lower()
        if key in KEY_TO_ARABIC:
            out.append(KEY_TO_ARABIC[key])
        elif key == " ":
            out.append(" ")
        else:
            out.append(char)
    return "".join(out)


def fix(text: str, direction: str = "auto") -> str:
    """Convert text to the layout the writer meant.

    direction: 'auto' (default), 'to_arabic' or 'to_latin'.
    """
    if not isinstance(text, str):
        raise TypeError("fix() expects str")
    if direction not in {"auto", "to_arabic", "to_latin"}:
        raise ValueError("direction لازم تكون auto أو to_arabic أو to_latin")
    if direction == "auto":
        direction = detect_direction(text)
    if direction == "to_arabic":
        return _to_arabic(text)
    if direction == "to_latin":
        return _to_latin(text)
    return text
