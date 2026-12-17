from xml.etree import ElementTree

import pytest

from pastel_palette.cli import main


def test_text_output_has_one_line_per_color(capsys):
    main(["f7a8c9", "--size", "3"])

    assert len(capsys.readouterr().out.splitlines()) == 3


def test_css_output_defines_variables(capsys):
    main(["f7a8c9", "--size", "2", "--format", "css"])

    output = capsys.readouterr().out
    assert output.startswith(":root {")
    assert "--pastel-2: #" in output


def test_svg_output_is_valid_xml(capsys):
    main(["f7a8c9", "--size", "4", "--format", "svg"])

    root = ElementTree.fromstring(capsys.readouterr().out)
    assert len(root.findall("{http://www.w3.org/2000/svg}rect")) == 4


@pytest.mark.parametrize("arguments", [["pink"], ["f7a8c9", "--size", "0"]])
def test_invalid_arguments_stop_the_program(arguments):
    with pytest.raises(SystemExit):
        main(arguments)
