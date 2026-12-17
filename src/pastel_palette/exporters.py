"""Turning a palette into text, CSS or SVG."""

from collections.abc import Callable, Sequence

from pastel_palette.color import Color
from pastel_palette.palette import readable_text_color

SWATCH_WIDTH = 160
SWATCH_HEIGHT = 200

Exporter = Callable[[Sequence[Color]], str]


def to_text(palette: Sequence[Color]) -> str:
    """List each colour with its best text colour and their contrast."""
    lines = []
    for color in palette:
        text = readable_text_color(color)
        contrast = color.contrast_with(text)
        lines.append(f"{color.hex}  text {text.hex}  contrast {contrast:.1f}:1")
    return "\n".join(lines)


def to_css(palette: Sequence[Color]) -> str:
    """Write the palette as CSS custom properties."""
    variables = "\n".join(
        f"  --pastel-{number}: {color.hex};"
        for number, color in enumerate(palette, start=1)
    )
    return f":root {{\n{variables}\n}}"


def to_svg(palette: Sequence[Color]) -> str:
    """Draw the palette as a row of labelled swatches."""
    width = SWATCH_WIDTH * len(palette)
    swatches = "\n".join(
        _draw_swatch(color, left=index * SWATCH_WIDTH)
        for index, color in enumerate(palette)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {width} {SWATCH_HEIGHT}">\n{swatches}\n</svg>'
    )


def _draw_swatch(color: Color, left: int) -> str:
    return (
        f'  <rect x="{left}" width="{SWATCH_WIDTH}" height="{SWATCH_HEIGHT}" '
        f'fill="{color.hex}"/>\n'
        f'  <text x="{left + SWATCH_WIDTH // 2}" y="{SWATCH_HEIGHT - 24}" '
        f'text-anchor="middle" font-family="monospace" font-size="20" '
        f'fill="{readable_text_color(color).hex}">{color.hex}</text>'
    )


EXPORTERS: dict[str, Exporter] = {"text": to_text, "css": to_css, "svg": to_svg}
