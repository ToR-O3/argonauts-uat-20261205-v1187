"""Fixed word-first CLI oracles; product serializers never build expectations."""
import os
from pathlib import Path
import re
import subprocess
import sys
from unittest.mock import Mock

import pytest

ROOT = Path(__file__).resolve().parents[1]
WORD_FIRST_HELP_MEANINGS = (
    "no value", "disabled by default", "full option name only",
    "text: word<TAB>count", "with --percent: word<TAB>count<TAB>percent%",
    "JSON unchanged",
)


def run_word_first_cli(*args, cwd=ROOT):
    return subprocess.run([sys.executable, "-m", "wordfreq", *map(str, args)],
                          cwd=cwd, capture_output=True, text=True, timeout=10)


@pytest.mark.parametrize("repeat", [1, 2], ids=lambda n: f"W01-repeat-{n}")
@pytest.mark.parametrize("output_format", [None, "text"], ids=["default", "text"])
def test_word_first_tracer(tmp_path, monkeypatch, capsys, repeat, output_format):
    from wordfreq.__main__ import FileSource, main

    path = tmp_path / "input.txt"
    before = b"apple apple banana"
    path.write_bytes(before)
    argv = [str(path), *(["--word-first"] * repeat)]
    if output_format is not None:
        argv += ["--format", output_format]
    result = run_word_first_cli(*argv)
    assert type(result.returncode) is int
    assert (result.returncode, result.stdout, result.stderr) == (0, "apple\t2\nbanana\t1\n", "")
    read = Mock(wraps=FileSource(str(path)).read_text)
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exited:
        main(argv)
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (0, result.stdout, "")
    read.assert_called_once_with()
    assert path.read_bytes() == before


@pytest.mark.parametrize("columns", [20, 40, 80], ids=lambda n: f"W18-columns-{n}")
def test_word_first_help_contract(monkeypatch, capsys, columns):
    from wordfreq.__main__ import FileSource, build_parser, main

    monkeypatch.setenv("COLUMNS", str(columns))
    result = run_word_first_cli("--help")
    assert type(result.returncode) is int
    assert (result.returncode, result.stderr) == (0, "")
    blocks = re.findall(r"^  (\S.*?)(?=^  \S|\Z)", result.stdout, re.M | re.S)
    sections = {block.split()[0]: " ".join(block.split()) for block in blocks}
    assert "--word-first" in sections
    for meaning in WORD_FIRST_HELP_MEANINGS:
        assert meaning in sections["--word-first"]
    assert "[--word-first]" in result.stdout
    assert "--word-first WORD_FIRST" not in result.stdout
    assert "%%" not in result.stdout
    assert {"--top", "--format", "--exclude", "--min-count", "--max-count",
            "--min-length", "--max-length", "--sort", "--percent", "--reverse"} <= sections.keys()
    assert build_parser().parse_args(["missing"]).word_first is False
    read = Mock(side_effect=AssertionError("help must not read input"))
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exited:
        main(["--help"])
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (0, result.stdout, "")
    read.assert_not_called()
