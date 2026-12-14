import os

# Every photographic decision is a slot with a studio-ready default, so a
# seller swaps only [PRODUCT]; the example resolves each slot for one bottle.
TEXT = (
    "FORMULA—swap [PRODUCT] only: E-commerce studio photo: "
    "[PRODUCT=color+material+item, label front, readable], "
    "[FRAME=centered, 75% of 1:1], "
    "[SURFACE/SHADOW=matte acrylic, soft contact shadow], "
    "[BACKGROUND=white sweep], "
    "[ANGLE=45° three-quarter/15° above], "
    "[LENS=85mm f/8 tack-sharp], "
    "[LIGHTING=softbox upper-left+right fill+rear rim], "
    "[STYLE=premium catalog, true color]. "
    "[NEGATIVE=hands/props/duplicate/glare/blur/warped text/clutter]\n"
    "EXAMPLE: E-commerce studio photo: amber glass serum dropper bottle, "
    "label front, readable, centered, 75% of 1:1, matte acrylic, "
    "soft contact shadow, white sweep, 45° three-quarter/15° above, "
    "85mm f/8 tack-sharp, softbox upper-left+right fill+rear rim, "
    "premium catalog, true color. "
    "Negative: hands/props/duplicate/glare/blur/warped text/clutter."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
