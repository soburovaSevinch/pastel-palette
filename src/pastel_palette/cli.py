"""The command line interface."""

import argparse
from collections.abc import Sequence

from pastel_palette.color import Color
from pastel_palette.exporters import EXPORTERS
from pastel_palette.palette import Harmony, build_palette


def parse_color(text: str) -> Color:
    try:
        return Color.from_hex(text)
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error)) from error


def parse_size(text: str) -> int:
    size = int(text)
    if size < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return size


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pastel", description="Turn one colour into a soft palette."
    )
    parser.add_argument("color", type=parse_color, help="base colour, such as f7a8c9")
    parser.add_argument("--size", type=parse_size, default=5, help="number of colours")
    parser.add_argument(
        "--harmony",
        choices=[harmony.value for harmony in Harmony],
        default=Harmony.ANALOGOUS.value,
    )
    parser.add_argument("--format", choices=list(EXPORTERS), default="text")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    palette = build_palette(args.color, args.size, Harmony(args.harmony))
    print(EXPORTERS[args.format](palette))
    return 0
