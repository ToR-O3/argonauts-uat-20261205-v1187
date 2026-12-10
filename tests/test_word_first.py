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


def assert_word_first_success(tmp_path, monkeypatch, capsys, content, options, expected):
    """Match the real CLI and instrumented real read against a literal oracle."""
    from wordfreq.__main__ import FileSource, main

    path = tmp_path / "input.txt"
    before = content.encode("utf-8")
    path.write_bytes(before)
    argv = [str(path), *options]
    result = run_word_first_cli(*argv)
    assert type(result.returncode) is int
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    assert result.stdout.encode("utf-8") == expected.encode("utf-8")
    read = Mock(wraps=FileSource(str(path)).read_text)
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exited:
        main(argv)
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (0, expected, "")
    read.assert_called_once_with()
    assert path.read_bytes() == before
    return result


@pytest.mark.parametrize("word_first", [None, False, True], ids=["omitted", "False", "True"])
@pytest.mark.parametrize("total", ["omitted", None, 3], ids=["total-omitted", "total-None", "total-3"])
def test_word_first_formatter(monkeypatch, word_first, total):
    from unittest.mock import call
    from wordfreq import formatters

    pairs = [("z", 1), ("日本語\tstrasse\nσ", 2)]
    original = pairs.copy()
    identities = [id(pair) for pair in pairs]
    options = {} if word_first is None else {"word_first": word_first}
    if total != "omitted":
        options["total_count"] = total
    helper = Mock(wraps=formatters._format_percent)
    monkeypatch.setattr(formatters, "_format_percent", helper)
    if total == 3:
        expected = ("z\t1\t33.33%\n日本語\tstrasse\nσ\t2\t66.67%\n" if word_first else
                    "1\tz\t33.33%\n2\t日本語\tstrasse\nσ\t66.67%\n")
    else:
        expected = ("z\t1\n日本語\tstrasse\nσ\t2\n" if word_first else
                    "1\tz\n2\t日本語\tstrasse\nσ\n")
    assert formatters.format_text(pairs, **options) == expected
    assert pairs == original and [id(pair) for pair in pairs] == identities
    assert helper.call_args_list == ([call(1, 3), call(2, 3)] if total == 3 else [])
    if total == 3:
        helper.reset_mock()
        half = [("apple", 1)]
        assert formatters.format_text(half, total_count=32, **({} if word_first is None else
            {"word_first": word_first})) == ("apple\t1\t3.13%\n" if word_first else "1\tapple\t3.13%\n")
        helper.assert_called_once_with(1, 32)
        assert half == [("apple", 1)]


_WORD_FIRST_COLUMN_CASES = [
    *(pytest.param("apple apple banana cherry", (*fmt, *flag, "--top", "1", *pct), expected,
                   id=f"W08-P01-P03-{format_id}-{enabled}-{percent}")
      for format_id, fmt in (("default", ()), ("text", ("--format", "text")))
      for enabled, flag in ((False, ()), (True, ("--word-first",)))
      for percent, pct, expected in (
          (False, (), "apple\t2\n" if enabled else "2\tapple\n"),
          (True, ("--percent",), "apple\t2\t50.00%\n" if enabled else "2\tapple\t50.00%\n"))),
    *(pytest.param("apple apple", ("--format", "text", *flag, "--percent"), expected,
                   id=f"P02-P04-{enabled}")
      for enabled, flag, expected in ((False, (), "2\tapple\t100.00%\n"),
                                     (True, ("--word-first",), "apple\t2\t100.00%\n"))),
    pytest.param("Zebra zebra zebra beta beta alpha", ("--word-first", "--top", "2", "--sort", "word"),
                 "beta\t2\nzebra\t3\n", id="W09-O03-top-before-word"),
    pytest.param("Zebra zebra zebra beta beta alpha", ("--word-first", "--top", "2", "--sort", "word", "--reverse"),
                 "zebra\t3\nbeta\t2\n", id="W09-reverse-last"),
    pytest.param("zebra zebra zebra beta beta alpha", ("--top", "2", "--sort", "word"),
                 "2\tbeta\n3\tzebra\n", id="O01-count-first"),
    pytest.param("the the long long long bb bb a", ("--word-first", "--exclude", "THE", "--min-count", "2",
                 "--max-count", "2", "--min-length", "2", "--max-length", "2", "--top", "1", "--sort", "word", "--percent"),
                 "bb\t2\t33.33%\n", id="W10-E3-all-options"),
    pytest.param("apple " + "z " * 31, ("--word-first", "--percent", "--max-count", "1"),
                 "apple\t1\t3.13%\n", id="W11-E6-half-up"),
    pytest.param("a bb bb ccc ccc ccc", ("--word-first", "--min-count", "2", "--percent"),
                 "ccc\t3\t50.00%\nbb\t2\t33.33%\n", id="E3-min-count-1-2-3"),
    pytest.param("a bb bb ccc ccc ccc", ("--word-first", "--max-count", "2", "--percent"),
                 "bb\t2\t33.33%\na\t1\t16.67%\n", id="E3-max-count-1-2-3"),
    pytest.param("a bb ccc", ("--word-first", "--min-length", "2", "--percent"),
                 "bb\t1\t33.33%\nccc\t1\t33.33%\n", id="E3-min-length-1-2-3"),
    pytest.param("a bb ccc", ("--word-first", "--max-length", "2", "--percent"),
                 "a\t1\t33.33%\nbb\t1\t33.33%\n", id="E3-max-length-1-2-3"),
    pytest.param("a bb bb ccc ccc ccc", ("--word-first", "--min-count", "2", "--max-count", "2"),
                 "bb\t2\n", id="E3-count-exact-two"),
    pytest.param("A ß FFI", ("--word-first", "--min-length", "2", "--max-length", "2", "--percent"),
                 "ss\t1\t33.33%\n", id="E2-E3-casefold-length-1-2-3"),
    pytest.param("Straße STRASSE Σ σ ς 日本語 É é", ("--word-first", "--percent", "--sort", "word"),
                 "strasse\t2\t25.00%\né\t2\t25.00%\nσ\t3\t37.50%\n日本語\t1\t12.50%\n", id="E2-E5-Unicode-ASCII-percent"),
]


