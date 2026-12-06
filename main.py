#!/usr/bin/env python3
"""Best AI Video Formula for Animation - make.fun entry.

Writes a compact, repeatable formula for AI animation video to
/output/entry.txt. Gate: UTF-8 text of 1 to 1000 characters.
The formula locks character (sheet + fixed seed + reference image),
sound (one voice per character, named SFX + music plan) and quality
(resolution, one style, motion settings), and applies it scene by
scene to the brief's Milo the Orange Cat story.
"""

import os

ENTRY = (
    "FORMULA \u2014 TEMPLATE: [CHAR]+[ACTION]+[PLACE]+[LIGHT]+[CAMERA]. "
    "CHAR SHEET (verbatim every scene): Milo, small orange tabby, big green eyes, "
    "blue knitted scarf. SEED 424242 fixed; REF Midjourney --cref milo.png --cw 100; "
    "VIDEO Kling 2.1 image-to-video, motion 5/10, camera slow push-in. "
    "QUALITY: 1080x1920, 9:16, 24fps, Pixar-style 3D, soft warm light 5600K; "
    "NEG: no extra limbs, no text, no watermark. "
    "WORKFLOW: 1 sheet+seed+ref still 2 Kling 5s clips 3 ElevenLabs voices "
    "4 mix 5 DaVinci grade+cut, Topaz upscale. "
    "SOUND: Milo warm meow voice Milo-01, each friend one voice; "
    "SFX soft rain loop -18dB; MUSIC gentle piano 72BPM C major, same track all scenes. "
    "SCENES: S1 Milo walks alone in gentle rain, lantern unlit. "
    "S2 lantern lights warm gold, rain turns to sparkles. "
    "S3 Milo shares the light, friends under one big umbrella. "
    "CARRY: each scene opens on the last frame of the previous one; "
    "same sheet, seed, voices; reject any clip where scarf or eye color shifts."
)


def main():
    # Self-check the sealed gate: 1 to 1000 characters of UTF-8 text.
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert not text.endswith("\n"), "entry must not end with a newline"
    assert len(text.encode("utf-8")) == 965, (
        f"entry is {len(text.encode('utf-8'))} bytes, expected 965"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back verification: the file on disk must equal the intended text.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt on disk differs from ENTRY"


if __name__ == "__main__":
    main()
