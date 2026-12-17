# 🎀 pastel-palette

Turn one colour into a soft palette, with text colours that stay readable.

![A six-colour rainbow palette](examples/rainbow.svg)

## Install

Needs Python 3.11 or newer, and nothing else.

```bash
git clone https://github.com/soburovaSevinch/pastel-palette.git
cd pastel-palette
pip install .
```

## Use

```console
$ pastel f7a8c9
#f1b1cc  text #2b1a3d  contrast 9.0:1
#f1b1b9  text #2b1a3d  contrast 8.9:1
#f1bdb1  text #2b1a3d  contrast 9.6:1
#f1d0b1  text #2b1a3d  contrast 10.9:1
#f1e3b1  text #2b1a3d  contrast 12.4:1
```

Export CSS variables:

```console
$ pastel f7a8c9 --size 3 --format css
:root {
  --pastel-1: #f1b1cc;
  --pastel-2: #f1b6b1;
  --pastel-3: #f1d6b1;
}
```

Or draw the picture at the top of this page:

```bash
pastel f7a8c9 --harmony rainbow --size 6 --format svg > rainbow.svg
```

| Option | Values | Default |
| --- | --- | --- |
| `--size` | 1 or more | `5` |
| `--harmony` | `analogous` (neighbouring hues), `rainbow` (the whole wheel) | `analogous` |
| `--format` | `text`, `css`, `svg` | `text` |

## How it works

1. Take the hue of the base colour.
2. Spread new hues evenly around the colour wheel.
3. Give them all the same pastel lightness and saturation.
4. Choose dark or white text using the [WCAG contrast ratio](https://www.w3.org/TR/WCAG21/#dfn-contrast-ratio).

## How the code is organised

| File | Job |
| --- | --- |
| [`color.py`](src/pastel_palette/color.py) | One colour: parsing, hue, contrast |
| [`palette.py`](src/pastel_palette/palette.py) | Building a palette from a base colour |
| [`exporters.py`](src/pastel_palette/exporters.py) | Text, CSS and SVG output |
| [`cli.py`](src/pastel_palette/cli.py) | Command line options |

To add a format, write one function and add it to `EXPORTERS`.

## Develop

```bash
pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
