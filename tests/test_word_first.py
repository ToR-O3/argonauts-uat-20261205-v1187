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


def assert_word_first_no_read(options, code, diagnostic, monkeypatch, capsys):
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("parse/help must not read input"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_word_first_cli(*options)
    assert type(result.returncode) is int and result.returncode == code
    if code == 0:
        normal = run_word_first_cli("--help")
        assert (normal.returncode, normal.stderr) == (0, "")
        assert (result.stdout, result.stderr) == (normal.stdout, "")
    else:
        assert result.stdout == ""
        assert diagnostic in result.stderr.splitlines()[-1]
        assert result.stderr.count("wordfreq: error:") == 1
        assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exited:
        main(list(options))
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (code, result.stdout, result.stderr)
    read.assert_not_called()


_WORD_FIRST_PARSER_CASES = [
    *(pytest.param(("missing", "--format", fmt, "--word-first=" + value), 2,
                   "argument --word-first: ignored explicit argument " + repr(value),
                   id=f"W02-{fmt}-{value or 'empty'}")
      for fmt in ("text", "json") for value in ("true", "false", "")),
    *(pytest.param(options, code, diagnostic, id=f"W19-W20-{value or 'empty'}-{order}")
      for value in ("true", "false", "")
      for order, options, code, diagnostic in (
          ("help-first", ("--help", "--word-first=" + value), 0, None),
          ("value-first", ("--word-first=" + value, "--help"), 2,
           "argument --word-first: ignored explicit argument " + repr(value)))),
    *(pytest.param(("missing", flag), 2, "unrecognized arguments: " + flag, id=f"W04-{flag}")
      for flag in ("--w", "--word", "--word-f")),
    *(pytest.param(options, 0, None, id=f"W21-{flag}-{order}")
      for flag in ("--w", "--word", "--word-f")
      for order, options in (("prefix-help", (flag, "--help")), ("help-prefix", ("--help", flag)))),
]


@pytest.mark.parametrize("options,code,diagnostic", _WORD_FIRST_PARSER_CASES)
def test_word_first_parser(monkeypatch, capsys, options, code, diagnostic):
    assert_word_first_no_read(options, code, diagnostic, monkeypatch, capsys)


_WORD_FIRST_EXISTING_CASES = [
    pytest.param("apple apple", ("--word-first",), "apple\t2\n", None, id="W03-positional"),
    pytest.param("a a b", ("--t", "1", "--f", "text", "--p", "--s", "word", "--e", "absent", "--word-first"),
                 "a\t2\t66.67%\n", None, id="W05-abbreviations"),
    pytest.param("pear", ("--word-first", "--"), "pear\t1\n", None, id="W07-terminator"),
    *(pytest.param(None, ("--word-first", flag, "2"), None, "unrecognized arguments: " + flag,
                   id=f"W06-{flag}")
      for flag in ("--min-c", "--max-c", "--min-l", "--max-l")),
    pytest.param(None, ("--word-first", "--top", "0"), None,
                 "--top must be >= 1", id="W17-top-zero"),
    pytest.param(None, ("--word-first", "--format", "xml"), None,
                 "invalid choice: 'xml'", id="W17-format-xml"),
]
_RANGE_FLAGS = ("--top", "--min-count", "--min-length", "--max-count", "--max-length")
for first_bad, flag in enumerate(_RANGE_FLAGS):
    options = tuple(item for index, name in enumerate(_RANGE_FLAGS)
                    for item in (name, "1" if index < first_bad else "0"))
    _WORD_FIRST_EXISTING_CASES.append(pytest.param(None, ("--word-first", *options), None,
        flag + " must be >= 1", id="W23-range-priority-" + flag))
for flag, value, diagnostic in (
    ("--top", "abc", "invalid int value: 'abc'"),
    ("--min-count", "abc", "expected an ASCII integer"),
    ("--min-length", "abc", "invalid int value: 'abc'"),
    ("--max-count", "abc", "expected an ASCII integer"),
    ("--max-length", "abc", "invalid int value: 'abc'"),
    ("--format", "xml", "invalid choice: 'xml'"),
):
    ranges = tuple(item for name in _RANGE_FLAGS if name != flag for item in (name, "0"))
    for order, options in (("parse-first", (flag, value, *ranges)),
                           ("parse-last", (*ranges, flag, value))):
        _WORD_FIRST_EXISTING_CASES.append(pytest.param(None, ("--word-first", *options), None,
            diagnostic, id=f"W23-parse-before-ranges-{flag}-{order}"))
# Unknown-option resolution must also precede all post-parse numeric validation.
for order, options in (("unknown-first", ("--word-f", "--top", "0")),
                       ("unknown-last", ("--top", "0", "--word-f"))):
    _WORD_FIRST_EXISTING_CASES.append(pytest.param(None, ("--word-first", *options), None,
        "unrecognized arguments: --word-f", id="W23-parse-before-top-" + order))


@pytest.mark.parametrize("content,options,expected,diagnostic", _WORD_FIRST_EXISTING_CASES)
def test_word_first_existing_arguments(tmp_path, monkeypatch, capsys, content, options, expected, diagnostic):
    from wordfreq.__main__ import FileSource, main

    if content is None:
        assert_word_first_no_read((str(tmp_path / "missing"), *options), 2, diagnostic, monkeypatch, capsys)
        return
    # Relative -filename after -- is intentional; cwd has a product-only package
    # link so the subprocess still runs the checkout's real CLI, not a mirror.
    path = tmp_path / ("-filename" if "--" in options else "input.txt")
    before = content.encode("utf-8")
    path.write_bytes(before)
    if "--" in options:
        (tmp_path / "wordfreq").symlink_to(ROOT / "wordfreq", target_is_directory=True)
        argv = [*options, path.name]
        result = run_word_first_cli(*argv, cwd=tmp_path)
        monkeypatch.chdir(tmp_path)
    else:
        argv = [*options, str(path)]
        result = run_word_first_cli(*argv)
    assert type(result.returncode) is int
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    read = Mock(wraps=FileSource(str(path)).read_text)
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exited:
        main(argv)
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (0, expected, "")
    read.assert_called_once_with()
    assert path.read_bytes() == before
