import pytest

from pastel_palette.color import Color
from pastel_palette.palette import (
    INK,
    PAPER,
    Harmony,
    build_palette,
    readable_text_color,
)

PINK = Color.from_hex("#f7a8c9")
WCAG_AA_CONTRAST = 4.5


def test_palette_has_the_requested_number_of_distinct_colors():
    assert len(set(build_palette(PINK, size=6))) == 6


def test_palette_starts_at_the_base_hue():
    assert build_palette(PINK)[0].hue == pytest.approx(PINK.hue, abs=0.01)


def test_empty_palette_is_rejected():
    with pytest.raises(ValueError, match="at least one"):
        build_palette(PINK, size=0)


def test_text_color_suits_the_background():
    assert readable_text_color(PAPER) == INK
    assert readable_text_color(INK) == PAPER


def test_every_pastel_is_readable():
    for color in build_palette(PINK, size=36, harmony=Harmony.RAINBOW):
        assert color.contrast_with(readable_text_color(color)) >= WCAG_AA_CONTRAST
