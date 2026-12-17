import pytest

from pastel_palette.color import Color

BLACK = Color(0, 0, 0)
WHITE = Color(255, 255, 255)


@pytest.mark.parametrize("text", ["#f7a8c9", "f7a8c9", "F7A8C9"])
def test_hex_is_parsed_with_or_without_hash(text):
    assert Color.from_hex(text) == Color(247, 168, 201)


@pytest.mark.parametrize("text", ["", "#fff", "pink", "#f7a8c9\n", "#gggggg"])
def test_invalid_hex_is_rejected(text):
    with pytest.raises(ValueError, match="is not a colour"):
        Color.from_hex(text)


def test_hex_round_trip():
    assert Color.from_hex("#0a0b0c").hex == "#0a0b0c"


def test_black_on_white_has_maximum_contrast():
    assert BLACK.contrast_with(WHITE) == pytest.approx(21)


def test_contrast_does_not_depend_on_order():
    pink = Color.from_hex("#f7a8c9")

    assert pink.contrast_with(BLACK) == BLACK.contrast_with(pink)
