# Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=product-photo-formula-1214)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/zamrdzhu/product-photo-formula-1214/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=product-photo-formula-1214)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/zamrdzhu/product-photo-formula-1214/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=product-photo-formula-1214)

A reusable fill-in AI image prompt formula for studio-quality e-commerce
photos of any small product, plus one filled example. 85 words, 765
characters — under the 120-word brief and the 780-character gate.

> TEMPLATE (swap brackets only): Studio e-commerce photo of [product+material+color], centered, 75% of frame, [angle:45° three-quarter/front/top-down], [lens:85mm f/8], [lighting:big softbox upper-left, white bounce right], [background:seamless white/pastel], [surface/shadow:matte acrylic, soft contact shadow], [style:clean premium catalogue], [WB:5500K], true color, label/logo unchanged, sharp edges, no hands/props/distortion/glare, 1:1.
> EXAMPLE: matte sage ceramic mug, cream interior, centered, 75% of frame, 45° three-quarter, 85mm f/8, big softbox upper-left, white bounce right, seamless warm-white background, matte acrylic, soft contact shadow, clean premium catalogue, 5500K, true color, logo unchanged, sharp rim/handle, no hands/props/steam/glare, 1:1.

Every photographic decision is a slot — product/material/color, framing,
angle, lens/aperture, lighting, background, surface/shadow, style and white
balance — with a sensible default in each, so a seller swaps only the
brackets and pastes the rest verbatim into any image tool.

## Run

```sh
python3 main.py
```

Prints the formula and writes the same text (no trailing newline) to
`/output/entry.txt` when that directory is writable. Standard library only;
the program enforces the 780-character and under-120-word limits before
writing. Deterministic: repeated runs are byte-identical.

Entered in [The Product Photo Prompt Formula on make.fun](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=product-photo-formula-1214).

MIT licensed; see `LICENSE`.
