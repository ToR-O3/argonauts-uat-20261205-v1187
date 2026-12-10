"""Run the CLI in a real subprocess with separate output streams."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tomllib
import tempfile
import unittest
import pytest


@pytest.fixture(scope="session")
def max_length_legacy_repo(tmp_path_factory):
    """Restore only the six sources from the fixed pre-maximum-length commit."""
    repo = tmp_path_factory.mktemp("max-length-baseline") / "legacy-product"
    for name in ("__init__.py", "__main__.py", "aggregator.py", "formatters.py", "sources.py", "tokenizer.py"):
        relative = "wordfreq/" + name
        result = subprocess.run(
            ["git", "show", "01868c4398b998b50a87d174fffe99bd16ca996e:" + relative],
            cwd=ROOT, capture_output=True, timeout=10,
        )
        if result.returncode != 0:
            pytest.fail(f"Pinned maximum-length baseline unavailable: {relative}: {result.stderr!r}")
        path = repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(result.stdout)
    return repo


_MAX_LENGTH_COMPATIBILITY = [
    pytest.param(("longword longword a", ("--format", "text"), "2\tlongword\n1\ta\n"), id="S04-text"),
    pytest.param(("longword longword a", ("--format", "json"),
                  '[{"word": "longword", "count": 2}, {"word": "a", "count": 1}]\n'), id="S04-json"),
    pytest.param(("Straße STRASSE Σ σ ς", (), "3\tσ\n2\tstrasse\n"), id="unicode-fixed"),
    pytest.param(("the the z z z b b a", ("--exclude", "THE", "--max-count", "2", "--sort", "word", "--percent"),
                  "1\ta\t16.67%\n2\tb\t33.33%\n"), id="max-count-word-percent-fixed"),
    pytest.param(("a a b", ("--t", "1", "--f", "json", "--p", "--s", "word", "--e", "absent"),
                  '[{"word": "a", "count": 2, "percent": "66.67"}]\n'), id="abbreviations-fixed"),
    *(pytest.param((None, options, None), id=f"wave_terminal-S05-{fmt}-{percent}-{sort}-{top}-{minimum}-{maximum}-{length}-{exclude}")
      for fmt in ("text", "json") for percent in (False, True)
      for sort in (None, "count", "word") for top in (None, 1, 2)
      for minimum in (None, 1, 2) for maximum in (None, 1, 2)
      for length in (None, 1, 2) for exclude in (None, "THE")
      for options in [tuple(["--format", fmt] + (["--percent"] if percent else [])
                            + [item for flag, value in (("--sort", sort), ("--top", top),
                               ("--min-count", minimum), ("--max-count", maximum),
                               ("--min-length", length), ("--exclude", exclude))
                               if value is not None for item in (flag, str(value))])]),
    *(pytest.param(("b a a", options, None), id=f"legacy-error-{index}")
      for index, options in enumerate((
          *((flag, value) for flag in ("--top", "--min-count", "--max-count", "--min-length")
            for value in ("0", "abc")),
          *((flag,) for flag in ("--top", "--min-count", "--max-count", "--min-length")),
          ("--unknown", "x"), ("--format", "invalid"), ("--sort", "invalid"), ("--exclude",),
          ("--top", "-５"), ("--min-length", "-1_0"),
          ("--top", "0", "--max-count", "abc"), ("--min-c", "2"),
          ("--max-c", "2"), ("--min-l", "2")))),
    pytest.param(("pear", ("--",), None), id="terminator"),
    *(pytest.param(("", ("--help",), None), id=f"help-columns-{width}") for width in (20, 40, 80)),
    pytest.param(("a a b", ("--t=1", "--f=json", "--p", "--s=word", "--ex=absent"), None), id="abbreviations-equals"),
]


@pytest.mark.parametrize("case", _MAX_LENGTH_COMPATIBILITY)
def test_max_length_compatibility(tmp_path, request, case):
    import re

    content, options, expected = case
    path = (tmp_path / "-filename").resolve()
    if expected is not None:
        before = content.encode("utf-8")
        path.write_bytes(before)
        result = run_cli(path, *options)
        assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
        assert path.read_bytes() == before
        return
    # Fixed specification oracles above deliberately do not require Git.
    legacy = request.getfixturevalue("max_length_legacy_repo")
    contents = ("", "THE the Straße STRASSE Σ σ ς z z b b a cc longword") if content is None else (content,)
    for text in contents:
        before = text.encode("utf-8")
        path.write_bytes(before)
        argv = [sys.executable, "-m", "wordfreq", str(path), *options]
        env = dict(os.environ)
        if "help-columns-" in request.node.name:
            env["COLUMNS"] = request.node.name.rsplit("-", 1)[1].rstrip("]")
            argv = [sys.executable, "-m", "wordfreq", "--help"]
        elif options == ("--",):
            argv = [sys.executable, "-m", "wordfreq", "--", str(path)]
        old = subprocess.run(argv, cwd=legacy, env=env, capture_output=True, timeout=10)
        new = subprocess.run(argv, cwd=ROOT, env=env, capture_output=True, timeout=10)
        assert path.read_bytes() == before
        assert new.returncode == old.returncode
        if options == ("--help",):
            assert old.returncode == 0 and old.stderr == new.stderr == b""
            # Match every existing option's complete description, not usage or
            # just its heading. Only the newly added option block is exempt.
            sections = []
            for output in (old.stdout, new.stdout):
                blocks = re.findall(r"^  (\S.*?)(?=^  \S|\Z)", output.decode(), re.M | re.S)
                sections.append({block.split()[0]: " ".join(block.split()) for block in blocks})
            assert "--reverse" not in sections[0] and "--reverse" in sections[1]
            reverse = sections[1].pop("--reverse")
            for meaning in ("no value", "disabled by default", "full option name only",
                            "finally reverse", "after --exclude", "--min-count", "--max-count",
                            "--min-length", "--max-length", "--top", "--sort", "text and JSON",
                            "percent values and denominator unchanged"):
                assert meaning in reverse
            assert "--max-length" not in sections[0] and "--max-length" in sections[1]
            added = sections[1].pop("--max-length")
            assert "keep words with length <= N" in added
            assert "--word-first" not in sections[0] and "--word-first" in sections[1]
            word_first = sections[1].pop("--word-first")
            for meaning in ("no value", "disabled by default", "full option name only",
                            "text: word<TAB>count",
                            "with --percent: word<TAB>count<TAB>percent%", "JSON unchanged"):
                assert meaning in word_first
            assert "--word-first WORD_FIRST" not in new.stdout.decode()
            assert sections[0] == sections[1]
            assert {"-h,", "--top", "--format", "--exclude", "--min-count", "--max-count",
                    "--min-length", "--sort", "--percent"} <= sections[0].keys()
        elif old.returncode == 2:
            assert old.stdout == new.stdout == b""
            assert new.stderr.splitlines()[-1:] == old.stderr.splitlines()[-1:]
            assert new.stderr.count(b"wordfreq: error:") == old.stderr.count(b"wordfreq: error:") == 1
            assert b"Traceback" not in new.stderr + old.stderr
        else:
            assert old.returncode == 0 and old.stderr == new.stderr == b""
            assert new.stdout == old.stdout


def assert_max_length_fault_copy(tmp_path, replacements, targets, keyword, expected_cases):
    """Prove baseline GREEN, intended AssertionError RED, same-node restored GREEN."""
    import ast
    import datetime
    import time
    import xml.etree.ElementTree as ET

    originals = {path: path.read_bytes() for path in (ROOT / "wordfreq").glob("*.py")}
    for name in ("test_cli.py", "test_aggregator.py"):
        path = ROOT / "tests" / name
        originals[path] = path.read_bytes()
    repo = tmp_path / "product-copy"
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
               "--basetemp=" + str(tmp_path / "nested"),
               "--junitxml=" + str(tmp_path / "result.xml"), *targets, "-k", keyword]
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    records, names = [], None
    try:
        shutil.copytree(ROOT / "wordfreq", repo / "wordfreq",
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        (repo / "tests").mkdir()
        for name in ("test_cli.py", "test_aggregator.py"):
            shutil.copy2(ROOT / "tests" / name, repo / "tests" / name)
        changes = {}
        for relative, replacement in replacements.items():
            path = repo / relative
            original = path.read_bytes()
            mutated = original.decode("utf-8")
            for old, new in replacement:
                assert old != new and mutated.count(old) == 1, (relative, old)
                mutated = mutated.replace(old, new)
            ast.parse(mutated)
            changes[path] = (original, mutated.encode("utf-8"))
        for stage, expected_exit in (("baseline", 0), ("fault", 1), ("restored", 0)):
            for path, (original, mutated) in changes.items():
                path.write_bytes(mutated if stage == "fault" else original)
            started = datetime.datetime.now(datetime.timezone.utc).isoformat()
            tick = time.monotonic()
            # Healthy mutation runs are not timeout-killed; evidence distinguishes
            # real assertion failures from collection, fixture and launch faults.
            result = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True)
            elapsed = time.monotonic() - tick
            (tmp_path / (stage + ".log")).write_text(result.stdout + result.stderr, encoding="utf-8")
            report = tmp_path / "result.xml"
            assert report.is_file(), result.stdout + result.stderr
            shutil.copy2(report, tmp_path / (stage + ".xml"))
            evidence = ET.parse(report).getroot()
            cases = evidence.findall(".//testcase")
            failures = evidence.findall(".//failure")
            current_names = {(case.get("classname"), case.get("name")) for case in cases}
            records.append(dict(stage=stage, command=command, cwd=str(repo), started=started,
                                elapsed=elapsed, exitCode=result.returncode, tests=len(cases),
                                failures=len(failures), nodes=sorted(current_names)))
            (tmp_path / "runs.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
            assert result.returncode == expected_exit, result.stdout + result.stderr
            assert len(cases) == len(current_names) == expected_cases
            assert not evidence.findall(".//error") and not evidence.findall(".//skipped")
            assert all(any(case.get("name", "").split("[", 1)[0] == target.rsplit("::", 1)[1]
                           for target in targets) for case in cases)
            if stage == "baseline":
                names = current_names
            assert current_names == names
            if stage == "fault":
                assert len(failures) == expected_cases
                assert all((failure.text or "").rstrip().endswith("AssertionError") for failure in failures)
            else:
                assert not failures
                assert all(path.read_bytes() == original for path, (original, _) in changes.items())
    finally:
        assert all(source.read_bytes() == before for source, before in originals.items())


@pytest.mark.parametrize("mutation", ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8"])
def test_max_length_mutations(tmp_path, mutation):
    cli = "wordfreq/__main__.py"
    mutations = {
        "M1": ({"wordfreq/aggregator.py": [("len(word) <= maximum", "len(word) < maximum")]},
               ["tests/test_aggregator.py::test_max_length_contract", "tests/test_cli.py::test_max_length_tracer"],
               "S01 or test_max_length_contract", 5),
        "M2": ({
            "wordfreq/tokenizer.py": [
                ("text: str, tokenizer: Callable[[str], list[str]] = default_tokenizer",
                 "text: str, tokenizer: Callable[[str], list[str]] = default_tokenizer, maximum: int | None = None"),
                ("return (token.casefold() for token in tokenizer(text))",
                 "return (token.casefold() for token in tokenizer(text) if maximum is None or len(token) <= maximum)")],
            cli: [("count_words(iter_tokens(text))", "count_words(iter_tokens(text, maximum=args.max_length))"),
                  ("filter_max_length(length_filtered_counts, args.max_length)", "filter_max_length(length_filtered_counts, None)")]},
               ["tests/test_cli.py::test_max_length_tracer"], "S02", 4),
        "M3": ({cli: [(
            "maximum_length_filtered_counts = filter_max_length(length_filtered_counts, args.max_length)\n"
            "    pairs = top_words(maximum_length_filtered_counts, args.top)",
            "maximum_length_filtered_counts = length_filtered_counts\n"
            "    pairs = [(word, count) for word, count in top_words(maximum_length_filtered_counts, args.top)\n"
            "             if args.max_length is None or len(word) <= args.max_length]")]},
               ["tests/test_cli.py::test_max_length_composition"], "S20", 2),
        "M4": ({cli: [("pairs = top_words(maximum_length_filtered_counts, args.top)",
                        "pairs = sorted(maximum_length_filtered_counts.items())[:args.top]")]},
               ["tests/test_cli.py::test_max_length_composition"], "S21", 2),
        "M5": ({cli: [("total_words(remaining_counts)",
                        "total_words(filter_max_length(remaining_counts, args.max_length))")]},
               ["tests/test_cli.py::test_max_length_composition"], "S22", 2),
        "M6": ({cli: [('parser.error("--max-length must be >= 1")',
                        'sys.stdout.write("[]\\n" if args.format == "json" else ""); sys.exit(0)')]},
               ["tests/test_cli.py::test_max_length_validation"], "S15-S30-0-space-valid", 1),
        "M7": ({cli: [('"--max-length", type=int, default=None', '"--max-length", type=int, default=1')]},
               ["tests/test_cli.py::test_max_length_compatibility"], "S04", 2),
        "M8": ({cli: [(
            'help=("keep words with length <= N; exclude words longer than N; "\n'
            '              "integer >= 1; Unicode code points after casefold; "\n'
            '              "no upper limit when omitted; full option name only"),',
            'help="",')]},
               ["tests/test_cli.py::test_max_length_help_contract"], "S26", 3),
    }
    assert_max_length_fault_copy(tmp_path, *mutations[mutation])


@pytest.mark.parametrize("columns", [20, 40, 80], ids=lambda value: f"S26-columns-{value}")
def test_max_length_help_contract(monkeypatch, capsys, columns):
    from unittest.mock import Mock
    import re
    from wordfreq.__main__ import FileSource, main

    monkeypatch.setenv("COLUMNS", str(columns))
    result = run_cli("--help")
    assert (result.returncode, result.stderr) == (0, "")
    read = Mock(side_effect=AssertionError("help must not read input"))
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exited:
        main(["--help"])
    captured = capsys.readouterr()
    assert (exited.value.code, captured.out, captured.err) == (0, result.stdout, "")
    read.assert_not_called()
    section = result.stdout.split("\n  --max-length N", 1)[1].split("\n  --sort", 1)[0]
    description = " ".join(section.split())
    for meaning in ("exclude words longer than N", "keep words with length <= N", "integer >= 1",
                    "Unicode code points after casefold", "no upper limit when omitted",
                    "full option name only"):
        assert meaning in description
    assert re.search(r"--\s+max-length|--max-\s+length", result.stdout) is None
    for option in ("--exclude WORD", "--min-count N", "--max-count N", "--min-length N",
                   "--sort {count,word}", "--percent", "--top TOP", "--format {text,json}"):
        assert option in " ".join(result.stdout.split())


@pytest.mark.parametrize("options,code,diagnostic", [
    pytest.param(("--max-length", "0", "--help"), 0, None, id="S27-zero-first"),
    pytest.param(("--help", "--max-length", "0"), 0, None, id="S27-help-first"),
    pytest.param(("--help", "--max-length", "abc"), 0, None, id="S28-help-first"),
    pytest.param(("--max-length", "abc", "--help"), 2,
                 "argument --max-length: invalid int value: 'abc'", id="S28-type-first"),
    pytest.param(("--help", "--max-length"), 0, None, id="S29-help-first"),
    pytest.param(("--max-length", "--help"), 2,
                 "argument --max-length: expected one argument", id="S29-missing-first"),
    *(pytest.param(options, 0, None, id="S27-all-ranges-" + order)
      for order, options in (("first", ("--help", "--top", "0", "--min-count", "0", "--min-length", "0", "--max-count", "0", "--max-length", "0")),
                             ("last", ("--top", "0", "--min-count", "0", "--min-length", "0", "--max-count", "0", "--max-length", "0", "--help")))),
])
def test_max_length_help_order(monkeypatch, capsys, options, code, diagnostic):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("help and parse errors must not read input"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert result.returncode == code
    if code == 0:
        normal = run_cli("--help")
        assert (normal.returncode, normal.stderr) == (0, "")
        assert (result.stdout, result.stderr) == (normal.stdout, "")
    else:
        assert result.stdout == ""
        assert result.stderr.splitlines()[-1] == "wordfreq: error: " + diagnostic
        assert result.stderr.count("wordfreq: error:") == 1
        assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exited:
        main(list(options))
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (code, result.stdout, result.stderr)
    read.assert_not_called()


@pytest.mark.parametrize("equals", [False, True], ids=["space", "equals"])
@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("content,maximum,rows", [
    pytest.param("a bb ccc bb", "2", [("bb", 2, ""), ("a", 1, "")], id="S01-boundary"),
    pytest.param("ß s SS", "1", [("s", 1, "")], id="S02-casefold"),
    pytest.param("é e\u0301", "1", [("e", 1, ""), ("é", 1, "")], id="S03-no-nfc"),
])
def test_max_length_tracer(tmp_path, equals, output_format, content, maximum, rows):
    path = tmp_path / "input.txt"
    before = content.encode("utf-8")
    path.write_bytes(before)
    options = ["--max-length=" + maximum] if equals else ["--max-length", maximum]
    assert_min_length_rows(run_cli(path, *options, "--format", output_format),
                           output_format, False, rows)
    assert path.read_bytes() == before


def assert_max_length_no_read(options, diagnostic, monkeypatch, capsys):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("maximum-length errors must precede input"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert (result.returncode, result.stdout) == (2, "")
    assert result.stderr.splitlines()[-1] == "wordfreq: error: " + diagnostic
    assert result.stderr.count("wordfreq: error:") == 1
    assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exited:
        main(list(options))
    captured = capsys.readouterr()
    assert type(exited.value.code) is int and exited.value.code == 2
    assert (captured.out, captured.err) == (result.stdout, result.stderr)
    read.assert_not_called()


_MAX_LENGTH_PARSER_CASES = [
    *(pytest.param(options, "unrecognized arguments: " + " ".join(options), id=f"S06-{flag}-{form}")
      for flag in ("--max-l", "--max-len", "--max")
      for form, options in (("space", (flag, "2")), ("equals", (flag + "=2",)))),
    *(pytest.param(options, "unrecognized arguments: " + " ".join(options), id=f"S08-{flag}-{form}")
      for flag in ("--min-c", "--max-c", "--min-l")
      for form, options in (("space", (flag, "2")), ("equals", (flag + "=2",)))),
    *(pytest.param(options, None, id=f"S09-{index}-{form}")
      for index, value in enumerate(("２", " 2 ", "+2", "0_2", "02"))
      for form, options in (("space", ("--max-length", value)), ("equals", ("--max-length=" + value,)))),
    *(pytest.param(options + ("--max-length", "2"), None, id=f"{scenario}-{form}")
      for scenario, value in (("S10-zero-then-two", "0"), ("S12-negative-underscore-then-two", "-1_0"))
      for form, options in (("space", ("--max-length", value)), ("equals", ("--max-length=" + value,)))),
    *(pytest.param(options, "argument --max-length: invalid int value: " + repr(value), id=f"S11-{value}-{form}")
      for value in ("abc", "2.5", "2e0", "0x2", "")
      for form, options in (("space", ("--max-length", value)), ("equals", ("--max-length=" + value,)))),
    *(pytest.param(options + ("--max-length", "2"), "argument --max-length: invalid int value: 'abc'", id=f"S11-no-rescue-{form}")
      for form, options in (("space", ("--max-length", "abc")), ("equals", ("--max-length=abc",)))),
    *(pytest.param(("--max-length", *following), "argument --max-length: expected one argument", id=f"S11-missing-{index}")
      for index, following in enumerate(((), ("--unknown",), ("--top", "2"), ("--help",), ("--",), ("--max-length", "2")))),
    pytest.param(("--t", "1", "--f", "json", "--p", "--s", "word", "--e", "absent", "--max-length", "1"),
                 None, id="S07-existing-abbreviations"),
    pytest.param(("--max-length", "4", "--", "-filename"), None, id="S08-terminator"),
    pytest.param((), None, id="S09-default-and-reuse"),
    pytest.param(("--max-length", "1" + "0" * 100), None, id="S09-huge-convertible"),
    pytest.param(("--max-length=-1_0", "-1_0"), "unrecognized arguments: -1_0", id="S13-no-equals-leak"),
    *(pytest.param(("--max-length", "2", flag, value), diagnostic, id=f"S08-legacy-{flag}-{value}")
      for flag, value, diagnostic in (
          ("--exclude", "-５", "argument --exclude: expected one argument"),
          ("--top", "-５", "--top must be >= 1"),
          ("--min-length", "-1_0", "argument --min-length: expected one argument"
           if sys.version_info < (3, 14) else "--min-length must be >= 1"))),
]


@pytest.mark.parametrize("options,diagnostic", _MAX_LENGTH_PARSER_CASES)
def test_max_length_parser(tmp_path, monkeypatch, capsys, options, diagnostic):
    from wordfreq.__main__ import build_parser, main

    if diagnostic is not None:
        assert_max_length_no_read([str(tmp_path / "missing"), *options], diagnostic, monkeypatch, capsys)
        return
    if options == ():
        parser = build_parser()
        assert parser.parse_args(["unused"]).max_length is None
        for bad in (["--max-length"], ["unused", "--max-length", "--unknown"]):
            with pytest.raises(SystemExit) as exited:
                parser.parse_args(bad)
            assert exited.value.code == 2
            capsys.readouterr()
            assert not getattr(parser, "_pending_max_length", False)
        assert parser.parse_args(["unused", "--max-length", "-1_0"]).max_length == -10
        assert parser.parse_args(["unused", "--top", "-５"]).top == -5
        assert parser.parse_args(["unused"]).max_length is None
        # Real and ambiguous actions retain the parent's classification.
        parser.add_argument("-1_0", action="store_true", dest="real_option")
        with pytest.raises(SystemExit) as exited:
            parser.parse_args(["unused", "--max-length", "-1_0"])
        assert exited.value.code == 2
        assert "argument --max-length: expected one argument" in capsys.readouterr().err
        parser.add_argument("--extra")
        parser._parse_optional("--max-length")
        candidates = parser._parse_optional("--e")
        assert candidates is not None
        assert {item[0] for item in candidates} == {
            parser._option_string_actions["--exclude"], parser._option_string_actions["--extra"]}
        assert not getattr(parser, "_pending_max_length", False)
        return
    if "--" in options:
        path = tmp_path / "-filename"
        path.write_text("pear", encoding="utf-8")
        result = subprocess.run([sys.executable, "-m", "wordfreq", *options], cwd=tmp_path,
                                env={**os.environ, "PYTHONPATH": str(ROOT)}, capture_output=True, text=True, timeout=10)
        assert (result.returncode, result.stdout, result.stderr) == (0, "1\tpear\n", "")
        parsed = build_parser().parse_args(list(options))
        assert (parsed.filename, parsed.max_length) == ("-filename", 4)
        return
    abbreviation = "--t" in options
    huge = "1" + "0" * 100 in options
    content = "a a b" if abbreviation else "a bb ccc"
    path = tmp_path / "input.txt"
    before = content.encode("utf-8")
    path.write_bytes(before)
    expected = ('[{"word": "a", "count": 2, "percent": "66.67"}]\n' if abbreviation
                else "1\ta\n1\tbb\n" + ("1\tccc\n" if huge else ""))
    argv = [str(path), *options]
    result = run_cli(*argv)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    with pytest.raises(SystemExit) as exited:
        main(argv)
    captured = capsys.readouterr()
    assert (exited.value.code, captured.out, captured.err) == (0, expected, "")
    assert path.read_bytes() == before


@pytest.mark.parametrize("existing", [False, True], ids=["missing", "valid"])
@pytest.mark.parametrize("options,diagnostic", [
    *(pytest.param(options, "--max-length must be >= 1", id=f"S15-S30-{value}-{form}")
      for value in ("0", "-1")
      for form, options in (("space", ("--max-length", value)), ("equals", ("--max-length=" + value,)))),
    *(pytest.param(options, "--max-length must be >= 1", id=f"S13-negative-underscore-{form}")
      for form, options in (("space", ("--max-length", "-1_0")), ("equals", ("--max-length=-1_0",)))),
    pytest.param(("--max-length", "2", "--max-length", "0"), "--max-length must be >= 1", id="S16-last-zero"),
    *(pytest.param((flag, "0", "--max-length", "0"), flag + " must be >= 1", id=f"S17-range-{flag}")
      for flag in ("--top", "--min-count", "--min-length", "--max-count")),
    pytest.param(("--top", "0", "--max-length", "abc"), "argument --max-length: invalid int value: 'abc'", id="S17-parse-before-top"),
    pytest.param(("--max-length", "abc", "--top", "0"), "argument --max-length: invalid int value: 'abc'", id="S17-parse-before-top-reverse"),
])
def test_max_length_validation(tmp_path, monkeypatch, capsys, existing, options, diagnostic):
    path = tmp_path / "input.txt"
    if existing:
        path.write_bytes(b"a bb ccc")
    assert_max_length_no_read([str(path), *options], diagnostic, monkeypatch, capsys)
    if existing:
        assert path.read_bytes() == b"a bb ccc"
    else:
        assert not path.exists()


@pytest.mark.parametrize("equals", [False, True], ids=["S14-space", "S14-equals"])
@pytest.mark.parametrize("negative", [False, True], ids=["positive", "negative"])
@pytest.mark.parametrize("repeated", [False, True], ids=["alone", "no-rescue"])
def test_max_length_digit_limit(tmp_path, monkeypatch, capsys, equals, negative, repeated):
    limit = sys.get_int_max_str_digits()
    assert limit > 0, "Verification requires a finite integer digit limit; STOP"
    value = ("-" if negative else "") + "9" * (limit + 1)
    with pytest.raises(ValueError, match="limit"):
        int(value)
    options = ["--max-length=" + value] if equals else ["--max-length", value]
    if repeated:
        options += ["--max-length", "2"]
    assert_max_length_no_read([str(tmp_path / "missing"), *options],
                              "argument --max-length: invalid int value: " + repr(value), monkeypatch, capsys)
    assert sys.get_int_max_str_digits() == limit
    with pytest.raises(ValueError, match="limit"):
        int(value)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("content,options,rows", [
    pytest.param("a a bb bb cc cc ddd ddd eeee eeee ff ff ff",
                 ("--exclude", "BB", "--min-count", "2", "--max-count", "2", "--min-length", "2", "--max-length", "3"),
                 [("cc", 2, ""), ("ddd", 2, "")], id="S18-all-conditions"),
    pytest.param("a bb ccc", ("--min-length", "3", "--max-length", "2"), [], id="S19-inverted"),
    pytest.param("long long long z z b b a", ("--max-length", "1", "--top", "2"),
                 [("b", 2, ""), ("z", 2, "")], id="S20-filter-before-top"),
    pytest.param("long long long long z z z b b a", ("--max-length", "1", "--top", "2", "--sort", "word"),
                 [("b", 2, ""), ("z", 3, "")], id="S21-top-before-word"),
    pytest.param("the the long long long bb bb a",
                 ("--exclude", "THE", "--min-count", "2", "--max-count", "2", "--min-length", "2",
                  "--max-length", "2", "--top", "1", "--sort", "word", "--percent"),
                 [("bb", 2, "33.33")], id="S22-total-six"),
    pytest.param("a bb bb ccc", ("--max-length", "2"), [("bb", 2, ""), ("a", 1, "")], id="S23-both-formats"),
    pytest.param("ll kk jj ii hh gg ff ee dd cc bb aa", ("--max-length", "2"),
                 [(word, 1, "") for word in ("aa", "bb", "cc", "dd", "ee", "ff", "gg", "hh", "ii", "jj")], id="default-ten"),
    pytest.param("long long a bb", ("--max-length", "1", "--top", "10"), [("a", 1, "")], id="no-refill"),
    pytest.param("a " + "long " * 31, ("--max-length", "1", "--percent"), [("a", 1, "3.13")], id="half-up"),
])
def test_max_length_composition(tmp_path, monkeypatch, capsys, output_format, content, options, rows):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    path = tmp_path / "input.txt"
    before = content.encode("utf-8")
    path.write_bytes(before)
    argv = [str(path), *options, "--format", output_format]
    result = run_cli(*argv)
    assert_min_length_rows(result, output_format, "--percent" in options, rows)
    if "--sort" in options and "--percent" not in options:
        words = ([line.split("\t")[1] for line in result.stdout.splitlines()] if output_format == "text"
                 else [item["word"] for item in json.loads(result.stdout)])
        assert words == ["b", "z"] and "a" not in words
    if "--percent" in options and "THE" in options:
        assert result.stdout == ("2\tbb\t33.33%\n" if output_format == "text" else
                                 '[{"word": "bb", "count": 2, "percent": "33.33"}]\n')
    if options[:2] == ("--min-length", "3"):
        real_read = FileSource.read_text
        read = Mock(side_effect=lambda: real_read(FileSource(str(path))))
        monkeypatch.setattr(FileSource, "read_text", read)
        with pytest.raises(SystemExit) as exited:
            main(argv)
        captured = capsys.readouterr()
        assert (exited.value.code, captured.out, captured.err) == (0, result.stdout, "")
        read.assert_called_once_with()
    assert path.read_bytes() == before


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("content,options", [
    pytest.param("", (), id="S24-empty"),
    pytest.param("   !!!", (), id="S24-symbols"),
    pytest.param("long longer", (), id="S24-length-all"),
    pytest.param("a A", ("--exclude", "A"), id="S24-exclude-all"),
    pytest.param("a bb ccc", ("--min-length", "3"), id="S24-inverted"),
])
def test_max_length_empty(tmp_path, output_format, percent, content, options):
    path = tmp_path / "input.txt"
    before = content.encode("utf-8")
    path.write_bytes(before)
    result = run_cli(path, "--max-length", "2", *options, "--format", output_format,
                     *(("--percent",) if percent else ()))
    assert (result.returncode, result.stdout, result.stderr) == (0, "" if output_format == "text" else "[]\n", "")
    assert path.read_bytes() == before


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("invalid_utf8", [False, True], ids=["S25-missing", "S25-invalid-utf8"])
def test_max_length_input_errors(tmp_path, monkeypatch, capsys, output_format, percent, invalid_utf8):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    path = tmp_path / "input.txt"
    if invalid_utf8:
        path.write_bytes(b"hello\xff")
    argv = [str(path), "--min-length", "3", "--max-length", "2", "--format", output_format]
    if percent:
        argv.append("--percent")
    result = run_cli(*argv)
    assert (result.returncode, result.stdout) == (1, "")
    assert len(result.stderr.splitlines()) == 1
    assert str(path) in result.stderr and "Traceback" not in result.stderr
    assert ("utf-8" in result.stderr and "decode" in result.stderr) if invalid_utf8 else "No such file" in result.stderr
    real_read = FileSource.read_text
    read = Mock(side_effect=lambda: real_read(FileSource(str(path))))
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exited:
        main(argv)
    captured = capsys.readouterr()
    assert (exited.value.code, captured.out, captured.err) == (1, "", result.stderr)
    read.assert_called_once_with()
    if invalid_utf8:
        assert path.read_bytes() == b"hello\xff"
    else:
        assert not path.exists()


@pytest.mark.parametrize("maximum", [None, 2], ids=["omitted", "explicit"])
@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
def test_max_length_pipeline(tmp_path, monkeypatch, capsys, maximum, output_format, percent):
    from collections import Counter
    from unittest.mock import Mock
    import builtins
    import wordfreq.__main__ as cli

    calls, values = [], {}
    expected = {
        "count_words": Counter({"the": 2, "long": 3, "zz": 2, "bb": 2, "a": 1, "xx": 4}),
        "exclude_counts": Counter({"long": 3, "zz": 2, "bb": 2, "a": 1, "xx": 4}),
        "filter_min_count": Counter({"long": 3, "zz": 2, "bb": 2, "xx": 4}),
        "filter_max_count": Counter({"long": 3, "zz": 2, "bb": 2}),
        "filter_by_length": Counter({"long": 3, "zz": 2, "bb": 2}),
        "filter_max_length": (Counter({"long": 3, "zz": 2, "bb": 2}) if maximum is None
                              else Counter({"zz": 2, "bb": 2})),
        "top_words": [("long", 3), ("bb", 2)] if maximum is None else [("bb", 2), ("zz", 2)],
    }
    originals = {name: getattr(cli, name) for name in expected}
    predecessors = {"exclude_counts": "count_words", "filter_min_count": "exclude_counts",
                    "filter_max_count": "filter_min_count", "filter_by_length": "filter_max_count",
                    "filter_max_length": "filter_by_length", "top_words": "filter_max_length"}
    limits = {"filter_min_count": 2, "filter_max_count": 3, "filter_by_length": 2,
              "filter_max_length": maximum, "top_words": 2}
    tokens_real, total_real = cli.iter_tokens, cli.total_words
    formatter_name = "format_json" if output_format == "json" else "format_text"
    formatter_real = getattr(cli, formatter_name)

    def tokens(text):
        calls.append("tokens")
        assert text == "the the long long long zz zz bb bb a xx xx xx xx"
        values["tokens"] = tokens_real(text)
        return values["tokens"]

    def wrap(name):
        def spy(*args):
            calls.append(name)
            if name == "count_words":
                assert args[0] is values["tokens"]
            else:
                assert args[0] is values[predecessors[name]]
                if name == "exclude_counts":
                    assert args[1] == frozenset({"the"})
                else:
                    assert args[1] == limits[name]
            result = originals[name](*args)
            assert result == expected[name]
            if isinstance(result, Counter):
                assert type(result) is Counter
                assert all(result is not prior for prior in values.values() if isinstance(prior, Counter))
            values[name] = result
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
        assert pairs is values["top_words"]
        values["display"] = builtins.sorted(pairs, key=key)
        assert values["display"] == ([("bb", 2), ("long", 3)] if maximum is None else [("bb", 2), ("zz", 2)])
        assert values["display"] is not pairs
        return values["display"]

    def formatter(pairs, **kwargs):
        calls.append("formatter")
        assert pairs is values["display"]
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
    before = b"the the long long long zz zz bb bb a xx xx xx xx"
    path.write_bytes(before)
    argv = [str(path), "--exclude", "THE", "--min-count", "2", "--max-count", "3", "--min-length", "2",
            "--top", "2", "--sort", "word", "--format", output_format]
    if maximum is not None:
        argv += ["--max-length", str(maximum)]
    if percent:
        argv.append("--percent")
    with pytest.raises(SystemExit) as exited:
        cli.main(argv)
    captured = capsys.readouterr()
    rows = [("bb", 2, "16.67"), ("long", 3, "25.00")] if maximum is None else [("bb", 2, "16.67"), ("zz", 2, "16.67")]
    assert type(exited.value.code) is int
    assert_min_length_rows(subprocess.CompletedProcess([], exited.value.code, captured.out, captured.err), output_format, percent, rows)
    assert calls == (["tokens", "count_words", "exclude_counts"] + (["total"] if percent else []) +
                     ["filter_min_count", "filter_max_count", "filter_by_length", "filter_max_length", "top_words", "sort", "formatter"])
    assert all(values[name] == result for name, result in expected.items())
    unused.assert_not_called()
    assert path.read_bytes() == before


@pytest.fixture(scope="session")
def max_count_legacy_repo(tmp_path_factory):
    """Pin the prefeature product to six tracked sources, never the current HEAD."""
    repo = tmp_path_factory.mktemp("max-count-baseline") / "legacy-product"
    for name in ("__init__.py", "__main__.py", "aggregator.py", "formatters.py", "sources.py", "tokenizer.py"):
        relative = "wordfreq/" + name
        result = subprocess.run(
            ["git", "show", "d1dca5c0a6d6c62fd1157b0b00c3993666a080e1:" + relative],
            cwd=ROOT, capture_output=True, timeout=10,
        )
        if result.returncode != 0:
            pytest.fail(f"Pinned prefeature source unavailable: {relative}: {result.stderr!r}")
        path = repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(result.stdout)
    return repo


_MAX_COUNT_COMPATIBILITY = [
    pytest.param(("b a a", ("--format", "text"), "2\ta\n1\tb\n"), id="S03-text"),
    pytest.param(("b a a", ("--format", "json"),
                  '[{"word": "a", "count": 2}, {"word": "b", "count": 1}]\n'), id="S03-json"),
    pytest.param(("Straße STRASSE Σ σ ς", (), "3\tσ\n2\tstrasse\n"), id="unicode-fixed"),
    pytest.param(("z z z b b a", ("--top", "2", "--sort", "word", "--percent"),
                  "2\tb\t33.33%\n3\tz\t50.00%\n"), id="top-word-percent-fixed"),
    *(pytest.param((None, options, None), id=f"wave_terminal-S04-{fmt}-{percent}-{sort}-{top}-{minimum}-{length}-{exclude}")
      for fmt in ("text", "json") for percent in (False, True)
      for sort in (None, "count", "word") for top in (None, 1, 2)
      for minimum in (None, 1, 2) for length in (None, 1, 2) for exclude in (None, "THE")
      for options in [tuple(["--format", fmt] + (["--percent"] if percent else [])
                            + [item for flag, value in (("--sort", sort), ("--top", top),
                               ("--min-count", minimum), ("--min-length", length), ("--exclude", exclude))
                               if value is not None for item in (flag, str(value))])]),
    *(pytest.param(("b a a", options, None), id=f"wave_terminal-S04-error-{index}")
      for index, options in enumerate((("--top", "0"), ("--min-count", "0"),
          ("--min-length", "0"), ("--min-count", "abc"), ("--min-length", "abc"),
          ("--top", "abc"), ("--sort", "invalid"), ("--format", "invalid"),
          ("--exclude",), ("--unknown", "x"), ("--min-count",),
          ("--top", "0", "--min-count", "abc")))),
]


@pytest.mark.parametrize("case", _MAX_COUNT_COMPATIBILITY)
def test_max_count_compatibility(tmp_path, request, case):
    content, options, expected = case
    path = (tmp_path / "input.txt").resolve()
    if expected is not None:
        before = content.encode("utf-8")
        path.write_bytes(before)
        result = run_cli(path, *options)
        assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
        assert path.read_bytes() == before
        return
    legacy = request.getfixturevalue("max_count_legacy_repo")
    # Every valid option tuple also sees empty, Unicode/casefold and frequency ties.
    contents = ("", "THE the Straße STRASSE Σ σ ς z z b b a cc") if content is None else (content,)
    for text in contents:
        before = text.encode("utf-8")
        path.write_bytes(before)
        argv = [sys.executable, "-m", "wordfreq", str(path), *options]
        old = subprocess.run(argv, cwd=legacy, capture_output=True, timeout=10)
        new = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=10)
        assert path.read_bytes() == before
        assert (new.returncode, new.stdout) == (old.returncode, old.stdout)
        if old.returncode == 2:
            # The newly documented usage is excluded, never the final diagnostic.
            assert old.stdout == new.stdout == b""
            assert new.stderr.splitlines()[-1:] == old.stderr.splitlines()[-1:]
            assert new.stderr.count(b"wordfreq: error:") == old.stderr.count(b"wordfreq: error:") == 1
            assert b"Traceback" not in new.stderr + old.stderr
        else:
            assert old.returncode == 0
            assert new.stderr == old.stderr == b""


def assert_max_count_fault_copy(tmp_path, relative, replacement, target, keyword):
    """Require target AssertionError RED and identical-node GREEN, only in scratch."""
    import ast
    import xml.etree.ElementTree as ET

    originals = {path: path.read_bytes() for path in (ROOT / "wordfreq").glob("*.py")}
    originals[ROOT / "tests/test_cli.py"] = (ROOT / "tests/test_cli.py").read_bytes()
    repo = tmp_path / "product-copy"
    shutil.copytree(ROOT / "wordfreq", repo / "wordfreq",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (repo / "tests").mkdir()
    shutil.copy2(ROOT / "tests/test_cli.py", repo / "tests/test_cli.py")
    path = repo / relative
    original = path.read_text(encoding="utf-8")
    old, new = replacement
    assert old != new and original.count(old) == 1
    mutated = original.replace(old, new)
    ast.parse(mutated)
    path.write_text(mutated, encoding="utf-8")
    report = tmp_path / "result.xml"
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
               "--basetemp=" + str(tmp_path / "nested"), "--junitxml=" + str(report),
               "tests/test_cli.py::" + target, "-k", keyword]
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    records, names = [], None
    try:
        for stage, expected_exit in (("fault", 1), ("restored", 0)):
            if stage == "restored":
                path.write_text(original, encoding="utf-8")
            result = subprocess.run(command, cwd=repo, env=env, capture_output=True,
                                    text=True, timeout=60)
            (tmp_path / (stage + ".log")).write_text(result.stdout + result.stderr, encoding="utf-8")
            assert report.is_file(), result.stdout + result.stderr
            shutil.copy2(report, tmp_path / (stage + ".xml"))
            evidence = ET.parse(report).getroot()
            cases = evidence.findall(".//testcase")
            failures = evidence.findall(".//failure")
            records.append(dict(stage=stage, command=command, cwd=str(repo),
                                exitCode=result.returncode, tests=len(cases), failures=len(failures)))
            (tmp_path / "runs.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
            assert result.returncode == expected_exit, result.stdout + result.stderr
            assert cases and not evidence.findall(".//error") and not evidence.findall(".//skipped")
            assert all(case.get("name", "").startswith(target + "[") for case in cases)
            current_names = {case.get("name") for case in cases}
            if stage == "fault":
                names = current_names
                assert failures
                assert all((failure.text or "").rstrip().endswith("AssertionError")
                           for failure in failures)
            else:
                assert current_names == names and not failures
                assert path.read_text(encoding="utf-8") == original
    finally:
        assert all(source.read_bytes() == before for source, before in originals.items())


@pytest.mark.parametrize("mutation", ["M1", "M2", "M3", "M4", "M5", "M6", "M7"])
def test_max_count_mutations(tmp_path, mutation):
    mutations = {
        "M1": ("wordfreq/aggregator.py", ("count <= maximum", "count < maximum"),
               "test_max_count_tracer", "not wave_terminal"),
        "M2": ("wordfreq/__main__.py", (
            "maximum_filtered_counts = filter_max_count(filtered_counts, args.max_count)\n"
            "    length_filtered_counts = filter_by_length(maximum_filtered_counts, args.min_length)\n"
            "    maximum_length_filtered_counts = filter_max_length(length_filtered_counts, args.max_length)\n"
            "    pairs = top_words(maximum_length_filtered_counts, args.top)",
            "length_filtered_counts = filter_by_length(filtered_counts, args.min_length)\n"
            "    maximum_length_filtered_counts = filter_max_length(length_filtered_counts, args.max_length)\n"
            "    pairs = [(word, count) for word, count in top_words(maximum_length_filtered_counts, args.top)\n"
            "             if args.max_count is None or count <= args.max_count]"),
            "test_max_count_composition", "S24-filter-before-top"),
        "M3": ("wordfreq/__main__.py", (
            "total_words(remaining_counts)",
            "total_words(filter_max_count(remaining_counts, args.max_count))"),
            "test_max_count_composition", "S27-total-six or S28-total-seven"),
        "M4": ("wordfreq/__main__.py", (
            "pairs = top_words(maximum_length_filtered_counts, args.top)",
            "pairs = sorted(maximum_length_filtered_counts.items())[:args.top]"),
            "test_max_count_composition", "S25-top-before-word"),
        "M5": ("wordfreq/__main__.py", (
            '"--max-count", type=max_count_integer, default=None',
            '"--max-count", type=max_count_integer, default=1'),
            "test_max_count_compatibility", "S03"),
        "M6": ("wordfreq/__main__.py", (
            'argparse.ArgumentTypeError("integer conversion digit limit exceeded")',
            'argparse.ArgumentTypeError("expected an ASCII integer")'),
            "test_max_count_digit_limit", "not wave_terminal"),
        "M7": ("wordfreq/__main__.py", (
            "integer >= 1; no upper limit when omitted (default: none)",
            "integer >= 1; (default: none)"),
            "test_max_count_help_contract", "not wave_terminal"),
    }
    assert_max_count_fault_copy(tmp_path, *mutations[mutation])


@pytest.mark.parametrize("output_format,expected", [
    ("text", "2\tbanana\n1\tcherry\n"),
    ("json", '[{"word": "banana", "count": 2}, {"word": "cherry", "count": 1}]\n'),
])
def test_max_count_tracer(tmp_path, output_format, expected):
    path = tmp_path / "input.txt"
    path.write_text("apple apple apple banana banana cherry", encoding="utf-8")
    result = run_cli(path, "--max-count", "2", "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    path.write_text("Apple apple BANANA", encoding="utf-8")
    expected = "1\tbanana\n" if output_format == "text" else '[{"word": "banana", "count": 1}]\n'
    result = run_cli(path, "--max-count", "1", "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    path.write_text("b a a", encoding="utf-8")
    expected = "2\ta\n1\tb\n" if output_format == "text" else '[{"word": "a", "count": 2}, {"word": "b", "count": 1}]\n'
    result = run_cli(path, "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("columns", [20, 40, 80], ids=lambda value: f"S32-columns-{value}")
def test_max_count_help_contract(monkeypatch, capsys, columns):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    monkeypatch.setenv("COLUMNS", str(columns))
    result = run_cli("--help")  # Inherits the environment; filename deliberately absent.
    assert (result.returncode, result.stderr) == (0, "")
    read = Mock(side_effect=AssertionError("help must not read input"))
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exited:
        main(["--help"])
    captured = capsys.readouterr()
    assert (exited.value.code, captured.out, captured.err) == (0, result.stdout, "")
    read.assert_not_called()
    # Do not mistake a usage occurrence or a different option's text for this description.
    section = result.stdout.split("\n  --max-count N", 1)[1].split("\n  --min-length N", 1)[0]
    description = " ".join(section.split())
    for meaning in ("count <= N", "exclude words with count greater than N", "integer >= 1",
                    "no upper limit", "default: none"):
        assert meaning in description
    assert "--max-count N" in " ".join(result.stdout.split())
    assert "--max-count" in result.stdout  # The raw token must never wrap internally.
    import re
    assert re.search(r"--\s+max-count|--max-\s+count", result.stdout) is None


@pytest.mark.parametrize("content,options,rows,output_format", [
    *(pytest.param(content, options, rows, output_format, id=scenario + "-" + output_format)
      for scenario, content, options, rows in (
          ("S21-closed-interval", "a a a bb bb ccc", ("--min-count", "2", "--max-count", "2"),
           [("bb", 2, "33.33")]),
          ("S22-inverted", "a a a bb bb ccc", ("--min-count", "3", "--max-count", "2"), []),
          ("S22-inverted-percent", "a a a bb bb ccc", ("--min-count", "3", "--max-count", "2", "--percent"), []),
          ("S23-all-conditions", "a a bb bb ccc ccc dddd",
           ("--exclude", "BB", "--min-length", "2", "--min-count", "1", "--max-count", "2"),
           [("ccc", 2, "40.00"), ("dddd", 1, "20.00")]),
          ("S24-filter-before-top", "a a a z z b b c", ("--max-count", "2", "--top", "2"),
           [("b", 2, "25.00"), ("z", 2, "25.00")]),
          ("S25-top-before-word", "x x x x z z z b b a",
           ("--max-count", "3", "--top", "2", "--sort", "word"),
           [("b", 2, "20.00"), ("z", 3, "30.00")]),
          ("S26-no-refill", "apple apple banana", ("--max-count", "1"), [("banana", 1, "33.33")]),
          ("S26-default-ten", "ll kk jj ii hh gg ff ee dd cc bb aa", ("--max-count", "1"),
           [(word, 1, "8.33") for word in ("aa", "bb", "cc", "dd", "ee", "ff", "gg", "hh", "ii", "jj")]),
          ("S27-total-six", "apple apple apple banana banana cherry",
           ("--max-count", "2", "--top", "1", "--percent"), [("banana", 2, "33.33")]),
          ("S28-total-seven", "the the apple apple apple banana banana c dddd",
           ("--exclude", "THE", "--max-count", "2", "--min-count", "2", "--min-length", "2",
            "--top", "1", "--sort", "word", "--percent"), [("banana", 2, "28.57")]),
          ("S29-both-formats", "apple apple banana", ("--max-count", "1"), [("banana", 1, "33.33")]),
      ) for output_format in ("text", "json")),
    pytest.param("x x y", ("--max-count", "1"), [("y", 1, "33.33")], "json", id="D-19-json"),
])
def test_max_count_composition(tmp_path, monkeypatch, capsys, content, options, rows, output_format):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    path = tmp_path / "input.txt"
    before = content.encode("utf-8")
    path.write_bytes(before)
    result = run_cli(path, *options, "--format", output_format)
    assert_min_length_rows(result, output_format, "--percent" in options, rows)
    if content == "x x y":
        # D-19 is exactly one real CLI case, with a literal one-line oracle.
        assert (result.stdout, result.stderr, result.returncode) == ('[{"word": "y", "count": 1}]\n', "", 0)
    if options[:2] == ("--min-count", "3"):
        read = Mock(return_value=content)
        monkeypatch.setattr(FileSource, "read_text", read)
        with pytest.raises(SystemExit) as exited:
            main([str(path), *options, "--format", output_format])
        captured = capsys.readouterr()
        assert (exited.value.code, captured.out, captured.err) == (0, result.stdout, "")
        read.assert_called_once_with()
    assert path.read_bytes() == before


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("content,options", [
    pytest.param("", (), id="S30-empty"),
    pytest.param("   !!!", (), id="S30-symbols"),
    pytest.param("a A", (), id="S30-max-all"),
    pytest.param("a A", ("--exclude", "A"), id="S30-exclude-all"),
])
def test_max_count_empty(tmp_path, content, options, output_format, percent):
    path = tmp_path / "input.txt"
    before = content.encode("utf-8")
    path.write_bytes(before)
    result = run_cli(path, "--max-count", "1", *options, "--format", output_format,
                     *(("--percent",) if percent else ()))
    assert (result.returncode, result.stdout, result.stderr) == (0, "" if output_format == "text" else "[]\n", "")
    assert path.read_bytes() == before


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("inverted", [False, True], ids=["normal", "S22-inverted"])
@pytest.mark.parametrize("invalid_utf8", [False, True], ids=["S31-missing", "S31-invalid-utf8"])
def test_max_count_input_errors(tmp_path, output_format, percent, inverted, invalid_utf8):
    path = tmp_path / "input.txt"
    if invalid_utf8:
        path.write_bytes(b"hello\xff")
    options = (["--percent"] if percent else []) + (["--min-count", "3"] if inverted else [])
    result = run_cli(path, "--max-count", "2", "--format", output_format, *options)
    assert (result.returncode, result.stdout) == (1, "")
    assert len(result.stderr.splitlines()) == 1
    assert str(path) in result.stderr and "Traceback" not in result.stderr
    if invalid_utf8:
        assert "utf-8" in result.stderr and "decode" in result.stderr
        assert path.read_bytes() == b"hello\xff"
    else:
        assert "No such file" in result.stderr
        assert not path.exists()


@pytest.mark.parametrize("maximum", [None, 2], ids=["omitted", "explicit"])
@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
def test_max_count_pipeline(tmp_path, monkeypatch, capsys, maximum, output_format, percent):
    from collections import Counter
    import builtins
    import wordfreq.__main__ as cli

    calls, values = [], {}
    full = Counter({"the": 2, "apple": 3, "banana": 2, "c": 1, "dddd": 1})
    remaining = Counter({"apple": 3, "banana": 2, "c": 1, "dddd": 1})
    by_min = Counter({"apple": 3, "banana": 2})
    by_max = by_min.copy() if maximum is None else Counter({"banana": 2})
    expected = {"count_words": full, "exclude_counts": remaining, "filter_min_count": by_min,
                "filter_max_count": by_max, "filter_by_length": by_max.copy(),
                "filter_max_length": by_max.copy(),
                "top_words": [("apple", 3)] if maximum is None else [("banana", 2)]}
    originals = {name: getattr(cli, name) for name in expected}
    normalize_real, total_real = cli.normalize_exclusions, cli.total_words
    predecessors = {"exclude_counts": "count_words", "filter_min_count": "exclude_counts",
                    "filter_max_count": "filter_min_count", "filter_by_length": "filter_max_count",
                    "filter_max_length": "filter_by_length", "top_words": "filter_max_length"}
    formatter_name = "format_json" if output_format == "json" else "format_text"
    formatter_real = getattr(cli, formatter_name)

    def normalize(raw):
        calls.append("normalize")
        assert raw == ["THE"]
        values["excluded"] = normalize_real(raw)
        assert values["excluded"] == frozenset({"the"})
        return values["excluded"]

    def wrap(name):
        def spy(*args):
            calls.append(name)
            if name in predecessors:
                assert args[0] is values[predecessors[name]]
            if name == "exclude_counts":
                assert args[1] is values["excluded"]
            elif name == "filter_max_count":
                assert args[1] == maximum
            elif name == "filter_max_length":
                assert args[1] is None
            elif name in ("filter_min_count", "filter_by_length"):
                assert args[1] == 2
            elif name == "top_words":
                assert args[1] == 1
            result = originals[name](*args)
            assert result == expected[name]
            if isinstance(result, Counter):
                assert type(result) is Counter
                assert all(result is not prior for prior in values.values() if isinstance(prior, Counter))
            values[name] = result
            return result
        return spy

    def total(counts):
        calls.append("total")
        assert percent and counts is values["exclude_counts"]
        assert counts == remaining and total_real(counts) == 7
        return 7

    def display_sort(pairs, *, key):
        calls.append("sort")
        assert pairs is values["top_words"]
        values["display"] = builtins.sorted(pairs, key=key)
        assert values["display"] == expected["top_words"]
        return values["display"]

    def formatter(pairs, **kwargs):
        calls.append("formatter")
        assert pairs is values["display"]
        assert kwargs == ({"total_count": 7} if percent else {})
        return formatter_real(pairs, **kwargs)

    for name in expected:
        monkeypatch.setattr(cli, name, wrap(name))
    monkeypatch.setattr(cli, "normalize_exclusions", normalize)
    monkeypatch.setattr(cli, "total_words", total)
    monkeypatch.setattr(cli, "sorted", display_sort, raising=False)
    monkeypatch.setattr(cli, formatter_name, formatter)
    other_formatter = "format_text" if output_format == "json" else "format_json"
    from unittest.mock import Mock
    unused_formatter = Mock(side_effect=AssertionError("only the chosen common formatter may run"))
    monkeypatch.setattr(cli, other_formatter, unused_formatter)
    path = tmp_path / "input.txt"
    before = b"the the apple apple apple banana banana c dddd"
    path.write_bytes(before)
    options = [str(path), "--exclude", "THE", "--min-count", "2", "--min-length", "2",
               "--top", "1", "--sort", "word", "--format", output_format]
    if maximum is not None:
        options += ["--max-count", str(maximum)]
    if percent:
        options.append("--percent")
    with pytest.raises(SystemExit) as exited:
        cli.main(options)
    captured = capsys.readouterr()
    rows = [("apple", 3, "42.86")] if maximum is None else [("banana", 2, "28.57")]
    assert type(exited.value.code) is int
    assert_min_length_rows(subprocess.CompletedProcess([], exited.value.code, captured.out, captured.err),
                           output_format, percent, rows)
    assert calls == (["normalize", "count_words", "exclude_counts"] + (["total"] if percent else [])
                     + ["filter_min_count", "filter_max_count", "filter_by_length", "filter_max_length", "top_words", "sort", "formatter"])
    assert all(values[name] == result for name, result in expected.items())
    unused_formatter.assert_not_called()
    assert path.read_bytes() == before


def assert_max_count_no_read(options, diagnostic, monkeypatch, capsys):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert result.returncode == 2 and result.stdout == ""
    assert result.stderr.splitlines()[-1] == "wordfreq: error: " + diagnostic
    assert result.stderr.count("wordfreq: error:") == 1
    assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exited:
        main(list(options))
    assert type(exited.value.code) is int and exited.value.code == 2
    read.assert_not_called()
    captured = capsys.readouterr()
    assert (captured.out, captured.err) == (result.stdout, result.stderr)


@pytest.fixture
def max_count_digit_values():
    limit = sys.get_int_max_str_digits()
    assert limit > 0, "Verification environment requires a finite integer digit limit; STOP"
    positive = "9" * (limit + 1)
    negative = "-" + positive
    for value in (positive, negative):
        with pytest.raises(ValueError, match="limit"):
            int(value)
    return limit, positive, negative


@pytest.mark.parametrize("sign", ["positive", "negative"], ids=["S15-positive", "S16-negative"])
@pytest.mark.parametrize("equals", [False, True], ids=["space", "equals"])
@pytest.mark.parametrize("context", ["alone", "duplicate", "top-first", "top-last"],
                         ids=["S15-S16-alone", "S13-duplicate", "S19-top-first", "S19-top-last"])
def test_max_count_digit_limit(tmp_path, monkeypatch, capsys, max_count_digit_values,
                               sign, equals, context):
    limit, positive, negative = max_count_digit_values
    value = positive if sign == "positive" else negative
    options = (["--max-count=" + value] if equals else ["--max-count", value])
    if context == "duplicate":
        options += ["--max-count", "2"]
    elif context == "top-first":
        options = ["--top", "0"] + options
    elif context == "top-last":
        options += ["--top", "0"]
    assert_max_count_no_read([str(tmp_path / "missing"), *options],
                             "argument --max-count: integer conversion digit limit exceeded",
                             monkeypatch, capsys)
    assert sys.get_int_max_str_digits() == limit
    for value in (positive, negative):
        with pytest.raises(ValueError, match="limit"):
            int(value)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("content,options,rows", [
    pytest.param("apple apple banana", ("--max-count", "02"), [("apple", 2), ("banana", 1)], id="S08-leading-zero"),
    pytest.param("apple apple banana", ("--max-count=02",), [("apple", 2), ("banana", 1)], id="S08-equals"),
    pytest.param("apple apple banana", ("--max-count", "1" + "0" * 100), [("apple", 2), ("banana", 1)], id="S06-huge"),
    pytest.param("a a a b b c", ("--max-count", "2", "--max-count", "5"), [("a", 3), ("b", 2), ("c", 1)], id="S10-last-five"),
    pytest.param("a a b", ("--max-count", "0", "--max-count", "2"), [("a", 2), ("b", 1)], id="S11-last-two"),
    pytest.param("a a b", ("--max-count=-1", "--max-count=02"), [("a", 2), ("b", 1)], id="S11-equals-last-two"),
])
def test_max_count_syntax(tmp_path, output_format, content, options, rows):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    expected = ("".join(f"{count}\t{word}\n" for word, count in rows) if output_format == "text"
                else json.dumps([dict(word=word, count=count) for word, count in rows]) + "\n")
    result = run_cli(path, *options, "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("options,diagnostic", [
    *(pytest.param(args, "argument --max-count: expected an ASCII integer", id=f"S07-S09-{index}-{form}")
      for index, value in enumerate(("abc", "1.5", "+2", "２", "١", "1_0", " 2", "2 ", "", "2\n"))
      for form, args in (("space", ("--max-count", value)), ("equals", ("--max-count=" + value,)))),
    *(pytest.param(args, "--max-count must be >= 1", id=f"S14-{value}-{form}")
      for value in ("0", "-1", "-01", "-0")
      for form, args in (("space", ("--max-count", value)), ("equals", ("--max-count=" + value,)))),
    *(pytest.param(args, "unrecognized arguments: " + " ".join(args), id=f"S05-{flag}-{form}")
      for flag in ("--max-count"[:end] for end in range(3, len("--max-count")))
      for form, args in (("space", (flag, "2")), ("equals", (flag + "=2",)))),
    pytest.param(("--max-count",), "argument --max-count: expected one argument", id="S07-missing"),
    pytest.param(("--max-count", "2", "--max-count", "0"), "--max-count must be >= 1", id="S12-last-zero"),
    *(pytest.param(("--max-count", value, "--max-count", "2"),
                  "argument --max-count: expected an ASCII integer", id=f"S13-invalid-{value}")
      for value in ("abc", "1_0")),
    pytest.param(("--max-count", "--max-count", "2"), "argument --max-count: expected one argument", id="S13-first-missing"),
    pytest.param(("--max-count", "2", "--max-count"), "argument --max-count: expected one argument", id="S13-last-missing"),
])
def test_max_count_usage_errors(tmp_path, monkeypatch, capsys, options, diagnostic):
    assert_max_count_no_read([str(tmp_path / "missing"), *options], diagnostic, monkeypatch, capsys)


@pytest.mark.parametrize("options,diagnostic", [
    pytest.param(("--top", "0", "--min-count", "0", "--min-length", "0", "--max-count", "0"), "--top must be >= 1", id="S17-all-ranges"),
    pytest.param(("--max-count", "0", "--min-length", "0", "--min-count", "0", "--top", "0"), "--top must be >= 1", id="S17-reverse"),
    pytest.param(("--min-count", "0", "--min-length", "0", "--max-count", "0"), "--min-count must be >= 1", id="S18-min-first"),
    pytest.param(("--max-count", "0", "--min-count", "0"), "--min-count must be >= 1", id="S18-min-only"),
    pytest.param(("--min-length", "0", "--max-count", "0"), "--min-length must be >= 1", id="S18-length-only"),
    pytest.param(("--top", "0", "--max-count", "abc"), "argument --max-count: expected an ASCII integer", id="S19-top-first"),
    pytest.param(("--max-count", "abc", "--top", "0"), "argument --max-count: expected an ASCII integer", id="S19-top-last"),
    pytest.param(("--top", "0", "--max-count"), "argument --max-count: expected one argument", id="S19-missing"),
    pytest.param(("--max-count", "--top", "0"), "argument --max-count: expected one argument", id="S19-missing-before-top"),
    pytest.param(("--max-count", "0", "--min-count", "abc"), "argument --min-count: expected an ASCII integer", id="S20-min-parse"),
])
def test_max_count_priority(tmp_path, monkeypatch, capsys, options, diagnostic):
    assert_max_count_no_read([str(tmp_path / "missing"), *options], diagnostic, monkeypatch, capsys)


class MinLengthTracerTests(unittest.TestCase):
    def test_min_length_tracer(self):
        with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as directory:
            path = Path(directory) / "input.txt"
            path.write_text("a bb ccc bb", encoding="utf-8")
            for output_format, expected in (
                ("text", "2\tbb\n1\tccc\n"),
                ("json", '[{"word": "bb", "count": 2}, {"word": "ccc", "count": 1}]\n'),
            ):
                result = run_cli(path, "--min-length", "2", "--format", output_format)
                self.assertEqual((result.returncode, result.stdout, result.stderr), (0, expected, ""))


class MinCountTracerTests(unittest.TestCase):
    def test_min_count_tracer(self):
        with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as directory:
            path = Path(directory) / "input.txt"
            path.write_text("apple apple apple banana banana cherry", encoding="utf-8")
            for output_format, expected in (
                ("text", "3\tapple\n2\tbanana\n"),
                ("json", '[{"word": "apple", "count": 3}, {"word": "banana", "count": 2}]\n'),
            ):
                result = run_cli(path, "--min-count", "2", "--format", output_format)
                self.assertEqual((result.returncode, result.stdout, result.stderr), (0, expected, ""))

ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )


@pytest.mark.parametrize("output_format,expected", [
    ("text", "2\tb\n2\tc\n"),
    ("json", '[{"word": "b", "count": 2}, {"word": "c", "count": 2}]\n'),
], ids=["text", "json"])
def test_exclude_tracer(tmp_path, output_format, expected):
    path = tmp_path / "input.txt"
    path.write_text("a a a b b c c d", encoding="utf-8")
    result = run_cli(path, "--exclude", "a", "--top", "2", "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        assert all(type(item["count"]) is int for item in json.loads(result.stdout))


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("content,exclusions,options,rows,equivalent", [
    ("Apple apple banana pear", ("APPLE", "banana", "apple"), (), [("pear", 1)], ("apple", "banana")),
    ("Straße STRASSE pear", ("STRASSE",), (), [("pear", 1)], None),
    ("Straße STRASSE pear", ("Straße",), (), [("pear", 1)], None),
    ("The the pear", ("The", "the", "absent"), (), [("pear", 1)], ("the",)),
    ("apple pear", ("absent",), (), [("apple", 1), ("pear", 1)], ()),
    ("don't apple pear", ("don't", "apple pear", "", " apple "), (),
     [("apple", 1), ("don", 1), ("pear", 1), ("t", 1)], None),
    ("cafe\u0301 pear", ("café",), (), [("cafe", 1), ("pear", 1)], None),
    ("a A", ("a",), (), [], None),
    ("b a a", (), ("--top", "2"), [("a", 2), ("b", 1)], None),
    ("", ("a",), (), [], None),
    ("   !!!", ("a",), (), [], None),
    ("a a a b b c c d", ("a",), ("--top", "2"), [("b", 2), ("c", 2)], None),
    ("apple app pear a", ("app", "a.*"), (), [("a", 1), ("apple", 1), ("pear", 1)], None),
    ("a éclair zebra ångström Alpha", ("a",), (),
     [("alpha", 1), ("zebra", 1), ("ångström", 1), ("éclair", 1)], None),
], ids=["S15-multiple-duplicates", "S19-casefold", "casefold-exclusion-value",
        "S23-duplicates-absent", "S27-absent-only", "S31-whole-values", "S35-no-nfc",
        "S55-all", "S59-no-exclude", "empty", "punctuation", "S45-top-refill",
        "literal-not-prefix-regex", "unicode-tie-order"])
def test_exclude_outputs(tmp_path, output_format, content, exclusions, options, rows, equivalent):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    flags = [argument for value in exclusions for argument in ("--exclude", value)]
    expected = ("".join(f"{count}\t{word}\n" for word, count in rows) if output_format == "text"
                else json.dumps([dict(word=word, count=count) for word, count in rows], ensure_ascii=True) + "\n")
    result = run_cli(path, *flags, *options, "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        assert result.stdout.isascii() and result.stdout.count("\n") == 1
        assert all(type(item["count"]) is int and list(item) == ["word", "count"]
                   for item in json.loads(result.stdout))
    if equivalent is not None:
        equivalent_flags = [argument for value in equivalent for argument in ("--exclude", value)]
        comparison = run_cli(path, *equivalent_flags, *options, "--format", output_format)
        assert (comparison.returncode, comparison.stdout, comparison.stderr) == (0, expected, "")


@pytest.mark.parametrize("output_format,expected", [
    ("text", "2\tb\t66.67%\n"),
    ("json", '[{"word": "b", "count": 2, "percent": "66.67"}]\n'),
])
def test_exclude_integration_tracer(tmp_path, output_format, expected):
    path = tmp_path / "input.txt"
    path.write_text("a a a b b c", encoding="utf-8")
    result = run_cli(path, "--exclude", "a", "--top", "1", "--percent", "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("content,options,rows", [
    ("a a a z z z z b b c", ("--top", "2", "--sort", "word"),
     [("b", 2, "28.57"), ("z", 4, "57.14")]),
    ("a a a a zebra zebra zebra beta beta cc cc d",
     ("--min-count", "2", "--min-length", "3", "--top", "1", "--percent"),
     [("zebra", 3, "37.50")]),
], ids=["S149-top-before-display", "minima-denominator-eight"])
def test_exclude_integration(tmp_path, output_format, content, options, rows):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    assert_min_length_rows(run_cli(path, "--exclude", "a", "--format", output_format, *options),
                           output_format, "--percent" in options, rows)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
def test_exclude_pipeline(tmp_path, monkeypatch, capsys, output_format, percent):
    from collections import Counter
    import builtins
    import wordfreq.__main__ as cli

    calls, values = [], {}
    full = Counter({"a": 4, "zebra": 3, "beta": 2, "cc": 2, "d": 1})
    expected = {
        "count_words": full,
        "exclude_counts": Counter({"zebra": 3, "beta": 2, "cc": 2, "d": 1}),
        "filter_min_count": Counter({"zebra": 3, "beta": 2, "cc": 2}),
        "filter_max_count": Counter({"zebra": 3, "beta": 2, "cc": 2}),
        "filter_by_length": Counter({"zebra": 3, "beta": 2}),
        "filter_max_length": Counter({"zebra": 3, "beta": 2}),
        "top_words": [("zebra", 3), ("beta", 2)],
    }
    originals = {name: getattr(cli, name) for name in expected}
    normalize_real = cli.normalize_exclusions
    total_real = cli.total_words
    formatter_name = "format_json" if output_format == "json" else "format_text"
    formatter_real = getattr(cli, formatter_name)

    def normalize(raw):
        calls.append("normalize")
        assert raw == ["A", "a"]
        values["excluded"] = normalize_real(raw)
        assert values["excluded"] == frozenset({"a"})
        return values["excluded"]

    predecessors = {"exclude_counts": "count_words", "filter_min_count": "exclude_counts",
                    "filter_max_count": "filter_min_count", "filter_by_length": "filter_max_count",
                    "filter_max_length": "filter_by_length", "top_words": "filter_max_length"}

    def wrap(name):
        def spy(*args):
            calls.append(name)
            if name in predecessors:
                assert args[0] is values[predecessors[name]]
            if name == "exclude_counts":
                assert args[1] is values["excluded"]
            elif name in ("filter_min_count", "top_words"):
                assert args[1] == 2
            elif name == "filter_by_length":
                assert args[1] == 3
            elif name in ("filter_max_count", "filter_max_length"):
                assert args[1] is None
            result = originals[name](*args)
            assert result == expected[name]
            if name != "count_words":
                assert result is not args[0]
            values[name] = result
            return result
        return spy

    def total(counts):
        calls.append("total")
        assert percent and counts is values["exclude_counts"]
        assert total_real(counts) == 8
        return 8

    def display_sort(pairs, *, key):
        calls.append("sort")
        assert pairs is values["top_words"]
        values["display"] = builtins.sorted(pairs, key=key)
        assert values["display"] == [("beta", 2), ("zebra", 3)]
        return values["display"]

    def formatter(pairs, **kwargs):
        calls.append("formatter")
        assert pairs is values["display"]
        assert kwargs == ({"total_count": 8} if percent else {})
        return formatter_real(pairs, **kwargs)

    for name in expected:
        monkeypatch.setattr(cli, name, wrap(name))
    monkeypatch.setattr(cli, "normalize_exclusions", normalize)
    monkeypatch.setattr(cli, "total_words", total)
    monkeypatch.setattr(cli, "sorted", display_sort, raising=False)
    monkeypatch.setattr(cli, formatter_name, formatter)
    path = tmp_path / "input.txt"
    path.write_text("a a a a zebra zebra zebra beta beta cc cc d", encoding="utf-8")
    options = [str(path), "--exclude", "A", "--exclude", "a", "--min-count", "2",
               "--min-length", "3", "--top", "2", "--sort", "word", "--format", output_format]
    with pytest.raises(SystemExit) as exited:
        cli.main(options + (["--percent"] if percent else []))
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert_min_length_rows(subprocess.CompletedProcess([], exited.value.code, captured.out, captured.err),
                           output_format, percent, [("beta", 2, "25.00"), ("zebra", 3, "37.50")])
    assert calls == (["normalize", "count_words", "exclude_counts"] + (["total"] if percent else [])
                     + ["filter_min_count", "filter_max_count", "filter_by_length", "filter_max_length", "top_words", "sort", "formatter"])
    assert all(values[name] == result for name, result in expected.items())


@pytest.mark.parametrize("mutation", ["before-exclusion", "after-minima", "word-first"],
                         ids=lambda value: "wave_terminal-" + value)
def test_exclude_integration_mutations(tmp_path, mutation):
    replacements = {
        "before-exclusion": ("total_words(remaining_counts)", "total_words(counts)"),
        "after-minima": ("total_words(remaining_counts)",
                         "total_words(filter_by_length(filter_min_count(remaining_counts, args.min_count), args.min_length))"),
        "word-first": ("pairs = top_words(maximum_length_filtered_counts, args.top)",
                       "pairs = sorted(maximum_length_filtered_counts.items())[:args.top]"),
    }
    target = "test_exclude_integration_tracer" if mutation == "before-exclusion" else "test_exclude_integration"
    assert_exclude_fault_copy(tmp_path, replacements[mutation], target)


def assert_exclude_fault_copy(tmp_path, replacement, target):
    """Require real assertion RED and restored GREEN in a disposable product copy."""
    import xml.etree.ElementTree as ET

    repo = tmp_path / "product-copy"
    shutil.copytree(ROOT / "wordfreq", repo / "wordfreq",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (repo / "tests").mkdir()
    shutil.copy2(ROOT / "tests/test_cli.py", repo / "tests/test_cli.py")
    path = repo / "wordfreq/__main__.py"
    original = path.read_text(encoding="utf-8")
    old, new = replacement
    assert original.count(old) == 1
    path.write_text(original.replace(old, new), encoding="utf-8")
    report = tmp_path / "result.xml"
    command = [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", "-q",
               "--basetemp=" + str(tmp_path / "nested"), "--junitxml=" + str(report),
               "tests/test_cli.py::" + target, "-k", "not wave_terminal"]
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    fault = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    evidence = ET.parse(report).getroot()
    assert fault.returncode == 1, fault.stdout + fault.stderr
    assert evidence.findall(".//failure") and not evidence.findall(".//error"), fault.stdout
    assert all("AssertionError" in (failure.text or "") for failure in evidence.findall(".//failure"))
    shutil.copy2(report, tmp_path / "fault.xml")
    (tmp_path / "fault.log").write_text(fault.stdout + fault.stderr, encoding="utf-8")
    path.write_text(original, encoding="utf-8")
    restored = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    (tmp_path / "restored.log").write_text(restored.stdout + restored.stderr, encoding="utf-8")
    assert restored.returncode == 0, restored.stdout + restored.stderr
    assert not ET.parse(report).getroot().findall(".//failure")


@pytest.mark.parametrize("case", [
    pytest.param((content, output_format, percent, sort),
                 id=("representative" if sort is None else "wave_terminal")
                 + f"-{reason}-{output_format}-{percent}-{sort}")
    for reason, content in (("S165-all", "a a"), ("S170-empty", ""), ("S170-symbols", "   !!!"))
    for output_format in ("text", "json") for percent in (False, True)
    for sort in (None, "count", "word")
])
def test_exclude_percent(tmp_path, case):
    content, output_format, percent, sort = case
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    options = ([] if sort is None else ["--sort", sort]) + (["--percent"] if percent else [])
    result = run_cli(path, "--exclude", "a", "--format", output_format, *options)
    assert (result.returncode, result.stdout, result.stderr) == (0, "" if output_format == "text" else "[]\n", "")


@pytest.mark.parametrize("case", [
    pytest.param((exclusions, top, minimum_count, minimum_length, sort, percent, output_format),
                 id=("representative" if (top, minimum_count, minimum_length, sort, percent) ==
                     (None, None, None, None, False) else "wave_terminal")
                 + f"-{exclusions}-{top}-{minimum_count}-{minimum_length}-{sort}-{percent}-{output_format}")
    for exclusions in ((), ("absent",), ("absent", "absent"))
    for top in (None, 1, 2, 20) for minimum_count in (None, 1, 2)
    for minimum_length in (None, 1, 3) for sort in (None, "count", "word")
    for percent in (False, True) for output_format in ("text", "json")
])
def test_exclude_compatibility(tmp_path, case):
    exclusions, top, minimum_count, minimum_length, sort, percent, output_format = case
    path = tmp_path / "input.txt"
    path.write_text("a a a a zebra zebra zebra beta beta cc cc d", encoding="utf-8")
    # Fixed candidate tables, not product selection/percentage/formatter functions.
    tables = {
        (False, False): [("a", 4, "33.33"), ("zebra", 3, "25.00"), ("beta", 2, "16.67"), ("cc", 2, "16.67"), ("d", 1, "8.33")],
        (True, False): [("a", 4, "33.33"), ("zebra", 3, "25.00"), ("beta", 2, "16.67"), ("cc", 2, "16.67")],
        (False, True): [("zebra", 3, "25.00"), ("beta", 2, "16.67")],
        (True, True): [("zebra", 3, "25.00"), ("beta", 2, "16.67")],
    }
    rows = tables[minimum_count == 2, minimum_length == 3][:10 if top is None else top]
    if sort == "word":
        rows = sorted(rows, key=lambda row: row[0])
    options = [arg for value in exclusions for arg in ("--exclude", value)]
    for flag, value in (("--top", top), ("--min-count", minimum_count),
                        ("--min-length", minimum_length), ("--sort", sort)):
        if value is not None:
            options.extend((flag, value))
    if percent:
        options.append("--percent")
    assert_min_length_rows(run_cli(path, "--format", output_format, *options), output_format, percent, rows)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("exclusions", [(), ("absent",), ("absent", "absent")])
@pytest.mark.parametrize("top,words", [
    pytest.param(None, ["aa", "bb", "cc", "dd", "ee", "ff", "gg", "hh", "ii", "jj"], id="wave_terminal-default-ten"),
    pytest.param(20, ["aa", "bb", "cc", "dd", "ee", "ff", "gg", "hh", "ii", "jj", "kk", "ll"], id="wave_terminal-top-twenty"),
])
def test_exclude_compatibility_large(tmp_path, output_format, exclusions, top, words):
    path = tmp_path / "input.txt"
    path.write_text("ll kk jj ii hh gg ff ee dd cc bb aa", encoding="utf-8")
    options = [arg for value in exclusions for arg in ("--exclude", value)]
    if top is not None:
        options.extend(("--top", top))
    assert_min_length_rows(run_cli(path, "--format", output_format, *options),
                           output_format, False, [(word, 1, "8.33") for word in words])


@pytest.mark.parametrize("case", [
    pytest.param((output_format, percent, sort),
                 id=("representative" if sort is None else "wave_terminal")
                 + f"-{output_format}-{percent}-{sort}")
    for output_format in ("text", "json") for percent in (False, True) for sort in (None, "count", "word")
])
def test_exclude_read_only(tmp_path, case):
    output_format, percent, sort = case
    repo = tmp_path / "cold-repo"
    shutil.copytree(ROOT / "wordfreq", repo / "wordfreq",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    if (ROOT / ".gitignore").exists():
        shutil.copy2(ROOT / ".gitignore", repo / ".gitignore")
    subprocess.run(["git", "init", "--quiet", str(repo)], check=True)
    subprocess.run(["git", "add", "wordfreq"], cwd=repo, check=True)
    inputs = tmp_path / "inputs"
    inputs.mkdir()
    path, neighbor = inputs / "input.txt", inputs / "neighbor.bin"
    content, adjacent = b"a a a a zebra zebra zebra beta beta cc cc d", b"\x00unchanged\xff"
    path.write_bytes(content)
    neighbor.write_bytes(adjacent)
    before_files = {item.relative_to(repo): item.read_bytes() for item in repo.rglob("*")
                    if item.is_file() and ".git" not in item.relative_to(repo).parts}
    status_command = ["git", "status", "--porcelain", "--untracked-files=all"]
    before = subprocess.run(status_command, cwd=repo, capture_output=True, check=True).stdout
    options = ([] if sort is None else ["--sort", sort]) + (["--percent"] if percent else [])
    env = os.environ.copy()
    env.pop("PYTHONDONTWRITEBYTECODE", None)
    result = subprocess.run([sys.executable, "-m", "wordfreq", str(path), "--exclude", "a",
                             "--min-count", "2", "--min-length", "3", "--top", "2",
                             "--format", output_format, *options],
                            cwd=repo, env=env, capture_output=True, text=True, timeout=10)
    rows = ([("beta", 2, "25.00"), ("zebra", 3, "37.50")] if sort == "word"
            else [("zebra", 3, "37.50"), ("beta", 2, "25.00")])
    assert_min_length_rows(result, output_format, percent, rows)
    after = subprocess.run(status_command, cwd=repo, capture_output=True, check=True).stdout
    assert after == before
    assert path.read_bytes() == content and neighbor.read_bytes() == adjacent
    assert set(inputs.iterdir()) == {path, neighbor}
    # Bytecode is runtime scratch in this cold copy, never a tracked product change.
    after_files = {item.relative_to(repo): item.read_bytes() for item in repo.rglob("*")
                   if item.is_file() and ".git" not in item.relative_to(repo).parts
                   and "__pycache__" not in item.parts}
    assert after_files == before_files


@pytest.mark.parametrize("mutation", ["zero-division", "default-exclusion"],
                         ids=lambda value: "wave_terminal-" + value)
def test_exclude_regression_mutations(tmp_path, mutation):
    replacements = {
        "zero-division": ('    formatter = format_json if args.format == "json" else format_text',
                          '    if args.percent:\n        _ = 100 / total_count\n'
                          '    formatter = format_json if args.format == "json" else format_text'),
        "default-exclusion": ('excluded = normalize_exclusions(args.exclude)',
                              'excluded = normalize_exclusions(["a"] if not args.exclude or "absent" in args.exclude else args.exclude)'),
    }
    target = "test_exclude_percent" if mutation == "zero-division" else "test_exclude_compatibility"
    assert_exclude_fault_copy(tmp_path, replacements[mutation], target)


@pytest.mark.parametrize("value,code,expected", [
    ("-5", 0, "1\t5\n1\tpear\n"),
    ("-1e3", 2, ""),
], ids=["ascii-negative", "reject-scientific"])
def test_exclude_parser_tracer(tmp_path, value, code, expected):
    path = tmp_path / "input.txt"
    path.write_text("5 pear", encoding="utf-8")
    result = run_cli(path, "--exclude", value)
    assert (result.returncode, result.stdout) == (code, expected)
    if code == 0:
        assert result.stderr == ""
    else:
        assert result.stderr.splitlines()[-1] == "wordfreq: error: argument --exclude: expected one argument"


@pytest.mark.parametrize("output_format,expected", [
    ("text", "1\tpear\n1\tword\n"),
    ("json", '[{"word": "pear", "count": 1}, {"word": "word", "count": 1}]\n'),
], ids=["text", "json"])
def test_exclude_equals_hyphen_preserves_word(tmp_path, output_format, expected):
    """REQ-14 / spec S87: accepting -word must not turn it into word."""
    path = tmp_path / "input.txt"
    path.write_text("word pear", encoding="utf-8")

    result = run_cli(path, "--exclude=-word", "--format", output_format)

    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("flag", ["--ex", "--e"])
@pytest.mark.parametrize("output_format,expected", [
    ("text", "1\tpear\n"),
    ("json", '[{"word": "pear", "count": 1}]\n'),
], ids=["text", "json"])
def test_exclude_abbreviation_removes_matching_word(tmp_path, flag, output_format, expected):
    """REQ-14 / spec S131: both accepted prefixes must actually exclude apple."""
    path = tmp_path / "input.txt"
    path.write_text("apple pear", encoding="utf-8")

    result = run_cli(path, flag, "apple", "--format", output_format)

    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("mutation", ["strip-hyphen", "ignore-ex", "ignore-e"],
                         ids=lambda value: "wave_terminal-nyquist-" + value)
def test_exclude_nyquist_gap_mutations(tmp_path, mutation):
    """Require assertion RED and restored GREEN, modifying scratch copies only."""
    original = "excluded = normalize_exclusions(args.exclude)"
    if mutation == "strip-hyphen":
        faulty = 'excluded = normalize_exclusions(value.lstrip("-") for value in args.exclude)'
        target = "test_exclude_equals_hyphen_preserves_word"
    else:
        flag = "--ex" if mutation == "ignore-ex" else "--e"
        faulty = f'excluded = normalize_exclusions([] if {flag!r} in sys.argv else args.exclude)'
        target = "test_exclude_abbreviation_removes_matching_word"
    assert_exclude_fault_copy(tmp_path, (original, faulty), target)


EXCLUDE_ACCEPTED_NEGATIVES = ("-5", "-0", "-12", "-.5", "-0.5")
EXCLUDE_REJECTED_NEGATIVES = ("-word", "-1e3", "-1_000", "-0x5", "-inf", "-1.", "-５")


@pytest.mark.parametrize("flag", ["--exclude", "--e", "--ex"])
@pytest.mark.parametrize("equals", [False, True], ids=["space", "equals"])
@pytest.mark.parametrize("value", EXCLUDE_ACCEPTED_NEGATIVES + EXCLUDE_REJECTED_NEGATIVES)
def test_exclude_parser(tmp_path, monkeypatch, capsys, flag, equals, value):
    from wordfreq.__main__ import build_parser

    path = tmp_path / "input.txt"
    path.write_text("5 pear", encoding="utf-8")
    options = [flag + "=" + value] if equals else [flag, value]
    if not equals and value in EXCLUDE_REJECTED_NEGATIVES:
        assert_min_count_no_read([str(path), *options], 2,
                                 "argument --exclude: expected one argument", monkeypatch, capsys)
    else:
        parsed = build_parser().parse_args([str(path), *options])
        assert parsed.exclude == [value]  # Raw value, not evaluated or rewritten.
        result = run_cli(path, *options)
        assert (result.returncode, result.stdout, result.stderr) == (0, "1\t5\n1\tpear\n", "")


@pytest.mark.parametrize("options,code,diagnostic", [
    (("unused", "--exclude"), 2, "argument --exclude: expected one argument"),
    (("--exclude",), 2, "argument --exclude: expected one argument"),
    (("--exclude", "in.txt"), 2, "the following arguments are required: filename"),
    (("--help", "--exclude", "-1e3"), 0, None),
    (("--exclude", "-1e3", "--help"), 2, "argument --exclude: expected one argument"),
    (("--help", "--exclude"), 0, None),
    (("--exclude", "--help"), 2, "argument --exclude: expected one argument"),
    (("--exclude", "--"), 2, "argument --exclude: expected one argument"),
    (("unused", "--exclude", "--top", "1"), 2, "argument --exclude: expected one argument"),
    (("unused", "--exclude", "--exclude", "a"), 2, "argument --exclude: expected one argument"),
    (("unused", "--exclude", "-1e3", "--min-count", "abc"), 2, "argument --exclude: expected one argument"),
    (("unused", "--min-count", "abc", "--exclude", "-1e3"), 2, "argument --min-count: expected an ASCII integer"),
    (("unused", "--top", "x", "--exclude", "-1e3"), 2, "argument --top: invalid int value: 'x'"),
    (("unused", "--exclude", "-1e3", "--top", "x"), 2, "argument --exclude: expected one argument"),
    (("unused", "--top", "0", "--exclude", "-1e3"), 2, "argument --exclude: expected one argument"),
    (("unused", "--exclude", "-1e3", "--top", "0"), 2, "argument --exclude: expected one argument"),
])
def test_exclude_diagnostic_order(monkeypatch, capsys, options, code, diagnostic):
    assert_min_count_no_read(options, code, diagnostic, monkeypatch, capsys)


@pytest.mark.parametrize("exclusion", [(), ("--exclude", "apple")], ids=["none", "exclude"])
@pytest.mark.parametrize("case", ["top-zero", "top-negative", "missing", "invalid-utf8", "directory"])
def test_exclude_errors(tmp_path, monkeypatch, capsys, exclusion, case):
    path = tmp_path / "input.txt"
    if case.startswith("top"):
        value = "0" if case == "top-zero" else "-1"
        assert_min_count_no_read([str(path), "--top", value, *exclusion], 2,
                                 "--top must be >= 1", monkeypatch, capsys)
    else:
        if case == "invalid-utf8":
            path.write_bytes(b"hello\xff")
        elif case == "directory":
            path.mkdir()
        baseline = run_cli(path)
        result = run_cli(path, *exclusion)
        assert (result.returncode, result.stdout) == (1, "")
        assert result.stderr == baseline.stderr
        assert len(result.stderr.splitlines()) == 1
        assert str(path) in result.stderr and "Traceback" not in result.stderr


@pytest.mark.parametrize("flag", ["--e", "--ex"])
def test_exclude_ambiguous_fixture(capsys, flag):
    from wordfreq.__main__ import build_parser

    parser = build_parser()
    parser.add_argument("--extra")  # Test-local only; production options stay unchanged.
    with pytest.raises(SystemExit) as exited:
        parser.parse_args(["unused", flag, "apple"])
    captured = capsys.readouterr()
    assert (exited.value.code, captured.out) == (2, "")
    assert "ambiguous option: " + flag in captured.err
    assert "--exclude" in captured.err and "--extra" in captured.err


@pytest.mark.parametrize("exclusion", [(), ("--exclude", "absent"), ("--e", "absent"), ("--ex", "absent")])
def test_exclude_legacy_parser_boundaries(tmp_path, monkeypatch, capsys, exclusion):
    from wordfreq.__main__ import build_parser

    path = tmp_path / "input.txt"
    path.write_text("a a b", encoding="utf-8")
    result = run_cli(path, "--t", "1", "--f", "json", *exclusion)
    assert (result.returncode, result.stdout, result.stderr) == (
        0, '[{"word": "a", "count": 2}]\n', "")
    for flag, value, diagnostic in (("--top", "-５", "--top must be >= 1"),
                                     ("--min-length", "-10", "--min-length must be >= 1")):
        assert_min_count_no_read([str(path), *exclusion, flag, value], 2, diagnostic, monkeypatch, capsys)
    parser = build_parser()
    parsed = parser.parse_args([*exclusion, "--", "-filename"])
    assert parsed.filename == "-filename" and parsed.exclude == list(exclusion[1:])
    # -- terminates classification even if a prior exclusion was consumed.
    hyphen_file = tmp_path / "-filename"
    hyphen_file.write_text("pear", encoding="utf-8")
    result = subprocess.run([sys.executable, "-m", "wordfreq", *exclusion, "--", "-filename"],
                            cwd=tmp_path, env={**os.environ, "PYTHONPATH": str(ROOT)},
                            capture_output=True, text=True, timeout=10)
    assert (result.returncode, result.stdout, result.stderr) == (0, "1\tpear\n", "")


@pytest.mark.parametrize("flag", sorted({
    name[:end] for name in ("--min-count", "--min-length") for end in range(3, len(name))
}))
@pytest.mark.parametrize("equals", [False, True])
def test_exclude_min_exact_names(monkeypatch, capsys, flag, equals):
    options = [flag + "=2"] if equals else [flag, "2"]
    assert_min_count_no_read(["unused", "--e", "absent", *options], 2,
                             "unrecognized arguments: " + " ".join(options), monkeypatch, capsys)


@pytest.mark.parametrize("equals", [False, True])
@pytest.mark.parametrize("value", ["don't", "apple pear", "", " apple ", "café", "cafe\u0301", "Straße"])
def test_exclude_raw_and_reuse(capsys, monkeypatch, equals, value):
    from wordfreq.__main__ import build_parser

    parser = build_parser()
    seen = []
    original = parser._get_values

    def values(action, strings):
        seen.append((action.dest, list(strings)))
        return original(action, strings)

    monkeypatch.setattr(parser, "_get_values", values)
    options = ["--exclude=" + value] if equals else ["--exclude", value]
    parsed = parser.parse_args(["unused", *options, "--ex=-5", "--e", "-.5"])
    assert parsed.exclude == [value, "-5", "-.5"]
    assert [strings for dest, strings in seen if dest == "exclude"] == [[value], ["-5"], ["-.5"]]
    with pytest.raises(SystemExit) as exited:
        parser.parse_args(["unused", "--exclude", "-1e3"])
    assert exited.value.code == 2
    capsys.readouterr()
    # Last scanned token can leave pending true unless finally restores scope.
    with pytest.raises(SystemExit):
        parser.parse_args(["--exclude"])
    capsys.readouterr()
    assert parser.parse_args(["-５"]).filename == "-５"
    assert parser.parse_args(["unused", "--top", "-５"]).top == -5
    assert parser.parse_args(["unused", "--exclude", "-5"]).exclude == ["-5"]


@pytest.mark.parametrize("flag", ["--top", "--min-count", "--min-length"])
@pytest.mark.parametrize("equals", [False, True])
@pytest.mark.parametrize("value", ["-5", "-0", "-12", "-.5", "-0.5", "-1e3", "-1_000", "-0x5", "-inf", "-1.", "-５",
                                  "２", " 2", "2 ", "+2", "0_2", "02", "abc", ""])
def test_exclude_legacy_raw_numbers(capsys, monkeypatch, flag, equals, value):
    from wordfreq.__main__ import build_parser

    def parse(extra):
        parser = build_parser()
        seen = []
        original = parser._get_values

        def values(action, strings):
            seen.append((action.dest, list(strings)))
            return original(action, strings)

        monkeypatch.setattr(parser, "_get_values", values)
        options = [flag + "=" + value] if equals else [flag, value]
        try:
            parsed = parser.parse_args(["unused", *extra, *options])
            outcome = (0, getattr(parsed, flag[2:].replace("-", "_")))
        except SystemExit as error:
            outcome = (error.code, capsys.readouterr().err.splitlines()[-1])
        return outcome, [item for item in seen if item[0] != "exclude"]

    assert parse(["--e", "-5"]) == parse([])


_EXCLUDE_LEGACY_PRIORITY = (
    ("--top", "x"), ("--min-count", "abc"), ("--min-length", "abc"),
    ("--sort", "bad"), ("--percent=true",), ("--top", "0"),
    ("--min-length", "0"), ("--help",),
)


@pytest.mark.parametrize("left", _EXCLUDE_LEGACY_PRIORITY, ids=lambda value: "wave_terminal-left-" + "-".join(value))
@pytest.mark.parametrize("right", _EXCLUDE_LEGACY_PRIORITY)
@pytest.mark.parametrize("exclusion", [("--exclude", "absent"), ("--exclude=-1e3",), ("--ex", "-.5")])
def test_exclude_priority_pairs(monkeypatch, capsys, left, right, exclusion):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    baseline = run_cli("unused", *left, *right)
    options = ["unused", *exclusion, *left, *right]
    result = run_cli(*options)
    assert (result.returncode, result.stdout, result.stderr) == (
        baseline.returncode, baseline.stdout, baseline.stderr)
    with pytest.raises(SystemExit) as exited:
        main(options)
    captured = capsys.readouterr()
    assert (exited.value.code, captured.out, captured.err) == (result.returncode, result.stdout, result.stderr)
    read.assert_not_called()


@pytest.mark.parametrize("columns", [20, 40, 80])
def test_exclude_help(monkeypatch, capsys, columns):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    env = os.environ.copy()
    env["COLUMNS"] = str(columns)
    result = subprocess.run([sys.executable, "-m", "wordfreq", "--help"],
                            cwd=ROOT, env=env, capture_output=True, text=True, timeout=10)
    assert (result.returncode, result.stderr) == (0, "")
    read = Mock(side_effect=AssertionError("help must not read input"))
    monkeypatch.setattr(FileSource, "read_text", read)
    monkeypatch.setenv("COLUMNS", str(columns))
    with pytest.raises(SystemExit) as exited:
        main(["--help"])
    captured = capsys.readouterr()
    assert (exited.value.code, captured.out, captured.err) == (0, result.stdout, "")
    read.assert_not_called()
    # Exclude usage and all other options: count examples in the description only.
    section = result.stdout.split("\n  --exclude WORD", 1)[1].split("\n  --min-count N", 1)[0]
    help_text = " ".join(section.split())
    assert help_text.count("--exclude the --exclude a") == 1
    assert "--exclude=-word" in help_text
    for meaning in (
        "repeat", "whole-value casefold exact match", "not split or trimmed",
        "no NFC/NFD equivalence", "combining marks", "existing word boundaries",
        "--exclude=VALUE", "accepted does not mean matched",
        "does not match word", "space-separated -word is a missing-value error",
        "-5 is accepted", "ASCII", r"-(?:[0-9]+|[0-9]*\.[0-9]+)",
        "integers or decimals only", "--e", "--ex", "unique prefixes",
        "future options", "ambiguous", "prefer full --exclude",
    ):
        assert meaning in help_text
    for token in ("--exclude=-word", "--exclude=VALUE", r"-(?:[0-9]+|[0-9]*\.[0-9]+)"):
        assert token in section  # Not reconstructed by whitespace normalization.
    import re
    assert re.search(r"--\s+exclude|--exclude=\s+-word|--exclude=-\s+word", section) is None


@pytest.mark.parametrize("mutation", ["runtime-exclusion", "global-negative", "help-hyphens"],
                         ids=lambda value: "wave_terminal-" + value)
def test_exclude_parser_mutations(tmp_path, mutation):
    """An already-green legacy boundary must reject the tempting global fix."""
    import xml.etree.ElementTree as ET

    repo = tmp_path / "product-copy"
    shutil.copytree(ROOT / "wordfreq", repo / "wordfreq",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (repo / "tests").mkdir()
    shutil.copy2(ROOT / "tests/test_cli.py", repo / "tests/test_cli.py")
    path = repo / "wordfreq/__main__.py"
    original = path.read_text(encoding="utf-8")
    replacements = {
        "runtime-exclusion": ('if pending and arg_string.startswith("-") and (',
                              'if False and arg_string.startswith("-") and ('),
        "global-negative": ('    parser.add_argument("filename")',
                            '    parser._negative_number_matcher = re.compile(r"-(?:[0-9]+|[0-9]*\\.[0-9]+)\\Z")\n'
                            '    parser.add_argument("filename")'),
        "help-hyphens": ('break_on_hyphens=False', 'break_on_hyphens=True'),
    }
    old, new = replacements[mutation]
    assert original.count(old) == 1
    path.write_text(original.replace(old, new), encoding="utf-8")
    report = tmp_path / "result.xml"
    target = {"runtime-exclusion": "test_exclude_parser",
              "global-negative": "test_exclude_legacy_parser_boundaries",
              "help-hyphens": "test_exclude_help"}[mutation]
    command = [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", "-q",
               "--basetemp=" + str(tmp_path / "nested"), "--junitxml=" + str(report),
               "tests/test_cli.py::" + target]
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    fault = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    evidence = ET.parse(report).getroot()
    assert fault.returncode == 1, fault.stdout + fault.stderr
    assert evidence.findall(".//failure") and not evidence.findall(".//error"), fault.stdout
    assert all("AssertionError" in (failure.text or "") for failure in evidence.findall(".//failure"))
    shutil.copy2(report, tmp_path / "fault.xml")
    (tmp_path / "fault.log").write_text(fault.stdout + fault.stderr, encoding="utf-8")
    path.write_text(original, encoding="utf-8")
    restored = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    (tmp_path / "restored.log").write_text(restored.stdout + restored.stderr, encoding="utf-8")
    assert restored.returncode == 0, restored.stdout + restored.stderr
    assert not ET.parse(report).getroot().findall(".//failure")


@pytest.mark.parametrize("mutation", ["lower", "split", "mutate-counter", "after-top"],
                         ids=lambda value: "wave_terminal-" + value)
def test_exclude_mutations(tmp_path, mutation):
    """Prove already-green boundaries detect isolated faults, then restored code."""
    import xml.etree.ElementTree as ET

    repo = tmp_path / "product-copy"
    shutil.copytree(ROOT / "wordfreq", repo / "wordfreq",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (repo / "tests").mkdir()
    for name in ("test_exclusion.py", "test_cli.py"):
        shutil.copy2(ROOT / "tests" / name, repo / "tests" / name)
    replacements = {
        "lower": ("tokenizer.py", "value.casefold() for value in values", "value.lower() for value in values"),
        "split": ("tokenizer.py", "value.casefold() for value in values",
                  "token.casefold() for value in values for token in value.split()"),
        "mutate-counter": ("aggregator.py",
                           "    return Counter({word: count for word, count in counts.items() if word not in excluded})",
                           "    for word in excluded:\n        counts.pop(word, None)\n    return counts"),
        "after-top": ("__main__.py", "remaining_counts = exclude_counts(counts, excluded)",
                      "remaining_counts = exclude_counts(Counter(top_words(counts, args.top)), excluded)"),
    }
    filename, old, new = replacements[mutation]
    path = repo / "wordfreq" / filename
    original = path.read_text(encoding="utf-8")
    assert original.count(old) == 1
    faulty = original.replace(old, new)
    if mutation == "after-top":
        faulty = faulty.replace("import argparse\n", "import argparse\nfrom collections import Counter\n")
    path.write_text(faulty, encoding="utf-8")
    report = tmp_path / "mutation.xml"
    command = [sys.executable, "-m", "pytest", "-p", "no:cacheprovider",
               "--basetemp=" + str(tmp_path / "nested-pytest"), "--junitxml=" + str(report), "-q",
               "tests/test_exclusion.py::test_exclusion_core_boundaries",
               "tests/test_cli.py::test_exclude_outputs", "tests/test_cli.py::test_exclude_tracer"]
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    fault = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    evidence = ET.parse(report).getroot()
    assert fault.returncode == 1, fault.stdout + fault.stderr
    assert evidence.findall(".//failure"), fault.stdout
    assert not evidence.findall(".//error"), fault.stdout
    assert all("AssertionError" in (failure.text or "") or "assert " in (failure.text or "")
               for failure in evidence.findall(".//failure"))
    # Keep unmodified reports under the pytest scratch directory only.
    shutil.copy2(report, tmp_path / "fault.xml")
    path.write_text(original, encoding="utf-8")
    restored = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    assert restored.returncode == 0, restored.stdout + restored.stderr
    assert not ET.parse(report).getroot().findall(".//failure")


@pytest.mark.parametrize("output_format,expected", [
    ("text", "2\ta\t66.67%\n1\tb\t33.33%\n"),
    ("json", '[{"word": "a", "count": 2, "percent": "66.67"}, {"word": "b", "count": 1, "percent": "33.33"}]\n'),
], ids=["text", "json"])
def test_percent_two_thirds_e2e(tmp_path, output_format, expected):
    path = tmp_path / "input.txt"
    path.write_text("a a b", encoding="utf-8")
    result = run_cli(path, "--percent", "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        items = json.loads(result.stdout)
        assert [(item["word"], item["count"]) for item in items] == [("a", 2), ("b", 1)]
        assert all(type(item["count"]) is int for item in items)
        assert all(type(item["percent"]) is str and "%" not in item["percent"] for item in items)


@pytest.mark.parametrize("output_format,top,expected", [
    ("text", 1, "2\tapple\t50.00%\n"),
    ("text", 3, "2\tapple\t50.00%\n1\tbanana\t25.00%\n1\tcherry\t25.00%\n"),
    ("json", 1, '[{"word": "apple", "count": 2, "percent": "50.00"}]\n'),
    ("json", 3, '[{"word": "apple", "count": 2, "percent": "50.00"}, {"word": "banana", "count": 1, "percent": "25.00"}, {"word": "cherry", "count": 1, "percent": "25.00"}]\n'),
    (None, 1, "2\tapple\t50.00%\n"),
    (None, 3, "2\tapple\t50.00%\n1\tbanana\t25.00%\n1\tcherry\t25.00%\n"),
], ids=["text-top1", "text-top3", "json-top1", "json-top3", "default-top1", "default-top3"])
def test_percent_top_denominator(tmp_path, output_format, top, expected):
    path = tmp_path / "input.txt"
    path.write_text("apple apple banana cherry", encoding="utf-8")
    options = () if output_format is None else ("--format", output_format)
    result = run_cli(path, "--percent", "--top", top, *options)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("content,text_expected,json_expected", [
    ("apple apple", "2\tapple\t100.00%\n", '[{"word": "apple", "count": 2, "percent": "100.00"}]\n'),
    ("rare " + "common " * 31, "31\tcommon\t96.88%\n1\trare\t3.13%\n", '[{"word": "common", "count": 31, "percent": "96.88"}, {"word": "rare", "count": 1, "percent": "3.13"}]\n'),
    ("rare " * 201 + "common " * 19799, "19799\tcommon\t99.00%\n201\trare\t1.01%\n", '[{"word": "common", "count": 19799, "percent": "99.00"}, {"word": "rare", "count": 201, "percent": "1.01"}]\n'),
    ("a b c", "1\ta\t33.33%\n1\tb\t33.33%\n1\tc\t33.33%\n", '[{"word": "a", "count": 1, "percent": "33.33"}, {"word": "b", "count": 1, "percent": "33.33"}, {"word": "c", "count": 1, "percent": "33.33"}]\n'),
], ids=["single", "half-32", "half-20000", "no-adjustment"])
def test_percent_rounding_e2e(tmp_path, output_format, content, text_expected, json_expected):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    expected = text_expected if output_format == "text" else json_expected
    result = run_cli(path, "--percent", "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("output_format,expected", [
    ("text", "1\ta\t50.00%\n1\tb\t50.00%\n"),
    ("json", '[{"word": "a", "count": 1, "percent": "50.00"}, {"word": "b", "count": 1, "percent": "50.00"}]\n'),
])
@pytest.mark.parametrize("options", [("--percent",), ("--percent", "--percent"), ("--perc",), ("--p",)])
def test_percent_parser_variants(tmp_path, output_format, expected, options):
    path = tmp_path / "input.txt"
    path.write_text("a b", encoding="utf-8")
    result = run_cli(path, *options, "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


def test_min_length_help_contract(monkeypatch, capsys):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli("--help")
    assert (result.returncode, result.stderr) == (0, "")
    with pytest.raises(SystemExit) as exited:
        main(["--help"])
    assert exited.value.code == 0
    read.assert_not_called()
    captured = capsys.readouterr()
    assert (captured.out, captured.err) == (result.stdout, "")
    help_text = " ".join(result.stdout.split())
    for meaning in (
        "usage:", "--min-length N", "keep words with length >= N",
        "integer >= 1", "default: 1", "Unicode code points after casefold",
    ):
        assert meaning in help_text


def test_percent_help_contract():
    result = run_cli("--help")
    assert (result.returncode, result.stderr) == (0, "")
    help_text = " ".join(result.stdout.split())
    for meaning in (
        "no value", "disabled by default",
        "percentage of all counted words before top",
        "rounded half up to 2 decimal places",
        "extra text column with %", "JSON percent string without %",
    ):
        assert meaning in help_text
    assert "%%" not in help_text
    import re
    blocks = re.findall(r"^  (\S.*?)(?=^  \S|\Z)", result.stdout, re.M | re.S)
    word_first = [block for block in blocks if block.split()[0] == "--word-first"]
    assert len(word_first) == 1
    legacy_help = result.stdout.replace(word_first[0], "", 1)
    assert legacy_help.count("%") == 2  # One literal sign for each existing format explanation.
    assert "[--percent]" in help_text
    assert "--percent PERCENT" not in help_text


@pytest.mark.parametrize("options,code", [
    (("--percent=true", "--help"), 2),
    (("--help", "--percent=true"), 0),
])
def test_percent_help_error_order(options, code):
    result = run_cli(*options)
    assert result.returncode == code
    if code == 0:
        normal = run_cli("--help")
        assert (result.stdout, result.stderr) == (normal.stdout, "")
    else:
        assert result.stdout == ""
        assert "argument --percent: ignored explicit argument 'true'" in result.stderr
        assert "Traceback" not in result.stderr


@pytest.mark.parametrize("options,code", [
    (("unused", "--percent=true"), 2),
    (("--percent=true", "--help"), 2),
    (("--help", "--percent=true"), 0),
    (("--help",), 0),
])
def test_percent_invalid_before_read(monkeypatch, capsys, options, code):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exit_info:
        main(list(options))
    assert exit_info.value.code == code
    read.assert_not_called()
    captured = capsys.readouterr()
    if code == 0:
        assert captured.out.startswith("usage:")
        assert captured.err == ""
    else:
        assert captured.out == ""
        assert "argument --percent: ignored explicit argument 'true'" in captured.err
        assert "Traceback" not in captured.err


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("content,top,expected", [
    ("apple apple banana", 10, (
        "2\tapple\n1\tbanana\n",
        "2\tapple\t66.67%\n1\tbanana\t33.33%\n",
        '[{"word": "apple", "count": 2}, {"word": "banana", "count": 1}]\n',
        '[{"word": "apple", "count": 2, "percent": "66.67"}, {"word": "banana", "count": 1, "percent": "33.33"}]\n',
    )),
    ("", 10, ("", "", "[]\n", "[]\n")),
    ("!!!", 10, ("", "", "[]\n", "[]\n")),
    ("Banana APPLE apple banana cherry", 2, (
        "2\tapple\n2\tbanana\n", "2\tapple\t40.00%\n2\tbanana\t40.00%\n",
        '[{"word": "apple", "count": 2}, {"word": "banana", "count": 2}]\n',
        '[{"word": "apple", "count": 2, "percent": "40.00"}, {"word": "banana", "count": 2, "percent": "40.00"}]\n',
    )),
    ("Straße STRASSE 日本語", 10, (
        "2\tstrasse\n1\t日本語\n", "2\tstrasse\t66.67%\n1\t日本語\t33.33%\n",
        r'[{"word": "strasse", "count": 2}, {"word": "\u65e5\u672c\u8a9e", "count": 1}]' + "\n",
        r'[{"word": "strasse", "count": 2, "percent": "66.67"}, {"word": "\u65e5\u672c\u8a9e", "count": 1, "percent": "33.33"}]' + "\n",
    )),
], ids=["normal", "empty", "punctuation", "ties-top2", "unicode"])
def test_percent_compatibility_matrix(tmp_path, output_format, percent, content, top, expected):
    path = tmp_path / "input.txt"
    path.write_bytes(content.encode("utf-8"))
    options = ("--percent",) if percent else ()
    result = run_cli(path, "--format", output_format, "--top", top, *options)
    index = (2 if output_format == "json" else 0) + int(percent)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected[index], "")
    if output_format == "json":
        assert result.stdout.isascii()
        assert result.stdout.count("\n") == 1
        for item in json.loads(result.stdout):
            assert type(item["count"]) is int
            assert list(item) == (["word", "count", "percent"] if percent else ["word", "count"])
            if percent:
                assert type(item["percent"]) is str and "%" not in item["percent"]


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("invalid_utf8", [False, True], ids=["missing", "invalid-utf8"])
def test_percent_input_errors(tmp_path, output_format, invalid_utf8):
    path = tmp_path / "input.txt"
    if invalid_utf8:
        path.write_bytes(b"hello\xff")
    diagnostics = []
    for options in ((), ("--percent",)):
        result = run_cli(path, "--format", output_format, *options)
        assert (result.returncode, result.stdout) == (1, "")
        assert len(result.stderr.splitlines()) == 1
        assert str(path) in result.stderr
        assert "Traceback" not in result.stderr
        diagnostics.append(result.stderr)
    assert diagnostics[0] == diagnostics[1]


@pytest.mark.parametrize("options,diagnostic", [
    (("--top", "0"), "--top must be >= 1"),
    (("--format", "xml"), "invalid choice: 'xml'"),
])
def test_percent_existing_argument_diagnostics(tmp_path, monkeypatch, capsys, options, diagnostic):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    errors = []
    for flag in ((), ("--percent",)):
        argv = [str(tmp_path / "missing"), *options, *flag]
        result = run_cli(*argv)
        assert (result.returncode, result.stdout) == (2, "")
        assert diagnostic in result.stderr and "Traceback" not in result.stderr
        errors.append([line for line in result.stderr.splitlines() if "wordfreq: error:" in line])
        with pytest.raises(SystemExit) as exit_info:
            main(argv)
        assert exit_info.value.code == 2
        read.assert_not_called()
        captured = capsys.readouterr()
        assert captured.out == ""
        assert diagnostic in captured.err and "Traceback" not in captured.err
    assert errors[0] == errors[1]
    assert len(errors[0]) == 1


def test_default_text_normalizes_sorts_and_limits_to_ten(tmp_path):
    path = tmp_path / "input.txt"
    path.write_text("Zoo APPLE apple zoo Hello hello HELLO one, two. one b c d e f g h", encoding="utf-8")
    result = run_cli(path)
    assert result.returncode == 0, result.stderr
    assert result.stderr == ""
    assert result.stdout == "3\thello\n2\tapple\n2\tone\n2\tzoo\n1\tb\n1\tc\n1\td\n1\te\n1\tf\n1\tg\n"


def test_top_three_selects_three_sorted_words(tmp_path):
    path = tmp_path / "input.txt"
    path.write_text("zoo apple apple bee cat", encoding="utf-8")
    result = run_cli(path, "--top", "3")
    assert result.returncode == 0, result.stderr
    assert result.stdout == "2\tapple\n1\tbee\n1\tcat\n"
    assert result.stderr == ""


def test_top_zero_is_usage_error_before_input_read(tmp_path):
    result = run_cli(tmp_path / "missing", "--top", "0")
    assert result.returncode == 2
    assert result.stdout == ""
    assert "--top must be >= 1" in result.stderr
    assert "Traceback" not in result.stderr


def test_json_is_machine_readable_in_frequency_then_word_order(tmp_path):
    path = tmp_path / "input.txt"
    path.write_text("Zoo zoo Apple apple Straße STRASSE 日本語", encoding="utf-8")
    result = run_cli(path, "--format", "json", "--top", "3")
    assert result.returncode == 0, result.stderr
    assert result.stderr == ""
    assert json.loads(result.stdout) == [
        {"word": "apple", "count": 2},
        {"word": "strasse", "count": 2},
        {"word": "zoo", "count": 2},
    ]
    assert result.stdout.endswith("\n")
    assert len(result.stdout.splitlines()) == 1


def test_missing_file_is_single_line_error_without_traceback(tmp_path):
    result = run_cli(tmp_path / "missing")
    assert result.returncode == 1
    assert result.stdout == ""
    assert len(result.stderr.splitlines()) == 1
    assert "missing" in result.stderr
    assert "Traceback" not in result.stderr


def test_top_three_outputs_all_when_fewer_words_exist(tmp_path):
    path = tmp_path / "input.txt"
    path.write_text("zoo apple apple", encoding="utf-8")
    result = run_cli(path, "--top", "3")
    assert (result.returncode, result.stdout, result.stderr) == (0, "2\tapple\n1\tzoo\n", "")


def test_top_one_is_smallest_allowed_limit(tmp_path):
    path = tmp_path / "input.txt"
    path.write_text("zoo apple apple", encoding="utf-8")
    result = run_cli(path, "--top", "1")
    assert (result.returncode, result.stdout, result.stderr) == (0, "2\tapple\n", "")


@pytest.mark.parametrize("options", [("--top", "abc"), ("--top=-1",), ("--top", "-1")])
def test_invalid_top_is_usage_error(tmp_path, options):
    result = run_cli(tmp_path / "missing", *options)
    assert result.returncode == 2
    assert result.stdout == ""
    assert "wordfreq: error:" in result.stderr
    assert "Traceback" not in result.stderr


def test_invalid_format_is_usage_error(tmp_path):
    result = run_cli(tmp_path / "missing", "--format", "xml")
    assert result.returncode == 2
    assert result.stdout == ""
    assert "invalid choice" in result.stderr
    assert "Traceback" not in result.stderr


def test_no_file_is_usage_error():
    result = run_cli()
    assert result.returncode == 2
    assert result.stdout == ""
    assert "filename" in result.stderr
    assert "Traceback" not in result.stderr


def test_two_files_are_usage_error(tmp_path):
    result = run_cli(tmp_path / "first", tmp_path / "second")
    assert result.returncode == 2
    assert result.stdout == ""
    assert "unrecognized arguments" in result.stderr
    assert "Traceback" not in result.stderr


def test_invalid_utf8_is_single_line_input_error(tmp_path):
    path = tmp_path / "invalid.txt"
    path.write_bytes(b"hello\xff")
    result = run_cli(path)
    assert result.returncode == 1
    assert result.stdout == ""
    assert len(result.stderr.splitlines()) == 1
    assert "Traceback" not in result.stderr


def test_unopenable_directory_is_single_line_input_error(tmp_path):
    result = run_cli(tmp_path)
    assert result.returncode == 1
    assert result.stdout == ""
    assert len(result.stderr.splitlines()) == 1
    assert "Traceback" not in result.stderr


@pytest.mark.parametrize("output_format,expected", [("text", ""), ("json", "[]\n")])
def test_empty_file_is_success(tmp_path, output_format, expected):
    path = tmp_path / "empty.txt"
    path.write_bytes(b"")
    result = run_cli(path, "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


def test_explicit_text_format_matches_default(tmp_path):
    path = tmp_path / "input.txt"
    path.write_text("hello HELLO world", encoding="utf-8")
    result = run_cli(path, "--format", "text")
    assert (result.returncode, result.stdout, result.stderr) == (0, "2\thello\n1\tworld\n", "")


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
def test_cli_leaves_input_and_git_worktree_unchanged(tmp_path, output_format, percent, sort):
    options = (() if sort is None else ("--sort", sort)) + (("--percent",) if percent else ())
    # A cold package in its own repo prevents earlier tests from hiding writes.
    repo = tmp_path / "repo"
    repo.mkdir()
    shutil.copytree(ROOT / "wordfreq", repo / "wordfreq",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    if (ROOT / ".gitignore").exists():
        shutil.copy2(ROOT / ".gitignore", repo / ".gitignore")
    subprocess.run(["git", "init", "--quiet", str(repo)], check=True)
    # Track the baseline so content changes show up, not just new paths.
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    inputs = tmp_path / "inputs"
    inputs.mkdir()
    path = inputs / "input.txt"
    content = b"hello HELLO world"
    path.write_bytes(content)
    env = os.environ.copy()
    env.pop("PYTHONDONTWRITEBYTECODE", None)
    before = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=repo, capture_output=True, check=True).stdout
    result = subprocess.run(
        [sys.executable, "-m", "wordfreq", str(path), "--format", output_format, *options], cwd=repo,
        env=env, capture_output=True, text=True, timeout=10,
    )
    after = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=repo, capture_output=True, check=True).stdout
    assert result.returncode == 0
    assert result.stderr == ""
    assert path.read_bytes() == content
    assert list(inputs.iterdir()) == [path]
    assert after == before


def test_package_declares_only_development_dependencies():
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert config["project"]["name"] == "wordfreq"
    assert config["project"]["dependencies"] == []
    assert config["project"]["optional-dependencies"] == {"dev": ["pytest"]}
    assert config["build-system"]["build-backend"] == "setuptools.build_meta"
    assert config["tool"]["setuptools"]["packages"] == ["wordfreq"]


@pytest.mark.parametrize("output_format,expected", [
    ("text", "2\tbeta\n3\tzebra\n"),
    ("json", '[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]\n'),
])
def test_sort_selected_pairs_e2e(tmp_path, output_format, expected):
    path = tmp_path / "input.txt"
    path.write_text("zebra zebra zebra beta beta alpha", encoding="utf-8")
    result = run_cli(path, "--top", "2", "--sort", "word", "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        items = json.loads(result.stdout)
        assert all(type(item["count"]) is int for item in items)
        assert all(list(item) == ["word", "count"] for item in items)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
@pytest.mark.parametrize("top", [1, 3, 10, 20])
def test_sort_default_count_compatibility(tmp_path, output_format, percent, sort, top):
    path = tmp_path / "input.txt"
    path.write_text("ZEBRA zebra zebra Beta beta ALPHA alpha", encoding="utf-8")
    # Fixed frequency oracle; only the presentation of the selected rows changes.
    rows = [("zebra", 3, "42.86")] if top == 1 else [
        ("zebra", 3, "42.86"), ("alpha", 2, "28.57"), ("beta", 2, "28.57")]
    if sort == "word" and top != 1:
        rows = [("alpha", 2, "28.57"), ("beta", 2, "28.57"), ("zebra", 3, "42.86")]
    options = (() if sort is None else ("--sort", sort)) + (("--percent",) if percent else ())
    if output_format == "text":
        expected = "".join(f"{count}\t{word}" + (f"\t{share}%" if percent else "") + "\n"
                           for word, count, share in rows)
    else:
        expected = json.dumps([dict(word=word, count=count, **({"percent": share} if percent else {}))
                               for word, count, share in rows]) + "\n"
    result = run_cli(path, "--top", top, "--format", output_format, *options)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
@pytest.mark.parametrize("content,top,count_rows,word_rows", [
    ("Zebra zebra zebra beta beta alpha", 3,
     [("zebra", 3, "50.00"), ("beta", 2, "33.33"), ("alpha", 1, "16.67")],
     [("alpha", 1, "16.67"), ("beta", 2, "33.33"), ("zebra", 3, "50.00")]),
    ("zebra zebra beta alpha", 2,
     [("zebra", 2, "50.00"), ("alpha", 1, "25.00")],
     [("alpha", 1, "25.00"), ("zebra", 2, "50.00")]),
    ("a b b c c d d e e f f g g h h i i j j k k", None,
     [("b", 2, "9.52"), ("c", 2, "9.52"), ("d", 2, "9.52"), ("e", 2, "9.52"),
      ("f", 2, "9.52"), ("g", 2, "9.52"), ("h", 2, "9.52"), ("i", 2, "9.52"),
      ("j", 2, "9.52"), ("k", 2, "9.52")],
     [("b", 2, "9.52"), ("c", 2, "9.52"), ("d", 2, "9.52"), ("e", 2, "9.52"),
      ("f", 2, "9.52"), ("g", 2, "9.52"), ("h", 2, "9.52"), ("i", 2, "9.52"),
      ("j", 2, "9.52"), ("k", 2, "9.52")]),
    ("zebra zebra alpha", 20,
     [("zebra", 2, "66.67"), ("alpha", 1, "33.33")],
     [("alpha", 1, "33.33"), ("zebra", 2, "66.67")]),
    ("zebra zebra alpha", 1, [("zebra", 2, "66.67")], [("zebra", 2, "66.67")]),
], ids=["S02", "S05-tie", "S06-default-ten", "S07-top20", "top1"])
def test_sort_word_selection_boundaries(tmp_path, output_format, percent, sort, content, top, count_rows, word_rows):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    rows = word_rows if sort == "word" else count_rows
    options = (() if sort is None else ("--sort", sort)) + (("--percent",) if percent else ())
    if top is not None:
        options += ("--top", top)
    if output_format == "text":
        expected = "".join(f"{count}\t{word}" + (f"\t{share}%" if percent else "") + "\n"
                           for word, count, share in rows)
    else:
        expected = json.dumps([dict(word=word, count=count, **({"percent": share} if percent else {}))
                               for word, count, share in rows]) + "\n"
    result = run_cli(path, "--format", output_format, *options)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
@pytest.mark.parametrize("content,rows", [
    ("éclair zebra ångström Alpha", [("alpha", 1, "25.00"), ("zebra", 1, "25.00"),
                                    ("ångström", 1, "25.00"), ("éclair", 1, "25.00")]),
    ("é e\u0301 Straße STRASSE", [("strasse", 2, "50.00"), ("e", 1, "25.00"), ("é", 1, "25.00")]),
], ids=["S03-codepoints", "no-extra-normalization"])
def test_sort_unicode_codepoint_order(tmp_path, output_format, percent, sort, content, rows):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    if sort == "word" and content.startswith("é e"):
        rows = [("e", 1, "25.00"), ("strasse", 2, "50.00"), ("é", 1, "25.00")]
    options = (() if sort is None else ("--sort", sort)) + (("--percent",) if percent else ())
    if output_format == "text":
        expected = "".join(f"{count}\t{word}" + (f"\t{share}%" if percent else "") + "\n"
                           for word, count, share in rows)
    else:
        expected = json.dumps([dict(word=word, count=count, **({"percent": share} if percent else {}))
                               for word, count, share in rows], ensure_ascii=True) + "\n"
    result = run_cli(path, "--format", output_format, *options)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        assert result.stdout.isascii() and result.stdout.count("\n") == 1


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
@pytest.mark.parametrize("content", ["", "!!!", "Alpha ALPHA"])
def test_sort_empty_and_single(tmp_path, output_format, percent, sort, content):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    options = (() if sort is None else ("--sort", sort)) + (("--percent",) if percent else ())
    expected = "" if output_format == "text" else "[]\n"
    if content == "Alpha ALPHA":
        if output_format == "text":
            expected = "2\talpha\t100.00%\n" if percent else "2\talpha\n"
        else:
            expected = ('[{"word": "alpha", "count": 2, "percent": "100.00"}]\n' if percent
                        else '[{"word": "alpha", "count": 2}]\n')
    result = run_cli(path, "--format", output_format, *options)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
def test_sort_percent_format_matrix(tmp_path, output_format, percent, sort):
    path = tmp_path / "input.txt"
    path.write_text("zebra zebra zebra beta beta alpha", encoding="utf-8")
    options = (() if sort is None else ("--sort", sort)) + (("--percent",) if percent else ())
    if sort == "word":
        outputs = (
            "2\tbeta\n3\tzebra\n", "2\tbeta\t33.33%\n3\tzebra\t50.00%\n",
            '[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]\n',
            '[{"word": "beta", "count": 2, "percent": "33.33"}, {"word": "zebra", "count": 3, "percent": "50.00"}]\n')
    else:
        outputs = (
            "3\tzebra\n2\tbeta\n", "3\tzebra\t50.00%\n2\tbeta\t33.33%\n",
            '[{"word": "zebra", "count": 3}, {"word": "beta", "count": 2}]\n',
            '[{"word": "zebra", "count": 3, "percent": "50.00"}, {"word": "beta", "count": 2, "percent": "33.33"}]\n')
    expected = outputs[(2 if output_format == "json" else 0) + int(percent)]
    result = run_cli(path, "--top", 2, "--format", output_format, *options)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        assert result.stdout.isascii() and result.stdout.count("\n") == 1
        for item in json.loads(result.stdout):
            assert list(item) == (["word", "count", "percent"] if percent else ["word", "count"])
            assert type(item["count"]) is int
            if percent:
                assert type(item["percent"]) is str and "%" not in item["percent"]


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("invalid_utf8", [False, True], ids=["S10-missing", "S11-invalid-utf8"])
def test_sort_input_errors(tmp_path, output_format, percent, invalid_utf8):
    path = tmp_path / "input.txt"
    if invalid_utf8:
        path.write_bytes(b"hello\xff")
    diagnostics = []
    for sort in (None, "count", "word"):
        options = (() if sort is None else ("--sort", sort)) + (("--percent",) if percent else ())
        result = run_cli(path, "--format", output_format, *options)
        assert (result.returncode, result.stdout) == (1, "")
        assert len(result.stderr.splitlines()) == 1
        assert str(path) in result.stderr and "Traceback" not in result.stderr
        diagnostics.append(result.stderr)
    assert diagnostics[0] == diagnostics[1] == diagnostics[2]


def test_sort_help_contract(monkeypatch, capsys):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli("--help")
    assert (result.returncode, result.stderr) == (0, "")
    with pytest.raises(SystemExit) as exit_info:
        main(["--help"])
    assert exit_info.value.code == 0
    read.assert_not_called()
    captured = capsys.readouterr()
    assert (captured.out, captured.err) == (result.stdout, "")
    help_text = " ".join(result.stdout.split())
    for meaning in (
        "--sort {count,word}", "default: count",
        "count: descending frequency", "ties by ascending normalized word",
        "word: ascending Unicode code point order", "casefold normalized words",
        "not locale collation", "select top words first", "default: 10",
        "then apply display order", "rounded half up to 2 decimal places",
    ):
        assert meaning in help_text


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("options,word_order", [
    (("--sort", "word", "--sort", "count"), False),
    (("--sort", "count", "--sort", "word"), True),
    (("--sort=word",), True), (("--sort=count",), False),
    (("--so", "word"), True),
], ids=["S17-last-count", "S17-last-word", "S19-equals-word", "S19-equals-count", "S21-abbrev"])
def test_sort_valid_parser_variants(tmp_path, output_format, options, word_order):
    path = tmp_path / "input.txt"
    path.write_text("zebra zebra alpha", encoding="utf-8")
    if output_format == "text":
        expected = "1\talpha\n2\tzebra\n" if word_order else "2\tzebra\n1\talpha\n"
    else:
        expected = ('[{"word": "alpha", "count": 1}, {"word": "zebra", "count": 2}]\n' if word_order
                    else '[{"word": "zebra", "count": 2}, {"word": "alpha", "count": 1}]\n')
    result = run_cli(path, *options, "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("options,diagnostic", [
    (("missing", "--sort", "name"), "argument --sort: invalid choice: 'name'"),
    (("missing", "--sort", "COUNT"), "argument --sort: invalid choice: 'COUNT'"),
    (("input.txt", "--sort"), "argument --sort: expected one argument"),
    (("--sort", "input.txt"), "argument --sort: invalid choice: 'input.txt'"),
    (("--sort", "word"), "the following arguments are required: filename"),
    (("--sort", "count"), "the following arguments are required: filename"),
    (("input.txt", "--sort", "bad", "--sort", "word"), "argument --sort: invalid choice: 'bad'"),
    (("input.txt", "--sort="), "argument --sort: invalid choice: ''"),
    ((), "the following arguments are required: filename"),
    (("missing", "--top", "0"), "--top must be >= 1"),
    (("missing", "--top", "-1"), "--top must be >= 1"),
    (("missing", "--sort", "count", "--top", "0"), "--top must be >= 1"),
    (("missing", "--sort", "count", "--top", "-1"), "--top must be >= 1"),
    (("missing", "--sort", "word", "--top", "0"), "--top must be >= 1"),
    (("missing", "--sort", "word", "--top", "-1"), "--top must be >= 1"),
])
def test_sort_argument_errors_before_read(monkeypatch, capsys, options, diagnostic):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert (result.returncode, result.stdout) == (2, "")
    assert diagnostic in result.stderr.splitlines()[-1]
    assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exit_info:
        main(list(options))
    assert exit_info.value.code == 2
    read.assert_not_called()
    captured = capsys.readouterr()
    assert (captured.out, captured.err) == ("", result.stderr)


@pytest.mark.parametrize("options,code,diagnostic", [
    (("--help", "--sort", "bad"), 0, None),
    (("--sort", "bad", "--help"), 2, "argument --sort: invalid choice: 'bad'"),
    (("missing", "--sort", "bad", "--top", "0"), 2, "argument --sort: invalid choice: 'bad'"),
    (("missing", "--top", "0", "--sort", "bad"), 2, "argument --sort: invalid choice: 'bad'"),
    (("missing", "--sort", "bad", "--top", "x"), 2, "argument --sort: invalid choice: 'bad'"),
    (("missing", "--top", "x", "--sort", "bad"), 2, "argument --top: invalid int value: 'x'"),
], ids=["S22-help-first", "S23-sort-first", "S24-sort-range", "S24-range-sort", "S25-sort-type", "S25-type-sort"])
def test_sort_help_error_precedence(monkeypatch, capsys, options, code, diagnostic):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert result.returncode == code
    if code == 0:
        normal = run_cli("--help")
        assert (result.stdout, result.stderr) == (normal.stdout, "")
    else:
        assert result.stdout == ""
        error = result.stderr.splitlines()[-1]
        assert diagnostic in error
        assert "--top must be >= 1" not in error
        assert ("argument --top:" in error) == ("argument --top:" in diagnostic)
        assert ("argument --sort:" in error) == ("argument --sort:" in diagnostic)
        assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exit_info:
        main(list(options))
    assert exit_info.value.code == code
    read.assert_not_called()
    captured = capsys.readouterr()
    assert (captured.out, captured.err) == (result.stdout, result.stderr)


def test_readme_runs_as_json_from_repository_without_installation():
    result = run_cli(ROOT / "README.md", "--format", "json")
    assert result.returncode == 0, result.stderr
    assert result.stderr == ""
    assert isinstance(json.loads(result.stdout), list)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("content,minimum,options,rows", [
    ("Apple apple BANANA", 2, (), [("apple", 2)]),
    ("apple apple apple banana banana cherry", 2, ("--top", "1"), [("apple", 3)]),
    ("banana banana apple apple cherry", 2, ("--top", "10"), [("apple", 2), ("banana", 2)]),
    ("apple apple banana", 2, (), [("apple", 2)]),
    ("apple banana", 2, (), []),
    ("", 1, (), []),
    ("zoo zoo 日本語 日本語 éclair éclair Alpha ALPHA rare", 2, (),
     [("alpha", 2), ("zoo", 2), ("éclair", 2), ("日本語", 2)]),
    ("rare " + " ".join(word for word in "lkjihgfedcba" for _ in range(2)), 2, (),
     [(word, 2) for word in "abcdefghij"]),
], ids=["casefold", "top1", "ties-no-refill", "normal", "all-excluded", "empty", "unicode", "default-ten"])
def test_min_count_outputs(tmp_path, output_format, content, minimum, options, rows):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    expected = ("".join(f"{count}\t{word}\n" for word, count in rows) if output_format == "text"
                else json.dumps([dict(word=word, count=count) for word, count in rows], ensure_ascii=True) + "\n")
    result = run_cli(path, "--min-count", minimum, "--format", output_format, *options)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        assert result.stdout.isascii() and result.stdout.count("\n") == 1
        assert all(type(item["count"]) is int and list(item) == ["word", "count"]
                   for item in json.loads(result.stdout))


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("content,options,text_expected,json_expected", [
    ("apple apple banana", (), "2\tapple\n1\tbanana\n",
     '[{"word": "apple", "count": 2}, {"word": "banana", "count": 1}]\n'),
    ("", (), "", "[]\n"),
    ("Straße STRASSE 日本語", (), "2\tstrasse\n1\t日本語\n",
     r'[{"word": "strasse", "count": 2}, {"word": "\u65e5\u672c\u8a9e", "count": 1}]' + "\n"),
    ("Banana APPLE apple banana cherry", ("--top", "2"), "2\tapple\n2\tbanana\n",
     '[{"word": "apple", "count": 2}, {"word": "banana", "count": 2}]\n'),
    ("zebra zebra zebra beta beta alpha", ("--top", "2", "--sort", "word", "--percent"),
     "2\tbeta\t33.33%\n3\tzebra\t50.00%\n",
     '[{"word": "beta", "count": 2, "percent": "33.33"}, {"word": "zebra", "count": 3, "percent": "50.00"}]\n'),
], ids=["normal", "empty", "unicode", "ties-top", "sort-percent"])
def test_min_count_compatibility(tmp_path, output_format, content, options, text_expected, json_expected):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    expected = text_expected if output_format == "text" else json_expected
    for flag in ((), ("--min-count", "1")):
        result = run_cli(path, "--format", output_format, *options, *flag)
        assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


def test_min_count_percent_denominator(tmp_path):
    path = tmp_path / "input.txt"
    path.write_text("a a a b b c", encoding="utf-8")
    result = run_cli(path, "--min-count", "2", "--percent")
    assert (result.returncode, result.stdout, result.stderr) == (0, "3\ta\t50.00%\n2\tb\t33.33%\n", "")


def test_min_count_sort_word(tmp_path):
    path = tmp_path / "input.txt"
    path.write_text("b b b a a c", encoding="utf-8")
    result = run_cli(path, "--min-count", "2", "--sort", "word")
    assert (result.returncode, result.stdout, result.stderr) == (0, "2\ta\n3\tb\n", "")


class MinCountPipelineTests(unittest.TestCase):
    def test_min_count_pipeline(self):
        from collections import Counter
        from contextlib import redirect_stdout, redirect_stderr
        from io import StringIO
        from unittest.mock import patch
        import wordfreq.__main__ as cli

        calls = []
        values = {}
        count_words, filter_min_count, top_words = cli.count_words, cli.filter_min_count, cli.top_words
        filter_by_length = getattr(cli, "filter_by_length", None)
        assert callable(filter_by_length), "length selection must be wired before top"
        normalize_real, exclude_real = cli.normalize_exclusions, cli.exclude_counts

        def normalize(raw):
            calls.append("normalize")
            self.assertEqual(raw, [])
            values["excluded"] = normalize_real(raw)
            return values["excluded"]

        def count(tokens):
            calls.append("count")
            values["counts"] = count_words(tokens)
            return values["counts"]

        def exclude(counts, excluded):
            calls.append("exclude")
            self.assertIs(counts, values["counts"])
            self.assertIs(excluded, values["excluded"])
            values["remaining"] = exclude_real(counts, excluded)
            self.assertIsNot(values["remaining"], counts)
            self.assertEqual(values["remaining"], counts)
            return values["remaining"]

        def select(counts, minimum):
            calls.append("filter")
            self.assertIs(counts, values["remaining"])
            self.assertEqual(minimum, 2)
            values["filtered"] = filter_min_count(counts, minimum)
            return values["filtered"]

        def select_length(counts, minimum):
            calls.append("length")
            self.assertIs(counts, values["maximum"])
            self.assertEqual(minimum, 1)
            values["length_filtered"] = filter_by_length(counts, minimum)
            self.assertIsNot(values["length_filtered"], counts)
            self.assertEqual(counts, Counter({"apple": 3, "banana": 2}))
            return values["length_filtered"]

        def top(counts, limit):
            calls.append("top")
            self.assertEqual(calls, ["normalize", "count", "exclude", "filter", "maximum", "length", "max-length", "top"])
            self.assertIs(counts, values["max_length_filtered"])
            self.assertEqual(counts, Counter({"apple": 3, "banana": 2}))
            self.assertEqual(limit, 1)
            return top_words(counts, limit)

        maximum_real = cli.filter_max_count
        max_length_real = cli.filter_max_length

        def select_max_length(counts, maximum):
            calls.append("max-length")
            self.assertIs(counts, values["length_filtered"])
            self.assertIsNone(maximum)
            values["max_length_filtered"] = max_length_real(counts, maximum)
            self.assertIsNot(values["max_length_filtered"], counts)
            self.assertEqual(values["max_length_filtered"], counts)
            return values["max_length_filtered"]

        def select_maximum(counts, maximum):
            calls.append("maximum")
            self.assertIs(counts, values["filtered"])
            self.assertIsNone(maximum)
            values["maximum"] = maximum_real(counts, maximum)
            self.assertIsNot(values["maximum"], counts)
            self.assertEqual(values["maximum"], counts)
            return values["maximum"]

        with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as directory:
            path = Path(directory) / "input.txt"
            path.write_text("Apple apple APPLE banana banana cherry", encoding="utf-8")
            stdout, stderr = StringIO(), StringIO()
            with patch.object(cli, "count_words", side_effect=count), \
                 patch.object(cli, "normalize_exclusions", side_effect=normalize), \
                 patch.object(cli, "exclude_counts", side_effect=exclude), \
                 patch.object(cli, "filter_min_count", side_effect=select), \
                 patch.object(cli, "filter_max_count", side_effect=select_maximum), \
                 patch.object(cli, "filter_by_length", side_effect=select_length), \
                 patch.object(cli, "filter_max_length", side_effect=select_max_length), \
                 patch.object(cli, "top_words", side_effect=top), \
                 redirect_stdout(stdout), redirect_stderr(stderr), self.assertRaises(SystemExit) as exited:
                cli.main([str(path), "--min-count", "2", "--top", "1"])
            self.assertEqual((exited.exception.code, stdout.getvalue(), stderr.getvalue()), (0, "3\tapple\n", ""))
            self.assertEqual(calls, ["normalize", "count", "exclude", "filter", "maximum", "length", "max-length", "top"])
            self.assertEqual(values["counts"], Counter({"apple": 3, "banana": 2, "cherry": 1}))
            self.assertIsNot(values["counts"], values["filtered"])


class MinCountHelpTests(unittest.TestCase):
    def test_min_count_help_tracer(self):
        from contextlib import redirect_stdout, redirect_stderr
        from io import StringIO
        from unittest.mock import patch
        from wordfreq.__main__ import FileSource, main

        result = run_cli("--help")
        self.assertEqual((result.returncode, result.stderr), (0, ""))
        self.assertTrue(result.stdout)
        stdout, stderr = StringIO(), StringIO()
        with patch.object(FileSource, "read_text", side_effect=AssertionError("input must not be read")) as read, \
             redirect_stdout(stdout), redirect_stderr(stderr), self.assertRaises(SystemExit) as exited:
            main(["--help"])
        self.assertEqual(exited.exception.code, 0)
        read.assert_not_called()
        self.assertEqual((stdout.getvalue(), stderr.getvalue()), (result.stdout, ""))
        help_text = " ".join(result.stdout.split())
        for meaning in (
            "--min-count N", "keep words with count >= N", "default: 1",
            "count: descending frequency", "word: ascending Unicode code point order",
            "rounded half up to 2 decimal places",
        ):
            self.assertIn(meaning, help_text)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("options,rows", [
    (("--min-count", "1"), [("apple", 3), ("banana", 2), ("cherry", 1)]),
    (("--min-count", "2"), [("apple", 3), ("banana", 2)]),
    (("--min-count", "02"), [("apple", 3), ("banana", 2)]),
    (("--min-count=02",), [("apple", 3), ("banana", 2)]),
    (("--min-count", "2", "--min-count", "3"), [("apple", 3)]),
    (("--min-count", "0", "--min-count", "2"), [("apple", 3), ("banana", 2)]),
    (("--min-count=0", "--min-count=02"), [("apple", 3), ("banana", 2)]),
    (("--min-count", "2", "--t", "+2"), [("apple", 3), ("banana", 2)]),
    (("--min-count", "2", "--t", "２"), [("apple", 3), ("banana", 2)]),
    (("--min-count", "2", "--t", "1_0"), [("apple", 3), ("banana", 2)]),
], ids=["N1", "N2", "leading-zero", "equals-zero", "last-three", "last-two",
        "equals-duplicate", "top-plus", "top-unicode", "top-underscore"])
def test_min_count_syntax(tmp_path, output_format, options, rows):
    path = tmp_path / "input.txt"
    path.write_text("apple apple apple banana banana cherry", encoding="utf-8")
    expected = ("".join(f"{count}\t{word}\n" for word, count in rows) if output_format == "text"
                else json.dumps([dict(word=word, count=count) for word, count in rows]) + "\n")
    result = run_cli(path, *options, "--f", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


def assert_min_count_no_read(options, code, diagnostic, monkeypatch, capsys):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert result.returncode == code
    if code == 0:
        assert result.stdout and result.stderr == ""
        assert result.stdout == run_cli("--help").stdout
    else:
        assert result.stdout == ""
        assert result.stderr.splitlines()[-1] == "wordfreq: error: " + diagnostic
        assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exited:
        main(list(options))
    assert exited.value.code == code
    read.assert_not_called()
    captured = capsys.readouterr()
    assert (captured.out, captured.err) == (result.stdout, result.stderr)


@pytest.mark.parametrize("options,diagnostic", [
    *((args, "argument --min-count: expected an ASCII integer")
      for value in ("abc", "1.5", "２", " 3 ", "1_0", "+2", "", "2\n")
      for args in (("--min-count", value), ("--min-count=" + value,))),
    *((args, "--min-count must be >= 1")
      for value in ("0", "-1", "-01", "-0")
      for args in (("--min-count", value), ("--min-count=" + value,))),
    *((args, "unrecognized arguments: " + " ".join(args))
      for flag in ("--min", "--min-c")
      for args in ((flag, "2"), (flag + "=2",))),
    (("--min-count",), "argument --min-count: expected one argument"),
    (("--min-count", "abc", "--min-count", "2"), "argument --min-count: expected an ASCII integer"),
    (("--min-count", "2", "--min-count", "0"), "--min-count must be >= 1"),
    (("--top", "0", "--min-count", "0"), "--top must be >= 1"),
    (("--min-count", "0", "--top", "0"), "--top must be >= 1"),
    (("--top", "0", "--min-count", "abc"), "argument --min-count: expected an ASCII integer"),
    (("--min-count", "abc", "--top", "0"), "argument --min-count: expected an ASCII integer"),
    (("--top", "0", "--min-count"), "argument --min-count: expected one argument"),
    (("--min-count", "--top", "0"), "argument --min-count: expected one argument"),
])
def test_min_count_usage_errors(tmp_path, monkeypatch, capsys, options, diagnostic):
    assert_min_count_no_read([str(tmp_path / "missing"), *options], 2, diagnostic, monkeypatch, capsys)


@pytest.mark.parametrize("options,code,diagnostic", [
    (("--help", "--min-count", "abc"), 0, None),
    (("--min-count", "abc", "--help"), 2, "argument --min-count: expected an ASCII integer"),
    (("--help", "--min-count"), 0, None),
    (("--min-count", "--help"), 2, "argument --min-count: expected one argument"),
])
def test_min_count_help_error_order(monkeypatch, capsys, options, code, diagnostic):
    assert_min_count_no_read(options, code, diagnostic, monkeypatch, capsys)


@pytest.mark.parametrize("minimum", ["1", "2"])
@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("invalid_utf8", [False, True], ids=["missing", "invalid-utf8"])
def test_min_count_input_errors(tmp_path, minimum, output_format, invalid_utf8):
    path = tmp_path / "input.txt"
    if invalid_utf8:
        path.write_bytes(b"hello\xff")
    baseline = run_cli(path, "--format", output_format)
    result = run_cli(path, "--min-count", minimum, "--format", output_format)
    assert (result.returncode, result.stdout) == (1, "")
    assert len(result.stderr.splitlines()) == 1
    assert str(path) in result.stderr and "Traceback" not in result.stderr
    assert result.stderr == baseline.stderr


def test_min_count_existing_grammar(tmp_path):
    from wordfreq.__main__ import build_parser

    args = build_parser().parse_args(["--", "--min"])
    assert args.filename == "--min" and args.min_count == 1
    path = tmp_path / "input.txt"
    path.write_text("b b b a a c", encoding="utf-8")
    result = run_cli(path, "--min-count", "2", "--t", "2", "--f", "json", "--so", "word", "--perc")
    assert (result.returncode, result.stdout, result.stderr) == (
        0, '[{"word": "a", "count": 2, "percent": "33.33"}, {"word": "b", "count": 3, "percent": "50.00"}]\n', "")


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("options,rows", [
    *((args, [("bb", 1), ("ccc", 1)])
      for value in ("2", "２", " 2", "2 ", "+2", "0_2", "02")
      for args in (("--min-length", value), ("--min-length=" + value,))),
    (("--min-length", "1"), [("a", 1), ("bb", 1), ("ccc", 1)]),
    (("--min-length=1",), [("a", 1), ("bb", 1), ("ccc", 1)]),
    *((args, [("ccc", 1)]) for args in (
        ("--min-length", "0", "--min-length", "3"),
        ("--min-length=0", "--min-length=3"),
        ("--min-length", "2", "--min-length", "3"),
        ("--min-length=2", "--min-length=3"),
    )),
])
def test_min_length_syntax(tmp_path, capsys, output_format, options, rows):
    from wordfreq.__main__ import main

    path = tmp_path / "input.txt"
    path.write_text("a bb ccc", encoding="utf-8")
    expected = ("".join(f"{count}\t{word}\n" for word, count in rows) if output_format == "text"
                else json.dumps([dict(word=word, count=count) for word, count in rows]) + "\n")
    argv = [str(path), *options, "--format", output_format]
    result = run_cli(*argv)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    with pytest.raises(SystemExit) as exited:
        main(argv)
    captured = capsys.readouterr()
    assert (exited.value.code, captured.out, captured.err) == (0, expected, "")


def assert_min_length_no_read(options, code, diagnostic, monkeypatch, capsys):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert result.returncode == code
    if code == 0:
        assert result.stdout and result.stderr == ""
        normal = run_cli("--help")
        assert (normal.returncode, normal.stderr) == (0, "")
        assert result.stdout == normal.stdout
    else:
        assert result.stdout == ""
        assert result.stderr.splitlines()[-1] == "wordfreq: error: " + diagnostic
        assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exited:
        main(list(options))
    assert exited.value.code == code
    read.assert_not_called()
    captured = capsys.readouterr()
    assert (captured.out, captured.err) == (result.stdout, result.stderr)


@pytest.mark.parametrize("options,diagnostic", [
    *((args, "--min-length must be >= 1")
      for value in ("0", "-1", "-0")
      for args in (("--min-length", value), ("--min-length=" + value,))),
    *((args, "argument --min-length: invalid int value: " + repr(value))
      for value in ("abc", "2.5", "2e0", "0x2", "")
      for args in (("--min-length", value), ("--min-length=" + value,))),
    (("--min-length",), "argument --min-length: expected one argument"),
    (("--min-length", "3", "--min-length", "0"), "--min-length must be >= 1"),
    (("--min-length=3", "--min-length=0"), "--min-length must be >= 1"),
    (("--min-length", "abc", "--min-length", "3"), "argument --min-length: invalid int value: 'abc'"),
    (("--min-length=abc", "--min-length=3"), "argument --min-length: invalid int value: 'abc'"),
    (("--min-length", "--min-length", "3"), "argument --min-length: expected one argument"),
])
def test_min_length_usage_errors(tmp_path, monkeypatch, capsys, options, diagnostic):
    assert_min_length_no_read([str(tmp_path / "missing"), *options], 2, diagnostic, monkeypatch, capsys)


@pytest.mark.parametrize("flag", sorted({
    name[:end] for name in ("--min-count", "--min-length") for end in range(3, len(name))
}))
@pytest.mark.parametrize("equals", [False, True], ids=["separate", "equals"])
def test_min_length_exact_option_names(tmp_path, monkeypatch, capsys, flag, equals):
    options = (flag + "=2",) if equals else (flag, "2")
    assert_min_length_no_read(
        [str(tmp_path / "missing"), *options], 2,
        "unrecognized arguments: " + " ".join(options), monkeypatch, capsys,
    )


@pytest.mark.parametrize("length_options", [("--min-length", "2"), ("--min-length=2",)])
@pytest.mark.parametrize("output_format,expected", [
    ("text", "2\taa\t33.33%\n"),
    ("json", '[{"word": "aa", "count": 2, "percent": "33.33"}]\n'),
])
def test_min_length_existing_grammar(tmp_path, length_options, output_format, expected):
    from wordfreq.__main__ import build_parser

    for filename in ("--min", "--min-length"):
        args = build_parser().parse_args(["--", filename])
        assert (args.filename, args.min_length, args.min_count) == (filename, 1, 1)
    path = tmp_path / "input.txt"
    path.write_text("b b b aa aa c", encoding="utf-8")
    result = run_cli(path, *length_options, "--min-count", "2", "--t", "2",
                     "--f", output_format, "--so", "word", "--perc")
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


@pytest.mark.parametrize("options,code,diagnostic", [
    (("--help", "--min-length", "abc"), 0, None),
    (("--min-length", "abc", "--help"), 2, "argument --min-length: invalid int value: 'abc'"),
    (("--help", "--min-length"), 0, None),
    (("--min-length", "--help"), 2, "argument --min-length: expected one argument"),
])
def test_min_length_help_error_order(monkeypatch, capsys, options, code, diagnostic):
    assert_min_length_no_read(options, code, diagnostic, monkeypatch, capsys)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("content,minimum,options,rows", [
    ("a bb ccc bb", 2, (), [("bb", 2), ("ccc", 1)]),
    ("ß s SS", 2, (), [("ss", 2)]),
    ("é e\u0301", 1, (), [("e", 1), ("é", 1)]),
    ("é e\u0301", 2, (), []),
    ("a a a bb bb ccc", 2, ("--top", "2"), [("bb", 2), ("ccc", 1)]),
    ("cc bb a", 2, ("--top", "1"), [("bb", 1)]),
], ids=["boundary", "casefold-growth", "no-nfc", "unicode-excluded", "filter-before-top", "ties"])
def test_min_length_outputs(tmp_path, output_format, content, minimum, options, rows):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    expected = ("".join(f"{count}\t{word}\n" for word, count in rows) if output_format == "text"
                else json.dumps([dict(word=word, count=count) for word, count in rows], ensure_ascii=True) + "\n")
    result = run_cli(path, "--min-length", minimum, "--format", output_format, *options)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        assert result.stdout.isascii() and result.stdout.count("\n") == 1
        assert all(type(item["count"]) is int and list(item) == ["word", "count"]
                   for item in json.loads(result.stdout))


class MinLengthGuardTests(unittest.TestCase):
    def test_min_length_tracer_guard(self):
        from contextlib import redirect_stdout, redirect_stderr
        from io import StringIO
        from unittest.mock import patch
        from wordfreq.__main__ import FileSource, main

        for options, diagnostic in (
            (["--min-length", "0"], "--min-length must be >= 1"),
            (["--min-length", "-1"], "--min-length must be >= 1"),
            (["--min-l", "2"], "unrecognized arguments: --min-l 2"),
        ):
            with self.subTest(options=options):
                result = run_cli("unused", *options)
                self.assertEqual((result.returncode, result.stdout), (2, ""))
                self.assertEqual(result.stderr.splitlines()[-1], "wordfreq: error: " + diagnostic)
                stdout, stderr = StringIO(), StringIO()
                with patch.object(FileSource, "read_text", side_effect=AssertionError("input must not be read")) as read, \
                     redirect_stdout(stdout), redirect_stderr(stderr), self.assertRaises(SystemExit) as exited:
                    main(["unused", *options])
                self.assertEqual(exited.exception.code, 2)
                read.assert_not_called()
                self.assertEqual((stdout.getvalue(), stderr.getvalue()), (result.stdout, result.stderr))


@pytest.mark.parametrize("output_format,expected", [
    ("text", "2\tbb\t40.00%\n"),
    ("json", '[{"word": "bb", "count": 2, "percent": "40.00"}]\n'),
])
def test_min_length_combined_tracer(tmp_path, output_format, expected):
    path = tmp_path / "input.txt"
    path.write_text("a a bb bb ccc", encoding="utf-8")
    result = run_cli(path, "--min-length", 2, "--min-count", 2,
                     "--top", 1, "--sort", "word", "--percent", "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")


def assert_min_length_rows(result, output_format, percent, rows):
    """Serialize fixed test data only; never call a product selector or formatter."""
    if output_format == "text":
        expected = "".join(f"{count}\t{word}" + (f"\t{share}%" if percent else "") + "\n"
                           for word, count, share in rows)
    else:
        expected = json.dumps([
            dict(word=word, count=count, **({"percent": share} if percent else {}))
            for word, count, share in rows
        ], ensure_ascii=True) + "\n"
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        assert result.stdout.isascii() and result.stdout.count("\n") == 1
        for item in json.loads(result.stdout):
            assert list(item) == (["word", "count", "percent"] if percent else ["word", "count"])
            assert type(item["count"]) is int
            if percent:
                assert type(item["percent"]) is str and "%" not in item["percent"]


@pytest.mark.parametrize("minimum_length", [None, 1])
@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
@pytest.mark.parametrize("minimum_count", [None, 1, 2, 3])
@pytest.mark.parametrize("top", [None, 1, 2, 20])
def test_min_length_default_compatibility(tmp_path, minimum_length, output_format, percent, sort, minimum_count, top):
    path = tmp_path / "input.txt"
    path.write_text("a a a a zebra zebra zebra beta beta cc cc d", encoding="utf-8")
    # Candidate tables are independent, fixed frequency/percentage oracles.
    candidates = {
        None: [("a", 4, "33.33"), ("zebra", 3, "25.00"), ("beta", 2, "16.67"), ("cc", 2, "16.67"), ("d", 1, "8.33")],
        1: [("a", 4, "33.33"), ("zebra", 3, "25.00"), ("beta", 2, "16.67"), ("cc", 2, "16.67"), ("d", 1, "8.33")],
        2: [("a", 4, "33.33"), ("zebra", 3, "25.00"), ("beta", 2, "16.67"), ("cc", 2, "16.67")],
        3: [("a", 4, "33.33"), ("zebra", 3, "25.00")],
    }
    rows = candidates[minimum_count][:10 if top is None else top]
    if sort == "word":
        rows = sorted(rows, key=lambda row: row[0])
    options = []
    for flag, value in (("--min-length", minimum_length), ("--min-count", minimum_count),
                        ("--sort", sort), ("--top", top)):
        if value is not None:
            options.extend((flag, value))
    if percent:
        options.append("--percent")
    assert_min_length_rows(run_cli(path, "--format", output_format, *options), output_format, percent, rows)


@pytest.mark.parametrize("minimum_length", [None, 1])
@pytest.mark.parametrize("output_format", ["text", "json"])
def test_min_length_default_compatibility_canonical(tmp_path, minimum_length, output_format):
    path = tmp_path / "input.txt"
    path.write_text("A a bb", encoding="utf-8")
    options = () if minimum_length is None else ("--min-length", minimum_length)
    assert_min_length_rows(run_cli(path, "--format", output_format, *options),
                           output_format, False, [("a", 2, "66.67"), ("bb", 1, "33.33")])


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
@pytest.mark.parametrize("minimum_count", [None, 1, 2, 3])
@pytest.mark.parametrize("top", [None, 1, 2, 20])
def test_min_length_combination_matrix(tmp_path, output_format, percent, sort, minimum_count, top):
    path = tmp_path / "input.txt"
    path.write_text("a a a a zebra zebra zebra beta beta cc cc d", encoding="utf-8")
    candidates = {
        None: [("zebra", 3, "25.00"), ("beta", 2, "16.67"), ("cc", 2, "16.67")],
        1: [("zebra", 3, "25.00"), ("beta", 2, "16.67"), ("cc", 2, "16.67")],
        2: [("zebra", 3, "25.00"), ("beta", 2, "16.67"), ("cc", 2, "16.67")],
        3: [("zebra", 3, "25.00")],
    }
    rows = candidates[minimum_count][:10 if top is None else top]
    if sort == "word":
        rows = sorted(rows, key=lambda row: row[0])
    options = ["--min-length", 2]
    for flag, value in (("--min-count", minimum_count), ("--sort", sort), ("--top", top)):
        if value is not None:
            options.extend((flag, value))
    if percent:
        options.append("--percent")
    assert_min_length_rows(run_cli(path, "--format", output_format, *options), output_format, percent, rows)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("count,short_count,share", [(1, 31, "3.13"), (201, 19799, "1.01")])
def test_min_length_percent_half_up(tmp_path, output_format, count, short_count, share):
    path = tmp_path / "input.txt"
    path.write_text("bb " * count + "a " * short_count, encoding="utf-8")
    result = run_cli(path, "--min-length", 2, "--min-count", 1, "--percent", "--format", output_format)
    assert_min_length_rows(result, output_format, True, [("bb", count, share)])


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
@pytest.mark.parametrize("minimum_count", [None, 1, 2])
@pytest.mark.parametrize("content,minimum_length,rows", [
    ("", 2, []), ("!!!", 2, []), ("a a", 2, []),
    ("bb BB", 2, [("bb", 2, "100.00")]),
    ("bb", 2, [("bb", 1, "100.00")]), ("bb", 3, []),
], ids=["empty", "punctuation", "short", "single-casefold", "single-once", "longer-bound"])
def test_min_length_empty_single(tmp_path, output_format, percent, sort, minimum_count, content, minimum_length, rows):
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    if content == "bb" and minimum_count == 2:
        rows = []
    options = ["--min-length", minimum_length]
    if minimum_count is not None:
        options.extend(("--min-count", minimum_count))
    if sort is not None:
        options.extend(("--sort", sort))
    if percent:
        options.append("--percent")
    assert_min_length_rows(run_cli(path, "--format", output_format, *options), output_format, percent, rows)


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("sort", [None, "count", "word"])
@pytest.mark.parametrize("top,words", [
    (None, ["aa", "bb", "cc", "dd", "ee", "ff", "gg", "hh", "ii", "jj"]),
    (20, ["aa", "bb", "cc", "dd", "ee", "ff", "gg", "hh", "ii", "jj", "kk", "ll"]),
    (1, ["aa"]),
])
def test_min_length_default_ten(tmp_path, output_format, sort, top, words):
    path = tmp_path / "input.txt"
    path.write_text("a a a ll kk jj ii hh gg ff ee dd cc bb aa", encoding="utf-8")
    options = ["--min-length", 2]
    if sort is not None:
        options.extend(("--sort", sort))
    if top is not None:
        options.extend(("--top", top))
    assert_min_length_rows(run_cli(path, "--format", output_format, *options),
                           output_format, False, [(word, 1, "6.67") for word in words])


@pytest.mark.parametrize("minimum_length", [1, 2])
@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
@pytest.mark.parametrize("minimum_count", [None, 2])
@pytest.mark.parametrize("failure", ["missing", "invalid-utf8", "directory"])
def test_min_length_input_errors(tmp_path, minimum_length, output_format, percent, sort, minimum_count, failure):
    path = tmp_path / "input"
    if failure == "invalid-utf8":
        path.write_bytes(b"hello\xff")
    elif failure == "directory":
        path.mkdir()
    options = ["--format", output_format]
    if sort is not None:
        options.extend(("--sort", sort))
    if minimum_count is not None:
        options.extend(("--min-count", minimum_count))
    if percent:
        options.append("--percent")
    baseline = run_cli(path, *options)
    result = run_cli(path, *options, "--min-length", minimum_length)
    for observed in (baseline, result):
        assert (observed.returncode, observed.stdout) == (1, "")
        assert len(observed.stderr.splitlines()) == 1
        assert str(path) in observed.stderr and "Traceback" not in observed.stderr
    assert result.stderr == baseline.stderr


@pytest.mark.parametrize("output_format", ["text", "json"])
def test_min_length_full_pipeline(tmp_path, monkeypatch, capsys, output_format):
    from collections import Counter
    import builtins
    import wordfreq.__main__ as cli

    calls, values = [], {}
    count_real, total_real = cli.count_words, cli.total_words
    normalize_real, exclude_real = cli.normalize_exclusions, cli.exclude_counts
    min_count_real, length_real, top_real = cli.filter_min_count, cli.filter_by_length, cli.top_words
    formatter_name = "format_json" if output_format == "json" else "format_text"
    formatter_real = getattr(cli, formatter_name)
    full = Counter({"a": 4, "zebra": 3, "beta": 2, "cc": 2, "d": 1})
    by_count = Counter({"a": 4, "zebra": 3, "beta": 2, "cc": 2})
    by_length = Counter({"zebra": 3, "beta": 2})

    def normalize(raw):
        calls.append("normalize")
        assert raw == []
        values["excluded"] = normalize_real(raw)
        assert values["excluded"] == frozenset()
        return values["excluded"]

    def count(tokens):
        calls.append("count")
        values["full"] = count_real(tokens)
        assert values["full"] == full
        return values["full"]

    def exclude(counts, excluded):
        calls.append("exclude")
        assert counts is values["full"] and counts == full
        assert excluded is values["excluded"]
        values["remaining"] = exclude_real(counts, excluded)
        assert type(values["remaining"]) is Counter
        assert values["remaining"] is not counts and values["remaining"] == full
        assert counts == full
        return values["remaining"]

    def total(counts):
        calls.append("total")
        assert calls == ["normalize", "count", "exclude", "total"]
        assert counts is values["remaining"] and counts == full
        result = total_real(counts)
        assert result == 12
        return result

    def select_count(counts, minimum):
        calls.append("min-count")
        assert counts is values["remaining"] and minimum == 2
        values["by-count"] = min_count_real(counts, minimum)
        assert type(values["by-count"]) is Counter
        assert values["by-count"] is not counts and values["by-count"] == by_count
        assert counts == full
        return values["by-count"]

    def select_length(counts, minimum):
        calls.append("min-length")
        assert counts is values["by-maximum"] and minimum == 3
        values["by-length"] = length_real(counts, minimum)
        assert type(values["by-length"]) is Counter
        assert values["by-length"] is not counts and values["by-length"] == by_length
        assert counts == by_count and values["full"] == full
        return values["by-length"]

    def top(counts, limit):
        calls.append("top")
        assert calls == ["normalize", "count", "exclude", "total", "min-count", "max-count", "min-length", "max-length", "top"]
        assert counts is values["by-max-length"] and limit == 2
        values["top"] = top_real(counts, limit)
        assert values["top"] == [("zebra", 3), ("beta", 2)]
        return values["top"]

    def display_sort(pairs, *, key):
        calls.append("sort")
        assert pairs is values["top"]
        values["display"] = builtins.sorted(pairs, key=key)
        assert values["display"] == [("beta", 2), ("zebra", 3)]
        assert values["display"] is not pairs
        return values["display"]

    def formatter(pairs, *, total_count):
        calls.append("formatter")
        assert pairs is values["display"] and total_count == 12
        return formatter_real(pairs, total_count=total_count)

    maximum_real = cli.filter_max_count

    def select_maximum(counts, maximum):
        calls.append("max-count")
        assert counts is values["by-count"] and maximum is None
        values["by-maximum"] = maximum_real(counts, maximum)
        assert type(values["by-maximum"]) is Counter
        assert values["by-maximum"] is not counts and values["by-maximum"] == by_count
        assert counts == by_count and values["full"] == full
        return values["by-maximum"]

    max_length_real = cli.filter_max_length

    def select_max_length(counts, maximum):
        calls.append("max-length")
        assert counts is values["by-length"] and maximum is None
        values["by-max-length"] = max_length_real(counts, maximum)
        assert type(values["by-max-length"]) is Counter
        assert values["by-max-length"] is not counts and values["by-max-length"] == by_length
        assert counts == by_length and values["full"] == full
        return values["by-max-length"]

    for name, function in (("normalize_exclusions", normalize), ("exclude_counts", exclude),
                           ("count_words", count), ("total_words", total),
                           ("filter_min_count", select_count), ("filter_by_length", select_length),
                           ("filter_max_count", select_maximum),
                           ("filter_max_length", select_max_length),
                           ("top_words", top), (formatter_name, formatter)):
        monkeypatch.setattr(cli, name, function)
    monkeypatch.setattr(cli, "sorted", display_sort, raising=False)
    path = tmp_path / "input.txt"
    path.write_text("a a a a zebra zebra zebra beta beta cc cc d", encoding="utf-8")
    with pytest.raises(SystemExit) as exited:
        cli.main([str(path), "--min-count", "2", "--min-length", "3", "--top", "2",
                  "--sort", "word", "--percent", "--format", output_format])
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert_min_length_rows(subprocess.CompletedProcess([], exited.value.code, captured.out, captured.err),
                           output_format, True, [("beta", 2, "16.67"), ("zebra", 3, "25.00")])
    assert calls == ["normalize", "count", "exclude", "total", "min-count", "max-count", "min-length", "max-length", "top", "sort", "formatter"]
    assert values["full"] == full and values["by-count"] == by_count and values["by-length"] == by_length
    assert values["by-max-length"] == by_length
    assert values["top"] == [("zebra", 3), ("beta", 2)]


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("percent", [False, True])
@pytest.mark.parametrize("sort", [None, "count", "word"])
def test_min_length_leaves_input_and_git_worktree_unchanged(tmp_path, output_format, percent, sort):
    repo = tmp_path / "repo"
    repo.mkdir()
    shutil.copytree(ROOT / "wordfreq", repo / "wordfreq",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    if (ROOT / ".gitignore").exists():
        shutil.copy2(ROOT / ".gitignore", repo / ".gitignore")
    subprocess.run(["git", "init", "--quiet", str(repo)], check=True)
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    inputs = tmp_path / "inputs"
    inputs.mkdir()
    path = inputs / "input.txt"
    content = b"a a a a zebra zebra zebra beta beta cc cc d"
    path.write_bytes(content)
    env = os.environ.copy()
    env.pop("PYTHONDONTWRITEBYTECODE", None)
    before = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"],
                            cwd=repo, capture_output=True, check=True).stdout
    options = (() if sort is None else ("--sort", sort)) + (("--percent",) if percent else ())
    result = subprocess.run(
        [sys.executable, "-m", "wordfreq", str(path), "--min-length", "2", "--min-count", "2",
         "--top", "2", "--format", output_format, *options],
        cwd=repo, env=env, capture_output=True, text=True, timeout=10,
    )
    after = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"],
                           cwd=repo, capture_output=True, check=True).stdout
    rows = ([("beta", 2, "16.67"), ("zebra", 3, "25.00")] if sort == "word"
            else [("zebra", 3, "25.00"), ("beta", 2, "16.67")])
    assert_min_length_rows(result, output_format, percent, rows)
    assert path.read_bytes() == content and list(inputs.iterdir()) == [path]
    assert after == before


class MinCountValidationContractTests(unittest.TestCase):
    def test_min_count_validation_contract(self):
        from contextlib import redirect_stdout, redirect_stderr
        from io import StringIO
        from unittest.mock import patch
        from wordfreq.__main__ import FileSource, main

        for options, diagnostic in (
            (["--min-count", "２"], "argument --min-count: expected an ASCII integer"),
            (["--top", "0", "--min-count", "0"], "--top must be >= 1"),
            (["--min-count", "0"], "--min-count must be >= 1"),
        ):
            with self.subTest(options=options):
                stdout, stderr = StringIO(), StringIO()
                with patch.object(FileSource, "read_text", side_effect=AssertionError("input must not be read")) as read, \
                     redirect_stdout(stdout), redirect_stderr(stderr), self.assertRaises(SystemExit) as exited:
                    main(["unused", *options])
                self.assertEqual(exited.exception.code, 2)
                read.assert_not_called()
                self.assertEqual(stdout.getvalue(), "")
                self.assertEqual(stderr.getvalue().splitlines()[-1], "wordfreq: error: " + diagnostic)
