"""An RGB colour with the few operations a palette needs."""

import colorsys
import re
from dataclasses import dataclass
from typing import Self

HEX_PATTERN = re.compile(r"#?([0-9a-fA-F]{6})")


@dataclass(frozen=True)
class Color:
    """A colour with red, green and blue channels from 0 to 255."""

    red: int
    green: int
    blue: int

    @classmethod
    def from_hex(cls, text: str) -> Self:
        """Parse a colour such as '#f7a8c9' or 'f7a8c9'."""
        match = HEX_PATTERN.fullmatch(text)
        if match is None:
            raise ValueError(f"'{text}' is not a colour like #f7a8c9")
        return cls(*bytes.fromhex(match[1]))

    @classmethod
    def from_hls(cls, hue: float, lightness: float, saturation: float) -> Self:
        """Build a colour from hue, lightness and saturation, each from 0 to 1."""
        channels = colorsys.hls_to_rgb(hue, lightness, saturation)
        return cls(*(round(channel * 255) for channel in channels))

    @property
    def hex(self) -> str:
        return f"#{self.red:02x}{self.green:02x}{self.blue:02x}"

    @property
    def hue(self) -> float:
        """The position on the colour wheel, from 0 to 1."""
        return colorsys.rgb_to_hls(self.red / 255, self.green / 255, self.blue / 255)[0]

    @property
    def luminance(self) -> float:
        """The relative luminance defined by WCAG, from 0 (black) to 1 (white)."""
        return (
            0.2126 * _to_linear(self.red)
            + 0.7152 * _to_linear(self.green)
            + 0.0722 * _to_linear(self.blue)
        )

    def contrast_with(self, other: Self) -> float:
        """Return the WCAG contrast ratio, from 1 (none) to 21 (black on white)."""
        darker, lighter = sorted((self.luminance, other.luminance))
        return (lighter + 0.05) / (darker + 0.05)


def _to_linear(channel: int) -> float:
    """Undo the sRGB gamma curve for one channel."""
    value = channel / 255
    return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
