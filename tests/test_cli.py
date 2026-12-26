"""Tests of the command line output."""

from __future__ import annotations

import pytest

from espspapy import SpaInfo
from espspapy.cli import _print, _printable


def test_untrusted_text_is_escaped(capsys: pytest.CaptureFixture[str]) -> None:
    """A device of the LAN cannot send control sequences to the terminal."""
    _print(SpaInfo(uid="\x1b]0;x\x07é\nfake", ip="\x9b2J"), as_json=False)
    out = capsys.readouterr().out
    assert out == "uid=\\x1b]0;x\\x07é\\nfake ip=\\x9b2J dtype=None\n"
    # The debug shell keeps its line breaks.
    assert _printable("a\r\n\tb\x1b[2J", keep="\r\n\t") == "a\r\n\tb\\x1b[2J"
