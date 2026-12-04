"""Pure text and JSON output contracts."""
import importlib
import importlib.util
import json

import pytest


@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("count,total,percent", [
    (1, 32, "3.13"), (201, 20000, "1.01"), (1, 3, "33.33"),
    (2, 3, "66.67"), (2, 2, "100.00"), (2, 4, "50.00"),
    (10**100, 3 * 10**100, "33.33"),
], ids=["half32", "half20000", "third", "two-thirds", "whole", "half", "huge"])
def test_percent_rounding_boundaries(output_format, count, total, percent):
    formatters = importlib.import_module("wordfreq.formatters")
    pairs = [("a", count)]
    original = pairs.copy()
    output = getattr(formatters, "format_" + output_format)(pairs, total_count=total)
    if output_format == "text":
        assert output == f"{count}\ta\t{percent}%\n"
    else:
        assert output == f'[{{"word": "a", "count": {count}, "percent": "{percent}"}}]\n'
        item = json.loads(output)[0]
        assert type(item["count"]) is int
        assert type(item["percent"]) is str
    assert pairs == original


@pytest.mark.parametrize("output_format,expected", [
    ("text", "1\ta\t33.33%\n1\tb\t33.33%\n1\tc\t33.33%\n"),
    ("json", '[{"word": "a", "count": 1, "percent": "33.33"}, {"word": "b", "count": 1, "percent": "33.33"}, {"word": "c", "count": 1, "percent": "33.33"}]\n'),
])
def test_percent_no_sum_adjustment(output_format, expected):
    formatters = importlib.import_module("wordfreq.formatters")
    pairs = [("a", 1), ("b", 1), ("c", 1)]
    original = pairs.copy()
    assert getattr(formatters, "format_" + output_format)(pairs, total_count=3) == expected
    assert pairs == original


@pytest.mark.parametrize("output_format,legacy,with_percent", [
    ("text", '1\tz\n2\t日本語"\\\n\n', '1\tz\t33.33%\n2\t日本語"\\\n\t66.67%\n'),
    ("json",
     r'[{"word": "z", "count": 1}, {"word": "\u65e5\u672c\u8a9e\"\\\n", "count": 2}]' + "\n",
     r'[{"word": "z", "count": 1, "percent": "33.33"}, {"word": "\u65e5\u672c\u8a9e\"\\\n", "count": 2, "percent": "66.67"}]' + "\n"),
], ids=["text", "json"])
def test_percent_formatters_contract(output_format, legacy, with_percent):
    formatters = importlib.import_module("wordfreq.formatters")
    formatter = getattr(formatters, "format_" + output_format)
    word = '日本語"\\\n'
    pairs = [("z", 1), (word, 2)]  # Deliberately not frequency-sorted.
    original = pairs.copy()
    assert formatter(pairs) == legacy
    assert pairs == original
    assert formatter(pairs, total_count=None) == legacy
    assert pairs == original
    output = formatter(pairs, total_count=3)
    assert output == with_percent
    assert pairs == original
    if output_format == "json":
        items = json.loads(output)
        assert [(item["word"], item["count"]) for item in items] == original
        assert all(list(item) == ["word", "count", "percent"] for item in items)
        assert all(type(item["count"]) is int and type(item["percent"]) is str for item in items)
        assert output.isascii()
        assert output.count("\n") == 1


@pytest.mark.parametrize("output_format,legacy", [
    ("text", "1\tz\n2\ta\n"),
    ("json", '[{"word": "z", "count": 1}, {"word": "a", "count": 2}]\n'),
], ids=["text", "json"])
def test_percent_empty_and_legacy(monkeypatch, output_format, legacy):
    from unittest.mock import Mock
    from wordfreq import formatters

    formatter = getattr(formatters, "format_" + output_format)
    pairs = [("z", 1), ("a", 2)]
    original = pairs.copy()
    helper = Mock(side_effect=AssertionError("percentage calculation is forbidden"))
    monkeypatch.setattr(formatters, "_format_percent", helper)
    assert formatter(pairs) == legacy
    assert formatter(pairs, total_count=None) == legacy
    assert pairs == original
    empty = []
    for options in ({}, {"total_count": None}, {"total_count": 0}):
        assert formatter(empty, **options) == ("" if output_format == "text" else "[]\n")
        assert empty == []
    helper.assert_not_called()


@pytest.mark.parametrize("output_format,legacy,expected", [
    ("text", "1\t日本語\n2\tstrasse\n", "1\t日本語\t33.33%\n2\tstrasse\t66.67%\n"),
    ("json",
     r'[{"word": "\u65e5\u672c\u8a9e", "count": 1}, {"word": "strasse", "count": 2}]' + "\n",
     r'[{"word": "\u65e5\u672c\u8a9e", "count": 1, "percent": "33.33"}, {"word": "strasse", "count": 2, "percent": "66.67"}]' + "\n"),
], ids=["text", "json"])
def test_percent_unicode_and_pairs(output_format, legacy, expected):
    from wordfreq import formatters

    formatter = getattr(formatters, "format_" + output_format)
    pairs = [("日本語", 1), ("strasse", 2)]  # Preserve deliberate non-ranking order.
    original = pairs.copy()
    assert formatter(pairs) == legacy
    assert formatter(pairs, total_count=None) == legacy
    output = formatter(pairs, total_count=3)
    assert output == expected
    assert pairs == original
    if output_format == "json":
        assert output.isascii() and output.count("\n") == 1
        items = json.loads(output)
        assert [(item["word"], item["count"]) for item in items] == original
        assert all(type(item["count"]) is int and type(item["percent"]) is str for item in items)
        assert all("%" not in item["percent"] for item in items)


def test_format_text_count_tab_word_lines():
    assert importlib.util.find_spec("wordfreq.formatters") is not None, "formatting module is required"
    from wordfreq.formatters import format_text

    pairs = [("hello", 3), ("world", 1)]
    assert format_text(pairs) == "3\thello\n1\tworld\n"
    assert pairs == [("hello", 3), ("world", 1)]
    assert format_text([]) == ""
    assert format_text([("日本語", 1)]) == "1\t日本語\n"


def test_format_json_preserves_order_and_integer_counts():
    formatters = importlib.import_module("wordfreq.formatters")
    assert callable(getattr(formatters, "format_json", None)), "format_json is required"
    pairs = [("hello", 10**100), ("world", 1)]
    output = formatters.format_json(pairs)
    assert json.loads(output) == [
        {"word": "hello", "count": 10**100}, {"word": "world", "count": 1}
    ]
    assert output.endswith("\n")
    assert output.count("\n") == 1
    assert pairs == [("hello", 10**100), ("world", 1)]


def test_format_json_empty_array_has_one_newline():
    from wordfreq.formatters import format_json

    assert format_json([]) == "[]\n"
    assert json.loads(format_json([])) == []


def test_format_json_escapes_unicode_and_round_trips():
    from wordfreq.formatters import format_json

    word = '日本語"\\\n'
    output = format_json([(word, 3)])
    assert "\\u65e5" in output
    assert output.isascii()
    assert output.count("\n") == 1
    assert json.loads(output) == [{"word": word, "count": 3}]
