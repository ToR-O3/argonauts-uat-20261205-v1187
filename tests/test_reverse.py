"""Fixed reverse CLI oracles, independent of product selectors/serializers."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from unittest.mock import Mock

import pytest

ROOT = Path(__file__).resolve().parents[1]
REVERSE_BASELINE_COMMIT = "e6f647f3a1c830c064dbf3ab39de910323cdba5f"


@pytest.fixture(scope="session")
def reverse_legacy_repo(tmp_path_factory):
    repo = tmp_path_factory.mktemp("reverse-baseline") / "legacy-product"
    for name in ("__init__.py", "__main__.py", "aggregator.py", "formatters.py", "sources.py", "tokenizer.py"):
        relative = "wordfreq/" + name
        result = subprocess.run(["git", "show", REVERSE_BASELINE_COMMIT + ":" + relative],
                                cwd=ROOT, capture_output=True, timeout=10)
        if result.returncode:
            pytest.fail(f"Pinned reverse baseline unavailable: {relative}: {result.stderr!r}")
        path = repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(result.stdout)
    return repo


def run_reverse_cli(*args, cwd=ROOT):
    return subprocess.run([sys.executable, "-m", "wordfreq", *map(str, args)],
                          cwd=cwd, capture_output=True, text=True, timeout=10)


def assert_reverse_rows(result, output_format, percent, rows):
    """Serialize fixed test data only; never call product code for the oracle."""
    if output_format == "text":
        expected = "".join(f"{count}\t{word}" + (f"\t{share}%" if percent else "") + "\n"
                           for word, count, share in rows)
    else:
        expected = json.dumps([dict(word=word, count=count, **({"percent": share} if percent else {}))
                               for word, count, share in rows], ensure_ascii=True) + "\n"
    assert type(result.returncode) is int
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        assert result.stdout.isascii() and result.stdout.count("\n") == 1
        for item in json.loads(result.stdout):
            assert list(item) == (["word", "count", "percent"] if percent else ["word", "count"])
            assert type(item["count"]) is int
            if percent:
                assert type(item["percent"]) is str


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("sort,rows", [
    pytest.param(None, [("beta", 2, ""), ("zebra", 3, "")], id="S18-default"),
    pytest.param("count", [("beta", 2, ""), ("zebra", 3, "")], id="S18-count"),
    pytest.param("word", [("zebra", 3, ""), ("beta", 2, "")], id="S05-word"),
])
def test_reverse_tracer(tmp_path, output_format, sort, rows):
    path = tmp_path / "input.txt"
    before = b"zebra zebra zebra beta beta alpha"
    path.write_bytes(before)
    options = [] if sort is None else ["--sort", sort]
    assert_reverse_rows(run_reverse_cli(path, "--top", "2", "--reverse", "--format", output_format, *options),
                        output_format, False, rows)
    assert path.read_bytes() == before


_REVERSE_COMPATIBILITY = [
    *(pytest.param(("zebra zebra zebra beta beta alpha alpha", ("--top", "3", "--format", fmt, *sort),
                     fmt, [("zebra", 3, ""), ("alpha", 2, ""), ("beta", 2, "")]),
                   id=f"S01-{fmt}-{label}")
      for fmt in ("text", "json") for label, sort in (("default", ()), ("count", ("--sort", "count")))),
    *(pytest.param(("Zebra zebra zebra beta beta alpha", ("--top", "3", "--sort", "word", "--format", fmt),
                     fmt, [("alpha", 1, ""), ("beta", 2, ""), ("zebra", 3, "")]), id=f"S03-{fmt}")
      for fmt in ("text", "json")),
    *(pytest.param(("éclair zebra ångström Alpha", ("--sort", "word", "--format", fmt),
                     fmt, [(w, 1, "") for w in ("alpha", "zebra", "ångström", "éclair")]), id=f"S04-{fmt}")
      for fmt in ("text", "json")),
]

# Every axis value is explicit in the ID; each tuple compares two input byte strings.
from itertools import product

_REVERSE_COMPAT_AXES = (("text", "json"), (False, True), (None, "count", "word"),
                       (None, "THE"), (None, 2), (None, 2), (None, 2), (None, 3), (None, 1, 2))
_REVERSE_COMPAT_TUPLES = tuple(product(*_REVERSE_COMPAT_AXES))
assert len(_REVERSE_COMPAT_TUPLES) == len(set(_REVERSE_COMPAT_TUPLES))
for fmt, percent, sort, exclude, minimum, maximum, length, max_length, top in _REVERSE_COMPAT_TUPLES:
    options = ("--format", fmt) + (("--percent",) if percent else ()) + tuple(
        item for flag, value in (("--sort", sort), ("--exclude", exclude), ("--min-count", minimum),
                                 ("--max-count", maximum), ("--min-length", length),
                                 ("--max-length", max_length), ("--top", top))
        if value is not None for item in (flag, str(value)))
    _REVERSE_COMPATIBILITY.append(pytest.param((None, options, fmt, None),
        id=f"wave_terminal-S22-{fmt}-{percent}-{sort}-{exclude}-{minimum}-{maximum}-{length}-{max_length}-{top}"))
for index, options in enumerate((
    *((flag, value) for flag in ("--top", "--min-count", "--max-count", "--min-length", "--max-length")
      for value in ("0", "abc")),
    *((flag,) for flag in ("--top", "--min-count", "--max-count", "--min-length", "--max-length")),
    ("--unknown", "x"), ("--sort", "bad"), ("--format", "bad"), ("--exclude",),
    *((flag, "2") for flag in ("--min-c", "--max-c", "--min-l", "--max-l")),
    ("--t", "2", "--f", "json", "--s", "word", "--p", "--e", "absent", "--ex", "missing"),
    ("--t=2", "--f=json", "--so=word", "--p", "--ex=absent"), ("--",),
)):
    _REVERSE_COMPATIBILITY.append(pytest.param(("z z a", options, None, None), id=f"legacy-grammar-{index}"))
_REVERSE_COMPATIBILITY += [
    *(pytest.param(("", ("--help",), None, None), id=f"S29-columns-{width}") for width in (20, 40, 80)),
    pytest.param(("missing", (), None, None), id="legacy-missing-file"),
    pytest.param((b"hello\xff", (), None, None), id="legacy-invalid-utf8"),
]


@pytest.mark.parametrize("case", _REVERSE_COMPATIBILITY)
def test_reverse_compatibility(tmp_path, request, reverse_legacy_repo, case):
    content, options, fmt, rows = case
    path = (tmp_path / "-input.txt").resolve()
    contents = ("", "THE the Straße STRASSE Σ σ ς z z b b a cc longword") if content is None else (content,)
    for text in contents:
        before = text if isinstance(text, bytes) else text.encode("utf-8")
        missing = request.node.name == "test_reverse_compatibility[legacy-missing-file]"
        if not missing:
            path.write_bytes(before)
        argv = [sys.executable, "-m", "wordfreq", str(path), *options]
        env = dict(os.environ)
        if options == ("--help",):
            env["COLUMNS"] = request.node.name.rsplit("-", 1)[1].rstrip("]")
            argv = [sys.executable, "-m", "wordfreq", "--help"]
        elif options == ("--",):
            argv = [sys.executable, "-m", "wordfreq", "--", str(path)]
        old = subprocess.run(argv, cwd=reverse_legacy_repo, env=env, capture_output=True, timeout=10)
        new = subprocess.run(argv, cwd=ROOT, env=env, capture_output=True, timeout=10)
        assert (not path.exists()) if missing else path.read_bytes() == before
        if rows is not None:
            assert_reverse_rows(subprocess.CompletedProcess(argv, new.returncode, new.stdout.decode(), new.stderr.decode()),
                                fmt, False, rows)
        assert new.returncode == old.returncode
        if options == ("--help",):
            assert old.returncode == 0 and old.stderr == new.stderr == b""
            sections = []
            for output in (old.stdout, new.stdout):
                blocks = re.findall(r"^  (\S.*?)(?=^  \S|\Z)", output.decode(), re.M | re.S)
                sections.append({block.split()[0]: " ".join(block.split()) for block in blocks})
            assert "--reverse" not in sections[0] and "--reverse" in sections[1]
            added = sections[1].pop("--reverse")
            assert all(meaning in added for meaning in REVERSE_HELP_MEANINGS)
            assert "--word-first" not in sections[0] and "--word-first" in sections[1]
            word_first = sections[1].pop("--word-first")
            assert all(meaning in word_first for meaning in (
                "no value", "disabled by default", "full option name only",
                "text: word<TAB>count", "with --percent: word<TAB>count<TAB>percent%",
                "JSON unchanged",
            ))
            assert "[--word-first]" in new.stdout.decode()
            assert "--word-first WORD_FIRST" not in new.stdout.decode()
            assert "%%" not in new.stdout.decode()
            assert "--max-length" in sections[0] and "--max-length" in sections[1]
            assert "keep words with length <= N" in sections[1]["--max-length"]
            assert sections[0] == sections[1]
            assert {"-h,", "filename", "--top", "--format", "--exclude", "--min-count", "--max-count",
                    "--min-length", "--max-length", "--sort", "--percent"} <= sections[0].keys()
        elif old.returncode == 2:
            assert old.stdout == new.stdout == b""
            assert old.stderr.splitlines()[-1:] == new.stderr.splitlines()[-1:]
            assert old.stderr.count(b"wordfreq: error:") == new.stderr.count(b"wordfreq: error:") == 1
            assert b"Traceback" not in old.stderr + new.stderr
            # Only the two added, verified usage tokens are exempt; the rest agrees.
            assert new.stderr.count(b"[--reverse]") == 1
            assert new.stderr.count(b"[--word-first]") == 1
            assert old.stderr.split() == new.stderr.replace(b"[--reverse]", b"").replace(b"[--word-first]", b"").split()
        else:
            assert (new.returncode, new.stdout, new.stderr) == (old.returncode, old.stdout, old.stderr)
            assert old.returncode == (1 if missing or isinstance(text, bytes) else 0)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("content,options,rows", [
    pytest.param("a a bb bb cc cc ddd ddd eeee eeee ff ff ff",
                 ("--exclude", "BB", "--min-count", "2", "--max-count", "2", "--min-length", "2",
                  "--max-length", "3", "--top", "2"),
                 [("ddd", 2, ""), ("cc", 2, "")], id="S15-all-conditions-top2"),
    pytest.param("the the long long long bb bb cc cc a",
                 ("--exclude", "THE", "--min-count", "2", "--max-count", "2", "--min-length", "2",
                  "--max-length", "2", "--top", "2", "--sort", "word", "--percent"),
                 [("cc", 2, "25.00"), ("bb", 2, "25.00")], id="S19-total8-word-percent"),
])
def test_reverse_composition(tmp_path, output_format, content, options, rows):
    path = tmp_path / "input.txt"
    before = content.encode("utf-8")
    path.write_bytes(before)
    result = run_reverse_cli(path, *options, "--reverse", "--format", output_format)
    assert_reverse_rows(result, output_format, "--percent" in options, rows)
    if "--percent" in options:
        assert result.stdout == ("2\tcc\t25.00%\n2\tbb\t25.00%\n" if output_format == "text" else
                                 '[{"word": "cc", "count": 2, "percent": "25.00"}, {"word": "bb", "count": 2, "percent": "25.00"}]\n')
    assert path.read_bytes() == before


def assert_reverse_no_read(options, code, diagnostic, monkeypatch, capsys):
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("parse/help must not read input"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_reverse_cli(*options)
    assert type(result.returncode) is int and result.returncode == code
    if code == 0:
        normal = run_reverse_cli("--help")
        assert (normal.returncode, normal.stderr) == (0, "")
        assert (result.stdout, result.stderr) == (normal.stdout, "")
    else:
        assert result.stdout == ""
        final = result.stderr.splitlines()[-1]
        assert final.startswith("wordfreq: error: ")
        assert diagnostic in final
        assert result.stderr.count("wordfreq: error:") == 1
        assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exited:
        main(list(map(str, options)))
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (code, result.stdout, result.stderr)
    read.assert_not_called()
    return result


REVERSE_HELP_MEANINGS = (
    "no value", "disabled by default", "full option name only", "finally reverse",
    "after --exclude", "--min-count", "--max-count", "--min-length", "--max-length",
    "--top", "--sort", "text and JSON", "percent values and denominator unchanged",
)


@pytest.mark.parametrize("columns", [20, 40, 80], ids=lambda n: f"S28-columns-{n}")
@pytest.mark.parametrize("options", [("--help",), ("--reverse", "--help")], ids=["help", "reverse-help"])
def test_reverse_help_contract(monkeypatch, capsys, columns, options):
    monkeypatch.setenv("COLUMNS", str(columns))
    result = assert_reverse_no_read(options, 0, None, monkeypatch, capsys)
    blocks = re.findall(r"^  (\S.*?)(?=^  \S|\Z)", result.stdout, re.M | re.S)
    sections = {block.split()[0]: " ".join(block.split()) for block in blocks}
    assert "--reverse" in sections
    for meaning in REVERSE_HELP_MEANINGS:
        assert meaning in sections["--reverse"]
    assert "[--reverse]" in result.stdout
    assert "--reverse REVERSE" not in result.stdout
    assert re.search(r"--\s+reverse|--rev\s+erse", result.stdout) is None
    assert {"--top", "--format", "--exclude", "--min-count", "--max-count", "--min-length",
            "--max-length", "--sort", "--percent"} <= sections.keys()


_REVERSE_PARSER_CASES = [
    *(pytest.param(("missing", value), 2, "argument --reverse: ignored explicit argument", id=f"S08-{value}")
      for value in ("--reverse=1", "--reverse=")),
    *(pytest.param(options, code, diagnostic, id=f"S09-{value}-{order}")
      for value in ("--reverse=1", "--reverse=")
      for order, options, code, diagnostic in (
          ("value-first", (value, "--help"), 2, "argument --reverse: ignored explicit argument"),
          ("help-first", ("--help", value), 0, None))),
    *(pytest.param(("missing", flag), 2, "unrecognized arguments: " + flag, id=f"S10-{flag}")
      for flag in ("--r", "--rev", "--revers", "--rev=1")),
    pytest.param(("--rev", "--help"), 0, None, id="S11-rev-help"),
    pytest.param(("--help", "--rev"), 0, None, id="S11-help-rev"),
    pytest.param(("missing", "--rev", "--sort", "bad"), 2, "argument --sort: invalid choice: 'bad'", id="S12-rev-sort"),
    pytest.param(("missing", "--sort", "bad", "--rev"), 2, "argument --sort: invalid choice: 'bad'", id="S12-sort-rev"),
    pytest.param(("--rev",), 2, "the following arguments are required: filename", id="S13-missing"),
    pytest.param(("--rev", "--top", "0"), 2, "the following arguments are required: filename", id="S13-missing-top0"),
    pytest.param(("missing", "--rev", "--top", "0"), 2, "unrecognized arguments: --rev", id="S14-rev-top0"),
    pytest.param(("missing", "--top", "0", "--rev"), 2, "unrecognized arguments: --rev", id="S14-top0-rev"),
]

# Parsed action errors beat unknowns and ranges; help still owns its position.
for flag, value, diagnostic in (
    ("--top", "abc", "invalid int value: 'abc'"),
    ("--sort", "bad", "invalid choice: 'bad'"),
    ("--format", "bad", "invalid choice: 'bad'"),
):
    for order, options, code in (
        ("error-help", (flag, value, "--help"), 2),
        ("help-error", ("--help", flag, value), 0),
        ("unknown-error", ("missing", "--rev", flag, value), 2),
        ("error-unknown", ("missing", flag, value, "--rev"), 2),
    ):
        _REVERSE_PARSER_CASES.append(pytest.param(("--reverse", *options), code,
            f"argument {flag}: {diagnostic}" if code else None, id=f"type-choices-{flag}-{value}-{order}"))

for flag in ("--top", "--format", "--sort", "--exclude", "--min-count", "--max-count", "--min-length", "--max-length"):
    for order, options, code in (
        ("missing-help", (flag, "--help"), 2),
        ("help-missing", ("--help", flag), 0),
        ("unknown-missing", ("missing", "--rev", flag), 2),
        ("missing-unknown", ("missing", flag, "--rev"), 2),
    ):
        _REVERSE_PARSER_CASES.append(pytest.param(("--reverse", *options), code,
            f"argument {flag}: expected one argument" if code else None, id=f"missing-value-{flag}-{order}"))

_RANGE_FLAGS = ("--top", "--min-count", "--min-length", "--max-count", "--max-length")
for first_bad in range(len(_RANGE_FLAGS)):
    options = tuple(item for i, flag in enumerate(_RANGE_FLAGS) for item in (flag, "1" if i < first_bad else "0"))
    _REVERSE_PARSER_CASES.append(pytest.param(("missing", "--reverse", *options), 2,
        _RANGE_FLAGS[first_bad] + " must be >= 1", id="range-priority-" + _RANGE_FLAGS[first_bad]))
for order in ("first", "last"):
    ranges = tuple(item for flag in _RANGE_FLAGS for item in (flag, "0"))
    options = ("--help", *ranges) if order == "first" else (*ranges, "--help")
    _REVERSE_PARSER_CASES.append(pytest.param(("--reverse", *options), 0, None, id="range-help-" + order))
_REVERSE_PARSER_CASES += [pytest.param(("--reverse",) * repeat, 0, "rows", id=f"S07-repeat-{repeat}") for repeat in (1, 2)]


@pytest.mark.parametrize("options,code,diagnostic", _REVERSE_PARSER_CASES)
def test_reverse_parser(tmp_path, monkeypatch, capsys, options, code, diagnostic):
    if diagnostic == "rows":
        path = tmp_path / "input.txt"
        path.write_bytes(b"z z a")
        assert_reverse_rows(run_reverse_cli(path, *options), "text", False, [("a", 1, ""), ("z", 2, "")])
        assert path.read_bytes() == b"z z a"
        return
    result = assert_reverse_no_read(options, code, diagnostic, monkeypatch, capsys)
    if code == 2:
        final = result.stderr.splitlines()[-1]
        if "invalid choice" not in diagnostic and "ignored explicit argument" not in diagnostic:
            assert final == "wordfreq: error: " + diagnostic
        if "ignored explicit argument" in diagnostic:
            value = next(option.partition("=")[2] for option in options if option.startswith("--reverse="))
            assert final == "wordfreq: error: argument --reverse: ignored explicit argument " + repr(value)


_EXISTING_ARGUMENTS = [
    *(pytest.param("abbrev", ("--t", "2", "--f", "json", sort, "word", "--p", "--e", "absent", "--ex", "missing", "--reverse"),
                   None, id=f"S23-{sort}-json-percent") for sort in ("--s", "--so")),
    *(pytest.param("error", (flag, value), "unrecognized arguments: " + flag + " " + value, id=f"S23-{flag}-{value}")
      for flag, value in (("--min-c", "1"), ("--max-c", "2"), ("--min-l", "1"), ("--max-l", "2"))),
    *(pytest.param("error", options, f"argument {options[0]}: expected one argument", id="S24-" + "-".join(options))
      for options in (("--exclude", "--reverse"), ("--max-length", "--reverse"), ("--exclude", "--rev"))),
    pytest.param("exclude-value", ("--exclude=--reverse",), None, id="S25-equals-exclude"),
    pytest.param("filename", ("--", "--reverse"), None, id="S26-terminator"),
]


@pytest.mark.parametrize("kind,options,diagnostic", _EXISTING_ARGUMENTS)
def test_reverse_existing_arguments(tmp_path, monkeypatch, capsys, kind, options, diagnostic):
    if kind == "error":
        assert_reverse_no_read(("missing", *options), 2, diagnostic, monkeypatch, capsys)
        return
    path = tmp_path / ("--reverse" if kind == "filename" else "input.txt")
    before = {"abbrev": b"z z a", "exclude-value": b"reverse reverse pear", "filename": b"pear"}[kind]
    path.write_bytes(before)
    if kind == "filename":
        monkeypatch.setenv("PYTHONPATH", str(ROOT))
        result = run_reverse_cli(*options, cwd=tmp_path)
        assert_reverse_rows(result, "text", False, [("pear", 1, "")])
    elif kind == "abbrev":
        assert_reverse_rows(run_reverse_cli(path, *options), "json", True, [("z", 2, "66.67"), ("a", 1, "33.33")])
    else:
        assert_reverse_rows(run_reverse_cli(path, *options), "text", False, [("reverse", 2, ""), ("pear", 1, "")])
    assert path.read_bytes() == before


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True], ids=["plain", "percent"])
@pytest.mark.parametrize("sort", [None, "count", "word"], ids=["default", "count", "word"])
@pytest.mark.parametrize("content,options,count_rows,word_rows", [
    pytest.param("zebra zebra zebra beta beta alpha alpha", ("--top", "3"),
                 [("beta", 2, "28.57"), ("alpha", 2, "28.57"), ("zebra", 3, "42.86")],
                 [("zebra", 3, "42.86"), ("beta", 2, "28.57"), ("alpha", 2, "28.57")], id="S02-tie-top3"),
    pytest.param("zebra zebra zebra beta beta alpha", ("--top", "2"),
                 [("beta", 2, "33.33"), ("zebra", 3, "50.00")],
                 [("zebra", 3, "50.00"), ("beta", 2, "33.33")], id="S05-top2-no-alpha"),
    pytest.param("éclair zebra ångström Alpha", (),
                 [("éclair", 1, "25.00"), ("ångström", 1, "25.00"), ("zebra", 1, "25.00"), ("alpha", 1, "25.00")],
                 [("éclair", 1, "25.00"), ("ångström", 1, "25.00"), ("zebra", 1, "25.00"), ("alpha", 1, "25.00")],
                 id="S06-unicode-codepoints"),
    pytest.param("zebra zebra beta alpha", ("--top", "2"),
                 [("alpha", 1, "25.00"), ("zebra", 2, "50.00")],
                 [("zebra", 2, "50.00"), ("alpha", 1, "25.00")], id="S16-tie-boundary-no-beta"),
    pytest.param("a b b c c d d e e f f g g h h i i j j k k", (),
                 [(word, 2, "9.52") for word in ("k", "j", "i", "h", "g", "f", "e", "d", "c", "b")],
                 [(word, 2, "9.52") for word in ("k", "j", "i", "h", "g", "f", "e", "d", "c", "b")],
                 id="S17-default10-no-a"),
    pytest.param("zebra zebra zebra beta beta alpha", ("--top", "2"),
                 [("beta", 2, "33.33"), ("zebra", 3, "50.00")],
                 [("zebra", 3, "50.00"), ("beta", 2, "33.33")], id="S18-complete-output"),
])
def test_reverse_output(tmp_path, output_format, percent, sort, content, options, count_rows, word_rows):
    path = tmp_path / "input.txt"
    before = content.encode("utf-8")
    path.write_bytes(before)
    argv = [str(path), *options, "--reverse", "--format", output_format]
    if sort is not None:
        argv += ["--sort", sort]
    if percent:
        argv.append("--percent")
    assert_reverse_rows(run_reverse_cli(*argv), output_format, percent,
                        word_rows if sort == "word" else count_rows)
    assert path.read_bytes() == before


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True], ids=["plain", "percent"])
@pytest.mark.parametrize("sort", [None, "count", "word"], ids=["default", "count", "word"])
@pytest.mark.parametrize("content,options,rows", [
    pytest.param("", (), [], id="S20-empty-input"),
    pytest.param("   !!!", (), [], id="S20-symbols-only"),
    pytest.param("a A", ("--exclude", "A"), [], id="S20-all-excluded"),
    pytest.param("a bb ccc", ("--min-count", "2"), [], id="S20-all-outside-count"),
    pytest.param("z z a", ("--min-count", "3", "--max-count", "2"), [], id="S20-inverted-count"),
    pytest.param("a bb ccc", ("--min-length", "3", "--max-length", "2"), [], id="S20-inverted-length"),
    pytest.param("z z a", ("--top", "1"), [("z", 2, "66.67")], id="S21-single-top1"),
])
def test_reverse_empty_single(tmp_path, output_format, percent, sort, content, options, rows):
    path = tmp_path / "input.txt"
    before = content.encode("utf-8")
    path.write_bytes(before)
    argv = [str(path), *options, "--format", output_format]
    if sort is not None:
        argv += ["--sort", sort]
    if percent:
        argv.append("--percent")
    result = run_reverse_cli(*argv, "--reverse")
    assert_reverse_rows(result, output_format, percent, rows)
    if not rows:
        assert result.stdout == ("" if output_format == "text" else "[]\n")
    else:
        ordinary = run_reverse_cli(*argv)
        assert_reverse_rows(ordinary, output_format, percent, [("z", 2, "66.67")])
        assert (ordinary.stdout, ordinary.stderr, ordinary.returncode) == (result.stdout, result.stderr, result.returncode)
    assert path.read_bytes() == before


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True], ids=["plain", "percent"])
@pytest.mark.parametrize("invalid_utf8", [False, True], ids=["S27-missing", "S27-invalid-utf8"])
@pytest.mark.parametrize("inverted_counts", [False, True], ids=["length-inverted", "both-inverted"])
def test_reverse_input_errors(tmp_path, monkeypatch, capsys, output_format, percent, invalid_utf8, inverted_counts):
    from wordfreq.__main__ import FileSource, main

    path = tmp_path / "input.txt"
    before = b"hello\xff"
    if invalid_utf8:
        path.write_bytes(before)
    argv = [str(path), "--reverse", "--min-length", "3", "--max-length", "2", "--format", output_format]
    if inverted_counts:
        argv += ["--min-count", "3", "--max-count", "2"]
    if percent:
        argv.append("--percent")
    result = run_reverse_cli(*argv)
    assert type(result.returncode) is int and result.returncode == 1
    assert result.stdout == ""
    assert len(result.stderr.splitlines()) == 1 and result.stderr.strip()
    assert str(path) in result.stderr and "Traceback" not in result.stderr
    if invalid_utf8:
        assert "utf-8" in result.stderr and "decode" in result.stderr
    else:
        assert "No such file" in result.stderr
    # Wrap real acquisition: the error must originate in the source, not a mock output.
    read = Mock(wraps=FileSource(str(path)).read_text)
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exited:
        main(argv)
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (1, "", result.stderr)
    read.assert_called_once_with()
    if invalid_utf8:
        assert path.read_bytes() == before
    else:
        assert not path.exists()


@pytest.mark.parametrize("reverse", [False, True], ids=["ordinary", "reverse"])
@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True], ids=["plain", "percent"])
@pytest.mark.parametrize("sort", [None, "count", "word"], ids=["default", "count", "word"])
def test_reverse_pipeline(tmp_path, monkeypatch, capsys, reverse, output_format, percent, sort):
    import builtins
    from collections import Counter
    import wordfreq.__main__ as cli

    calls, values, snapshots = [], {}, {}
    expected = {
        "count_words": Counter({"the": 2, "long": 3, "zz": 2, "bb": 2, "a": 1, "xx": 4}),
        "exclude_counts": Counter({"long": 3, "zz": 2, "bb": 2, "a": 1, "xx": 4}),
        "filter_min_count": Counter({"long": 3, "zz": 2, "bb": 2, "xx": 4}),
        "filter_max_count": Counter({"long": 3, "zz": 2, "bb": 2}),
        "filter_by_length": Counter({"long": 3, "zz": 2, "bb": 2}),
        "filter_max_length": Counter({"long": 3, "zz": 2, "bb": 2}),
        "top_words": [("long", 3), ("bb", 2)],
    }
    originals = {name: getattr(cli, name) for name in expected}
    predecessors = {"exclude_counts": "count_words", "filter_min_count": "exclude_counts",
                    "filter_max_count": "filter_min_count", "filter_by_length": "filter_max_count",
                    "filter_max_length": "filter_by_length", "top_words": "filter_max_length"}
    limits = {"filter_min_count": 2, "filter_max_count": 3, "filter_by_length": 2,
              "filter_max_length": 4, "top_words": 2}
    tokens_real, total_real = cli.iter_tokens, cli.total_words
    formatter_name = "format_json" if output_format == "json" else "format_text"
    formatter_real = getattr(cli, formatter_name)
    before = b"the the long long long zz zz bb bb a xx xx xx xx"

    def tokens(text):
        calls.append("tokens")
        assert text == before.decode("utf-8")
        values["tokens"] = tokens_real(text)
        return values["tokens"]

    def wrap(name):
        def spy(*args):
            calls.append(name)
            if name == "count_words":
                assert args == (values["tokens"],)
            else:
                assert args[0] is values[predecessors[name]]
                assert len(args) == 2
                assert args[1] == (frozenset({"the"}) if name == "exclude_counts" else limits[name])
            result = originals[name](*args)
            assert result == expected[name]
            if isinstance(result, Counter):
                assert type(result) is Counter
                assert all(result is not prior for prior in values.values() if isinstance(prior, Counter))
            else:
                assert type(result) is list
            values[name] = result
            snapshots[name] = result.copy()
            return result
        return spy

    def total(counts):
        calls.append("total")
        assert percent and counts is values["exclude_counts"]
        values["total"] = total_real(counts)
        assert values["total"] == 12
        return values["total"]

    def display_sort(pairs, *, key):
        calls.append("sort")
        assert sort == "word" and pairs is values["top_words"]
        values["display"] = builtins.sorted(pairs, key=key)
        assert values["display"] == [("bb", 2), ("long", 3)]
        assert values["display"] is not pairs
        snapshots["display"] = values["display"].copy()
        return values["display"]

    def formatter(pairs, **kwargs):
        calls.append("formatter")
        upstream = values["display"] if sort == "word" else values["top_words"]
        assert type(pairs) is list
        if reverse:
            assert pairs is not upstream and pairs is not values["top_words"]
            assert pairs == ([("long", 3), ("bb", 2)] if sort == "word" else [("bb", 2), ("long", 3)])
        else:
            assert pairs is upstream
            assert pairs == ([("bb", 2), ("long", 3)] if sort == "word" else [("long", 3), ("bb", 2)])
        assert kwargs == ({"total_count": 12} if percent else {})
        if percent:
            assert kwargs["total_count"] is values["total"]
        return formatter_real(pairs, **kwargs)

    for name in expected:
        monkeypatch.setattr(cli, name, wrap(name))
    monkeypatch.setattr(cli, "iter_tokens", tokens)
    monkeypatch.setattr(cli, "total_words", total)
    monkeypatch.setattr(cli, "sorted", display_sort, raising=False)
    monkeypatch.setattr(cli, formatter_name, formatter)
    unused = Mock(side_effect=AssertionError("only the chosen common formatter may run"))
    monkeypatch.setattr(cli, "format_text" if output_format == "json" else "format_json", unused)
    path = tmp_path / "input.txt"
    path.write_bytes(before)
    read = Mock(wraps=cli.FileSource(str(path)).read_text)
    monkeypatch.setattr(cli.FileSource, "read_text", read)
    argv = [str(path), "--exclude", "THE", "--min-count", "2", "--max-count", "3", "--min-length", "2",
            "--max-length", "4", "--top", "2", "--format", output_format]
    if sort is not None:
        argv += ["--sort", sort]
    if percent:
        argv.append("--percent")
    if reverse:
        argv.append("--reverse")
    with pytest.raises(SystemExit) as exited:
        cli.main(argv)
    captured = capsys.readouterr()
    if reverse:
        rows = ([("long", 3, "25.00"), ("bb", 2, "16.67")] if sort == "word" else
                [("bb", 2, "16.67"), ("long", 3, "25.00")])
    else:
        rows = ([("bb", 2, "16.67"), ("long", 3, "25.00")] if sort == "word" else
                [("long", 3, "25.00"), ("bb", 2, "16.67")])
    assert_reverse_rows(subprocess.CompletedProcess([], exited.value.code, captured.out, captured.err),
                        output_format, percent, rows)
    assert calls == (["tokens", "count_words", "exclude_counts"] + (["total"] if percent else []) +
                     ["filter_min_count", "filter_max_count", "filter_by_length", "filter_max_length", "top_words"] +
                     (["sort"] if sort == "word" else []) + ["formatter"])
    assert all(values[name] == saved for name, saved in snapshots.items())
    assert all(values[name] == result for name, result in expected.items())
    unused.assert_not_called()
    read.assert_called_once_with()
    assert path.read_bytes() == before


def assert_reverse_fault_copy(tmp_path, replacements, targets):
    """Run exact fixed-oracle nodes GREEN / assertion RED / restored GREEN in isolation."""
    import ast
    import datetime
    import shutil
    import time
    import xml.etree.ElementTree as ET

    originals = {path: path.read_bytes() for path in (ROOT / "wordfreq").glob("*.py")}
    test = ROOT / "tests/test_reverse.py"
    originals[test] = test.read_bytes()
    repo = tmp_path / "product-copy"
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
               "--basetemp=" + str(tmp_path / "nested"), "--junitxml=" + str(tmp_path / "result.xml"), *targets]
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    assert not env.get("PYTEST_ADDOPTS")
    records, names = [], None
    saved_inputs = {}
    try:
        for source, before in originals.items():
            dest = repo / source.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(before)
        cli = repo / "wordfreq/__main__.py"
        original = cli.read_bytes()
        mutated = original.decode("utf-8")
        for old, new in replacements:
            assert old != new and mutated.count(old) == 1, old
            mutated = mutated.replace(old, new)
        ast.parse(mutated)
        for stage, expected_exit in (("baseline", 0), ("fault", 1), ("restored", 0)):
            cli.write_bytes(mutated.encode("utf-8") if stage == "fault" else original)
            started = datetime.datetime.now(datetime.timezone.utc).isoformat()
            tick = time.monotonic()
            result = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True)
            elapsed = time.monotonic() - tick
            (tmp_path / (stage + ".log")).write_text(result.stdout + result.stderr, encoding="utf-8")
            report = tmp_path / "result.xml"
            assert report.is_file(), result.stdout + result.stderr
            shutil.copy2(report, tmp_path / (stage + ".xml"))
            evidence = ET.parse(report).getroot()
            cases = evidence.findall(".//testcase")
            failures = evidence.findall(".//failure")
            current = {(case.get("classname"), case.get("name")) for case in cases}
            expected_names = {("tests.test_reverse", target.split("::", 1)[1]) for target in targets}
            records.append(dict(stage=stage, command=command, cwd=str(repo), started=started, elapsed=elapsed,
                                exitCode=result.returncode, nodes=sorted(current), tests=len(cases), failures=len(failures)))
            (tmp_path / "runs.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
            assert result.returncode == expected_exit, result.stdout + result.stderr
            assert len(cases) == len(current) == len(targets)
            assert current == expected_names
            assert not evidence.findall(".//error") and not evidence.findall(".//skipped")
            if stage == "baseline":
                names = current
                saved_inputs = {p.relative_to(tmp_path / "nested"): p.read_bytes()
                                for p in (tmp_path / "nested").rglob("input.txt")}
                # No-read parser targets deliberately do not create an input file.
                assert saved_inputs or all("::test_reverse_parser[" in target for target in targets)
            assert current == names
            assert {p.relative_to(tmp_path / "nested"): p.read_bytes()
                    for p in (tmp_path / "nested").rglob("input.txt")} == saved_inputs
            if stage == "fault":
                assert len(failures) == len(targets)
                assert all("AssertionError" in (failure.text or "") and
                           "assert " in (failure.text or "") for failure in failures)
                assert all("assert_reverse_rows" in (failure.text or "") or
                           "assert_reverse_no_read" in (failure.text or "") for failure in failures)
            else:
                assert not failures
                assert cli.read_bytes() == original
    finally:
        if (repo / "wordfreq/__main__.py").exists():
            (repo / "wordfreq/__main__.py").write_bytes(originals[ROOT / "wordfreq/__main__.py"])
        assert all(source.read_bytes() == before for source, before in originals.items())
        assert all((repo / source.relative_to(ROOT)).read_bytes() == before for source, before in originals.items())


@pytest.mark.parametrize("mutation", ["M1", "M2", "M3", "M4", "M5", "M6", "M7"])
def test_reverse_faults(tmp_path, mutation):
    end = "    if args.reverse:\n        pairs = list(reversed(pairs))\n"
    sort = '    if args.sort == "word":\n        pairs = sorted(pairs, key=lambda wc: wc[0])\n'
    mutations = {
        "M1": ([("pairs = top_words(maximum_length_filtered_counts, args.top)",
                  "pairs = list(reversed(top_words(maximum_length_filtered_counts, len(maximum_length_filtered_counts))))[:args.top]"),
                 (end, "")], ["tests/test_reverse.py::test_reverse_tracer[S18-default-text]",
                               "tests/test_reverse.py::test_reverse_tracer[S18-default-json]"]),
        "M2": ([(sort + end, end + sort)], ["tests/test_reverse.py::test_reverse_tracer[S05-word-text]",
                                                          "tests/test_reverse.py::test_reverse_tracer[S05-word-json]"]),
        "M3": ([(end, '    for _ in range((sys.argv[1:] if argv is None else argv).count("--reverse")):\n'
                       '        pairs = list(reversed(pairs))\n')],
                ["tests/test_reverse.py::test_reverse_parser[S07-repeat-2]"]),
        "M4": ([("output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)",
                  "output = formatter(pairs, total_count=sum(count for _, count in pairs)) if args.percent else formatter(pairs)")],
                ["tests/test_reverse.py::test_reverse_composition[S19-total8-word-percent-text]",
                 "tests/test_reverse.py::test_reverse_composition[S19-total8-word-percent-json]"]),
        "M5": ([(', "--max-length", "--reverse", "--word-first"}', ', "--max-length", "--word-first"}')],
                ["tests/test_reverse.py::test_reverse_parser[S10---rev]"]),
        "M6": ([("    args = parser.parse_args(argv)",
                  '    if "--rev" in (sys.argv[1:] if argv is None else argv):\n'
                  '        parser.error("unrecognized arguments: --rev")\n'
                  '    args = parser.parse_args(argv)')],
                ["tests/test_reverse.py::test_reverse_parser[S11-rev-help]"]),
        "M7": ([('WordfreqParser(prog="wordfreq", formatter_class=ExclusionHelpFormatter)',
                  'WordfreqParser(prog="wordfreq", formatter_class=ExclusionHelpFormatter, allow_abbrev=False)')],
                ["tests/test_reverse.py::test_reverse_existing_arguments[S23---so-json-percent]"]),
    }
    assert_reverse_fault_copy(tmp_path, *mutations[mutation])


# Verbatim headings in canonical order, not approximate descriptions or inferred requirements.
REVERSE_SCENARIOS = {
    "S01": ("既定値と明示 count の一致", ("test_reverse_compatibility",)),
    "S02": ("既定順と count の最終反転", ("test_reverse_output",)),
    "S03": ("選択済みの語を昇順表示", ("test_reverse_compatibility",)),
    "S04": ("非 ASCII 文字も符号位置順に並ぶ", ("test_reverse_compatibility",)),
    "S05": ("単語順の反転と上位選択の分離", ("test_reverse_tracer", "test_reverse_output")),
    "S06": ("非 ASCII の逆順", ("test_reverse_output",)),
    "S07": ("反復は一度の指定と同じ", ("test_reverse_parser",)),
    "S08": ("等号形式の値を拒否", ("test_reverse_parser",)),
    "S09": ("値付き指定とhelpは処理順による", ("test_reverse_parser",)),
    "S10": ("一意な短縮形も拒否", ("test_reverse_parser",)),
    "S11": ("短縮形があってもhelpは終了できる", ("test_reverse_parser",)),
    "S12": ("選択肢エラーが短縮形より優先", ("test_reverse_parser",)),
    "S13": ("短縮形とファイル名欠落", ("test_reverse_parser",)),
    "S14": ("短縮形が数値下限より優先", ("test_reverse_parser",)),
    "S15": ("全絞り込みとの共通部分を先に選ぶ", ("test_reverse_composition",)),
    "S16": ("同頻度の選択境界を変えない", ("test_reverse_output",)),
    "S17": ("既定件数で選んだ列だけを反転", ("test_reverse_output",)),
    "S18": ("両形式の具体出力", ("test_reverse_tracer", "test_reverse_output")),
    "S19": ("割合は絞り込みや反転で変わらない", ("test_reverse_composition",)),
    "S20": ("空結果を変えない", ("test_reverse_empty_single",)),
    "S21": ("1件結果を変えない", ("test_reverse_empty_single",)),
    "S22": ("省略時の回帰照合", ("test_reverse_compatibility",)),
    "S23": ("既存省略形と完全名限定", ("test_reverse_existing_arguments",)),
    "S24": ("値の位置の逆順指定は値欠落", ("test_reverse_existing_arguments",)),
    "S25": ("逆順名と同じ除外値は等号で渡す", ("test_reverse_existing_arguments",)),
    "S26": ("引数終端後はファイル名", ("test_reverse_existing_arguments",)),
    "S27": ("入力失敗を空結果で隠さない", ("test_reverse_input_errors",)),
    "S28": ("入力なしで逆順の用途を読む", ("test_reverse_help_contract",)),
    "S29": ("既存help互換比較の限定保守", ("test_reverse_compatibility",)),
    "S30": ("具体的な期待値で誤りを検出", ("test_reverse_faults",)),
}


def test_reverse_scenario_traceability(tmp_path):
    import datetime
    import time

    spec = ROOT / "openspec/changes/r-53a5f190/specs/result-ordering/spec.md"
    headings = re.findall(r"^#### Scenario: (.+)$", spec.read_text(encoding="utf-8"), re.M)
    assert len(headings) == len(set(headings)) == len(REVERSE_SCENARIOS) == 30
    assert headings == [value[0] for value in REVERSE_SCENARIOS.values()]
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--collect-only",
               "tests/test_reverse.py", "tests/test_cli.py::test_max_length_compatibility"]
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    tick = time.monotonic()
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    (tmp_path / "collection.log").write_text(result.stdout + result.stderr, encoding="utf-8")
    nodes = [line for line in result.stdout.splitlines() if line.startswith("tests/") and "::" in line]
    (tmp_path / "collection.json").write_text(json.dumps(dict(command=command, cwd=str(ROOT), started=started,
        elapsed=time.monotonic()-tick, exitCode=result.returncode, nodes=nodes), indent=2), encoding="utf-8")
    assert result.returncode == 0 and nodes and len(nodes) == len(set(nodes))
    mapping = {}
    for sid, (heading, functions) in REVERSE_SCENARIOS.items():
        matched = [node for node in nodes if node.split("::", 1)[1].split("[", 1)[0] in functions and
                   (sid == "S30" or re.search(r"(?:\[|-)" + sid + r"(?:-|\])", node))]
        assert matched, (sid, heading)
        if sid == "S29":
            old = [node for node in nodes if node.startswith("tests/test_cli.py::test_max_length_compatibility[help-columns-")]
            assert len(old) == 3
            matched += old
        mapping[sid] = dict(heading=heading, nodes=matched)
    (tmp_path / "scenario-nodes.json").write_text(json.dumps(mapping, ensure_ascii=False, indent=2), encoding="utf-8")