@pytest.mark.parametrize("content,options,expected", _WORD_FIRST_COLUMN_CASES)
def test_word_first_columns_percent(tmp_path, monkeypatch, capsys, content, options, expected):
    assert_word_first_success(tmp_path, monkeypatch, capsys, content, options, expected)


@pytest.mark.parametrize("word_first", [False, True], ids=["legacy", "word-first"])
@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True], ids=["plain", "percent"])
@pytest.mark.parametrize("sort", [None, "count", "word"], ids=["default", "count", "word"])
@pytest.mark.parametrize("reverse", [False, True], ids=["forward", "reverse"])
def test_word_first_pipeline(tmp_path, monkeypatch, capsys, word_first, output_format, percent, sort, reverse):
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
    predecessors = dict(zip(list(expected)[1:], list(expected)[:-1]))
    limits = {"filter_min_count": 2, "filter_max_count": 3, "filter_by_length": 2,
              "filter_max_length": 4, "top_words": 2}
    tokens_real, total_real = cli.iter_tokens, cli.total_words
    formatter_name = "format_" + output_format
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
                assert len(args) == 1 and args[0] is values["tokens"]
            else:
                assert args[0] is values[predecessors[name]] and len(args) == 2
                assert args[1] == (frozenset({"the"}) if name == "exclude_counts" else limits[name])
            result = originals[name](*args)
            assert result == expected[name]
            if isinstance(result, Counter):
                assert type(result) is Counter
                assert all(result is not prior for prior in values.values() if isinstance(prior, Counter))
            else:
                assert type(result) is list
            values[name], snapshots[name] = result, result.copy()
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
        result = builtins.sorted(pairs, key=key)
        assert result == [("bb", 2), ("long", 3)] and result is not pairs
        values["display"], snapshots["display"] = result, result.copy()
        return result

    def display_reverse(pairs):
        calls.append("reverse")
        upstream = values["display"] if sort == "word" else values["top_words"]
        assert reverse and pairs is upstream
        values["reverse_input"] = pairs
        return builtins.reversed(pairs)

    # These row oracles are fixed independently of the product pipeline.
    rows = ({(False, False): [("long", 3, "25.00"), ("bb", 2, "16.67")],
             (True, False): [("bb", 2, "16.67"), ("long", 3, "25.00")],
             (False, True): [("bb", 2, "16.67"), ("long", 3, "25.00")],
             (True, True): [("long", 3, "25.00"), ("bb", 2, "16.67")]}[(sort == "word", reverse)])

    def formatter(pairs, **kwargs):
        calls.append("formatter")
        upstream = values["display"] if sort == "word" else values["top_words"]
        assert type(pairs) is list and pairs == [(w, c) for w, c, _ in rows]
        assert (pairs is not upstream) if reverse else (pairs is upstream)
        wanted = {"total_count": 12} if percent else {}
        if output_format == "text" and word_first:
            wanted["word_first"] = True
        assert kwargs == wanted
        if percent:
            assert kwargs["total_count"] is values["total"]
        values["final"], snapshots["final"] = pairs, pairs.copy()
        return formatter_real(pairs, **kwargs)

    for name in expected:
        monkeypatch.setattr(cli, name, wrap(name))
    monkeypatch.setattr(cli, "iter_tokens", tokens)
    monkeypatch.setattr(cli, "total_words", total)
    monkeypatch.setattr(cli, "sorted", display_sort, raising=False)
    monkeypatch.setattr(cli, "reversed", display_reverse, raising=False)
    monkeypatch.setattr(cli, formatter_name, formatter)
    unused = Mock(side_effect=AssertionError("only selected formatter may run"))
    monkeypatch.setattr(cli, "format_text" if output_format == "json" else "format_json", unused)
    path = tmp_path / "input.txt"
    path.write_bytes(before)
    read = Mock(wraps=cli.FileSource(str(path)).read_text)
    monkeypatch.setattr(cli.FileSource, "read_text", read)
    argv = [str(path), "--exclude", "THE", "--min-count", "2", "--max-count", "3", "--min-length", "2",
            "--max-length", "4", "--top", "2", "--format", output_format]
    for enabled, extra in ((sort is not None, ("--sort", sort)), (percent, ("--percent",)),
                           (reverse, ("--reverse",)), (word_first, ("--word-first",))):
        if enabled:
            argv.extend(extra)
    # Subprocess gives an independent execution without the in-process spies.
    result = run_word_first_cli(*argv)
    if output_format == "text":
        oracle = "".join((f"{w}\t{c}" if word_first else f"{c}\t{w}") +
                         (f"\t{p}%" if percent else "") + "\n" for w, c, p in rows)
    else:
        oracle = "[" + ", ".join(f'{{"word": "{w}", "count": {c}' +
                     (f', "percent": "{p}"' if percent else "") + "}" for w, c, p in rows) + "]\n"
    assert type(result.returncode) is int
    assert (result.returncode, result.stdout, result.stderr) == (0, oracle, "")
    with pytest.raises(SystemExit) as exited:
        cli.main(argv)
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (0, oracle, "")
    assert calls == ["tokens", "count_words", "exclude_counts", *(["total"] if percent else []),
                     "filter_min_count", "filter_max_count", "filter_by_length", "filter_max_length", "top_words",
                     *(["sort"] if sort == "word" else []), *(["reverse"] if reverse else []), "formatter"]
    for name, snapshot in snapshots.items():
        assert values[name] == snapshot
    read.assert_called_once_with()
    unused.assert_not_called()
    assert path.read_bytes() == before


