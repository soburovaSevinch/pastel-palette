"""Building harmonious pastel palettes from one base colour."""

from enum import StrEnum

from pastel_palette.color import Color

PASTEL_LIGHTNESS = 0.82
PASTEL_SATURATION = 0.70

INK = Color.from_hex("#2b1a3d")
PAPER = Color.from_hex("#ffffff")


class Harmony(StrEnum):
    """How the palette's hues are spread around the colour wheel."""

    ANALOGOUS = "analogous"
    RAINBOW = "rainbow"


# The share of the colour wheel that each harmony covers.
WHEEL_SHARE = {Harmony.ANALOGOUS: 0.25, Harmony.RAINBOW: 1.0}


def build_palette(
    base: Color, size: int = 5, harmony: Harmony = Harmony.ANALOGOUS
) -> list[Color]:
    """Return pastel colours whose hues start at the base colour's hue."""
    if size < 1:
        raise ValueError("A palette needs at least one colour")
    hue_step = WHEEL_SHARE[harmony] / size
    return [
        Color.from_hls(
            (base.hue + index * hue_step) % 1.0, PASTEL_LIGHTNESS, PASTEL_SATURATION
        )
        for index in range(size)
    ]


def readable_text_color(background: Color) -> Color:
    """Pick whichever of ink or paper is easier to read on the background."""
    return max((INK, PAPER), key=background.contrast_with)
