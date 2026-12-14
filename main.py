import os

LINES = [
    "1 LOCK [CHARACTER]: ref sheet front/side/3-4, 6 expressions/poses; "
    "anchors verbatim every prompt: face, hair, outfit, palette hex, "
    "proportions (Pip: round face, teal bob, mustard raincoat #E3A008, "
    "3-heads tall). Never redesign.",
    "2 SHOT: [ANCHORS]+[action/emotion]+[camera size/move]+[lighting]+"
    "[style]; negative: morphing face, new outfit/hair, extra fingers, text.",
    "3 CONTINUITY: same seed + reference image (LoRA/adapter if supported) "
    "every shot; wardrobe/props/backgrounds logged, fixed; start on previous "
    "shot's final pose/frame; match-cut on movement.",
    "4 SOUND: one locked voice profile (pitch/pace/accent); record dialogue "
    "first, time shots to lines, lip-sync mouth to audio; constant ambience; "
    "music/SFX on action beats, ducked under dialogue.",
    "5 FINISH: denoise/deflicker, repair hands/faces, upscale 2x, "
    "interpolate 24fps, export 1080p H.264, -14 LUFS.",
    "FIX: drift>re-anchor from sheet, never drifted frame; flicker>less "
    "motion; bad lips>shorter lines; costume change>restore anchors+seed.",
]


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES))


if __name__ == "__main__":
    main()