@pytest.mark.parametrize("word_first", [None, False, True], ids=["omitted", "False", "True"])
@pytest.mark.parametrize("total", ["omitted", None, 0], ids=["total-omitted", "total-None", "total-0"])
def test_word_first_formatter_empty(monkeypatch, word_first, total):
    from wordfreq import formatters

    helper = Mock(side_effect=AssertionError("empty pairs must not calculate percentage"))
    monkeypatch.setattr(formatters, "_format_percent", helper)
    pairs = []
    options = {} if word_first is None else {"word_first": word_first}
    if total != "omitted":
        options["total_count"] = total
    assert formatters.format_text(pairs, **options) == ""
    assert pairs == []
    helper.assert_not_called()


_WORD_FIRST_EMPTY_REASONS = [
    pytest.param("", (), id="empty"),
    pytest.param("!!! ... ---", (), id="symbols"),
    pytest.param("apple apple", ("--exclude", "APPLE"), id="excluded"),
    pytest.param("apple apple", ("--min-count", "3"), id="counts-out"),
    pytest.param("apple apple", ("--max-length", "4"), id="lengths-out"),
    pytest.param("apple apple", ("--min-count", "3", "--max-count", "2"), id="counts-inverted"),
    pytest.param("apple apple", ("--min-length", "3", "--max-length", "2"), id="lengths-inverted"),
]


