#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula: the entry program.

Writes the formula to /output/entry.txt. The whole entry fits the gate's
1,000 characters, so the formula is built like a production card, not an
essay: a character LOCK pasted verbatim into every prompt, a sound lock,
a six-step workflow with named settings, a look lock, and the five scenes
of Milo the Orange Cat and the Rain Lantern, each one line.

The program checks the text against the gate (UTF-8, 1 to 1000 characters,
not only whitespace) and against its own promises (the lock line, the five
scenes, the settings) before it writes anything.
"""

import os
import sys

FORMULA = (
    "FORMULA: MILO AND THE RAIN LANTERN. LOCK (paste verbatim in every prompt): "
    "'Milo: orange tabby kitten, amber eyes, white chest patch, red collar with brass bell, round body, storybook style.' "
    "Start each scene from the same 3-view sheet (reference 0.85, fixed seed). "
    "SOUND LOCK: rain -18 dB throughout; lantern hum 120 Hz, -30 dB, when lit; score: solo piano + felt strings, 72 BPM; Milo: soft mews only. "
    "WORKFLOW: 1) keyframe each scene (LOCK + scene line); 2) check vs sheet; 3) image-to-video, 24 fps, motion 0.45; 4) upscale 2x; 5) grade; 6) mix. "
    "SETTINGS: 16:9, CFG 7, steps 30; negative: extra limbs, colour drift, style change. "
    "LOOK LOCK: teal-blue night; amber lantern = only warm light and key light; camera locked or slow push-in, Milo eye level. "
    "SCENES: 1) rainy street, Milo under a leaf, lantern dark. 2) he nudges it alight; hum in, amber on wet cobbles. 3) shuttered market, rain easing. 4) shares its glow with a shivering sparrow. 5) dawn, rain gone, lantern out, same angle as 1."
)


def check_formula(text: str) -> None:
    """Refuse to write a formula the gate, or a director, would refuse."""
    if not text.strip():
        sys.exit("the formula is only whitespace")
    if len(text) > 1000:
        sys.exit(f"the formula is {len(text)} characters, over the 1000 cap")
    for marker in ("LOCK", "SOUND LOCK", "WORKFLOW", "SETTINGS", "LOOK LOCK", "SCENES:"):
        if marker not in text:
            sys.exit(f"the formula lost its {marker} block")
    for scene in ("1)", "2)", "3)", "4)", "5)"):
        if scene not in text:
            sys.exit(f"scene {scene} is missing: the formula must run scene by scene")
    if "orange tabby kitten" not in text or "brass bell" not in text:
        sys.exit("the character lock lost Milo's design: the cat must not drift")
    if "120 Hz" not in text or "-18 dB" not in text:
        sys.exit("the sound lock lost its levels: rain and hum must stay scene to scene")


def main() -> None:
    check_formula(FORMULA)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORMULA)
    print(f"wrote {path}: {len(FORMULA)} characters")


if __name__ == "__main__":
    main()
