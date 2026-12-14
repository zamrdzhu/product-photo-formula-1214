"""Print a reusable product-photo prompt formula (under 120 words)."""

import os
import sys

ENTRY = (
    "TEMPLATE (swap brackets only): Studio e-commerce photo of "
    "[product+material+color], centered, 75% of frame, [angle:45\u00b0 "
    "three-quarter/front/top-down], [lens:85mm f/8], [lighting:big softbox "
    "upper-left, white bounce right], [background:seamless white/pastel], "
    "[surface/shadow:matte acrylic, soft contact shadow], [style:clean "
    "premium catalogue], [WB:5500K], true color, label/logo unchanged, "
    "sharp edges, no hands/props/distortion/glare, 1:1.\n"
    "EXAMPLE: matte sage ceramic mug, cream interior, centered, 75% of "
    "frame, 45\u00b0 three-quarter, 85mm f/8, big softbox upper-left, "
    "white bounce right, seamless warm-white background, matte acrylic, "
    "soft contact shadow, clean premium catalogue, 5500K, true color, logo "
    "unchanged, sharp rim/handle, no hands/props/steam/glare, 1:1."
)


def main() -> int:
    words = len(ENTRY.split())
    if not 1 <= len(ENTRY) <= 780:
        raise ValueError(f"entry must be 1-780 characters, got {len(ENTRY)}")
    if words >= 120:
        raise ValueError(f"entry must be under 120 words, got {words}")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        pass  # Local run outside the grading sandbox; stdout still carries it.
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