@pytest.mark.parametrize("content,bounds", _WORD_FIRST_EMPTY_REASONS)
@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True], ids=["plain", "percent"])
@pytest.mark.parametrize("sort", [None, "count", "word"], ids=["default", "count", "word"])
@pytest.mark.parametrize("word_first", [False, True], ids=["legacy", "word-first"])
def test_word_first_empty(tmp_path, monkeypatch, capsys, content, bounds, output_format, percent, sort, word_first):
    options = ["--format", output_format, *bounds]
    if word_first:
        options.append("--word-first")
    if percent:
        options.append("--percent")
    if sort is not None:
        options += ["--sort", sort]
    assert_word_first_success(tmp_path, monkeypatch, capsys, content, options,
                              "" if output_format == "text" else "[]\n")


@pytest.mark.parametrize("invalid_utf8", [False, True], ids=["missing", "invalidUTF8"])
@pytest.mark.parametrize("output_format", ["text", "json"])
def test_word_first_input_errors(tmp_path, monkeypatch, capsys, invalid_utf8, output_format):
    from wordfreq.__main__ import FileSource, main

    path = tmp_path / "input.txt"
    before = b"apple\xff"
    if invalid_utf8:
        path.write_bytes(before)
    argv = [str(path), "--word-first", "--min-length", "3", "--max-length", "2", "--format", output_format]
    result = run_word_first_cli(*argv)
    assert type(result.returncode) is int
    assert (result.returncode, result.stdout) == (1, "")
    assert str(path) in result.stderr
    assert ("utf-8" if invalid_utf8 else "No such file or directory") in result.stderr
    assert "Traceback" not in result.stderr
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


_WORD_FIRST_LEGACY_CASES = [
    pytest.param("apple apple banana", ("--format", "json", "--top", "1"),
                 '[{"word": "apple", "count": 2}]\n', True, id="W12-plain"),
    pytest.param("apple apple banana", ("--format", "json", "--top", "1", "--percent"),
                 '[{"word": "apple", "count": 2, "percent": "66.67"}]\n', True, id="W12-percent"),
    pytest.param("é é", ("--format", "json"),
                 '[{"word": "\\u00e9", "count": 2}]\n', True, id="W14-ASCII-escape"),
    pytest.param("zebra zebra zebra beta beta alpha", ("--format", "json", "--top", "2", "--sort", "word"),
                 '[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]\n', True, id="O01-O03-JSON-order"),
    pytest.param("apple apple banana", (), "2\tapple\n1\tbanana\n", False, id="W13-default"),
    pytest.param("apple apple banana", ("--percent",),
                 "2\tapple\t66.67%\n1\tbanana\t33.33%\n", False, id="W13-default-percent"),
    pytest.param("apple apple banana", ("--format", "text"), "2\tapple\n1\tbanana\n", False, id="W13-text"),
    pytest.param("apple apple banana", ("--format", "text", "--percent"),
                 "2\tapple\t66.67%\n1\tbanana\t33.33%\n", False, id="W13-text-percent"),
    pytest.param("apple", ("--word-first",), "apple\t1\n", False, id="E1-single-apple"),
    pytest.param("apple", ("--word-first", "--percent"), "apple\t1\t100.00%\n", False, id="E1-E4-single-apple-percent"),
]


@pytest.mark.parametrize("content,options,expected,compare_flag", _WORD_FIRST_LEGACY_CASES)
def test_word_first_json_legacy(tmp_path, monkeypatch, capsys, content, options, expected, compare_flag):
    # Compare raw bytes as well as each literal oracle; do not normalize JSON.
    plain = assert_word_first_success(tmp_path, monkeypatch, capsys, content, options, expected)
    if compare_flag:
        flagged = assert_word_first_success(tmp_path, monkeypatch, capsys, content,
                                            (*options, "--word-first"), expected)
        assert plain.stdout.encode("utf-8") == flagged.stdout.encode("utf-8")
        assert flagged.stdout.isascii()


WORDFIRST_BASELINE_COMMIT = "4c37025fb6705054810a343193bde5141b9992e5"


@pytest.fixture(scope="session")
def word_first_legacy_repo(tmp_path_factory):
    repo = tmp_path_factory.mktemp("word-first-baseline") / "legacy-product"
    assert repo.resolve().is_relative_to(Path(os.environ["TMPDIR"]).resolve())
    for name in ("__init__.py", "__main__.py", "aggregator.py", "formatters.py", "sources.py", "tokenizer.py"):
        relative = "wordfreq/" + name
        result = subprocess.run(["git", "show", WORDFIRST_BASELINE_COMMIT + ":" + relative],
                                cwd=ROOT, capture_output=True, timeout=10)
        if result.returncode:
            pytest.fail(f"Pinned word-first baseline unavailable: {relative}: {result.stderr!r}")
        path = repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(result.stdout)
        assert path.read_bytes() == result.stdout
    assert len(list((repo / "wordfreq").iterdir())) == 6
    return repo


