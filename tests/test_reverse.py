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