# Every axis is independently enumerated; terminal IDs distinguish the expensive
# differential matrix from independent literal examples used for quick feedback.
from itertools import product

_WORD_FIRST_COMPAT_AXES = (
    ("text", "json"), (False, True), (None, "count", "word"), (None, "THE"),
    (None, 2), (None, 2), (None, 2), (None, 3), (None, 1, 2), (False, True),
)
_WORD_FIRST_COMPAT_TUPLES = tuple(product(*_WORD_FIRST_COMPAT_AXES))
assert len(_WORD_FIRST_COMPAT_TUPLES) == len(set(_WORD_FIRST_COMPAT_TUPLES))
assert len(_WORD_FIRST_COMPAT_TUPLES) == __import__("math").prod(map(len, _WORD_FIRST_COMPAT_AXES))
_WORD_FIRST_COMPAT_CASES = [
    pytest.param(content, options, expected, id="fixed-" + label)
    for label, content, options, expected in (
        ("apple", "apple apple banana", (), b"2\tapple\n1\tbanana\n"),
        ("beta-zebra", "zebra zebra zebra beta beta alpha", ("--top", "2", "--sort", "word"), b"2\tbeta\n3\tzebra\n"),
        ("unicode-json", "é é", ("--format", "json"), b'[{"word": "\\u00e9", "count": 2}]\n'),
        ("apple-percent", "apple apple banana cherry", ("--percent", "--top", "1"), b"2\tapple\t50.00%\n"),
    )
]
for _index, _axes in enumerate(_WORD_FIRST_COMPAT_TUPLES):
    _fmt, _pct, _sort, _exclude, _minc, _maxc, _minl, _maxl, _top, _rev = _axes
    _options = ["--format", _fmt]
    for _flag, _value in (("--sort", _sort), ("--exclude", _exclude), ("--min-count", _minc),
                          ("--max-count", _maxc), ("--min-length", _minl), ("--max-length", _maxl), ("--top", _top)):
        if _value is not None:
            _options.extend((_flag, str(_value)))
    if _pct:
        _options.append("--percent")
    if _rev:
        _options.append("--reverse")
    for _input_id, _content in (("empty", ""), ("unicode", "THE the Straße STRASSE Σ σ ς zebra zebra zebra beta beta alpha cc longword")):
        _WORD_FIRST_COMPAT_CASES.append(pytest.param(_content, tuple(_options), None,
            id=f"wave_terminal-{_index:04d}-{_input_id}-" + "-".join(map(str, _axes))))


@pytest.mark.parametrize("content,options,expected", _WORD_FIRST_COMPAT_CASES)
def test_word_first_compatibility(tmp_path, word_first_legacy_repo, content, options, expected):
    path = (tmp_path / "input.txt").resolve()
    before = content.encode("utf-8")
    path.write_bytes(before)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    # Identical environment, executable, absolute input path and argv; only cwd
    # differs. Never let PYTHONPATH choose the live checkout for the pinned CLI.
    env["PYTHONPATH"] = os.pathsep.join(p for p in env.get("PYTHONPATH", "").split(os.pathsep)
                                      if p and Path(p).resolve() != ROOT)
    assert "--word-first" not in options
    command = [sys.executable, "-m", "wordfreq", str(path), *options]
    old, current = (subprocess.run(command, cwd=cwd, env=env, capture_output=True, timeout=10)
                    for cwd in (word_first_legacy_repo, ROOT))
    assert type(old.returncode) is int and type(current.returncode) is int
    assert (old.returncode, old.stderr) == (0, b"")
    assert (current.returncode, current.stdout, current.stderr) == (old.returncode, old.stdout, old.stderr)
    if expected is not None:
        assert old.stdout == current.stdout == expected
    if "json" in options:
        flagged = subprocess.run([*command, "--word-first"], cwd=ROOT, env=env, capture_output=True, timeout=10)
        assert (flagged.returncode, flagged.stdout, flagged.stderr) == (0, old.stdout, b"")
    assert path.read_bytes() == before
