"""Standalone frequency aggregation contracts; no input source involved."""
from collections import Counter
import importlib
import importlib.util
import unittest
from collections.abc import Callable
from typing import cast


def test_max_length_contract():
    aggregator = importlib.import_module("wordfreq.aggregator")
    function = getattr(aggregator, "filter_max_length", None)
    assert callable(function), "filter_max_length must provide nonmutating inclusive selection"
    huge = 10**100
    for values, maximum, expected in (
        ({"a": 1, "bb": 2, "ccc": 1}, 2, {"a": 1, "bb": 2}),
        ({"ss": 2, "s": 1}, 1, {"s": 1}),
        ({"e": 1, "é": 1}, 1, {"e": 1, "é": 1}),
        ({"a": huge, "bb": 2, "ccc": 1}, 2, {"a": huge, "bb": 2}),
        ({"longword": huge, "a": 1}, None, {"longword": huge, "a": 1}),
        ({"longword": huge, "a": 1}, huge, {"longword": huge, "a": 1}),
        ({}, None, {}), ({}, 2, {}), ({"bb": 3}, 1, {}),
    ):
        counts = Counter(values)
        original = counts.copy()
        result = function(counts, maximum)
        assert type(result) is Counter and result is not counts
        assert dict(result) == expected
        assert all(type(count) is int for count in result.values())
        assert dict(counts) == dict(original)
        result["independent"] += 1
        assert dict(counts) == dict(original)


def test_max_count_contract():
    aggregator = importlib.import_module("wordfreq.aggregator")
    function = getattr(aggregator, "filter_max_count", None)
    assert callable(function), "filter_max_count must provide nonmutating inclusive selection"
    huge = 10**100
    for values, maximum, expected in (
        ({"apple": 3, "banana": 2, "cherry": 1}, 2, {"banana": 2, "cherry": 1}),
        ({"apple": 2, "banana": 1}, 1, {"banana": 1}),
        ({"ss": 2, "s": 1, "é": 1, "e": 1}, 2, {"ss": 2, "s": 1, "é": 1, "e": 1}),
        ({"below": huge - 1, "equal": huge, "above": huge + 1}, huge,
         {"below": huge - 1, "equal": huge}),
        ({"a": huge + 1, "b": 1}, None, {"a": huge + 1, "b": 1}),
        ({}, None, {}), ({}, 2, {}), ({"a": 3}, 2, {}),
    ):
        counts = Counter(values)
        original = counts.copy()
        result = function(counts, maximum)
        assert type(result) is Counter and result is not counts
        assert dict(result) == expected
        assert all(type(count) is int for count in result.values())
        assert dict(counts) == dict(original)
        result["independent"] += 1
        assert dict(counts) == dict(original)


class MinLengthContractTests(unittest.TestCase):
    def test_filter_by_length_contract(self):
        aggregator = importlib.import_module("wordfreq.aggregator")
        function = getattr(aggregator, "filter_by_length", None)
        self.assertTrue(callable(function), "filter_by_length must provide nonmutating selection")
        function = cast(Callable[[Counter[str], int], Counter[str]], function)
        counts = Counter({"a": 7, "bb": 2, "ccc": 1})
        original = counts.copy()
        result = function(counts, 2)
        self.assertIsInstance(result, Counter)
        self.assertIsNot(result, counts)
        self.assertEqual(result, Counter({"bb": 2, "ccc": 1}))
        self.assertEqual(counts, original)


def test_filter_by_length_boundaries():
    from wordfreq.aggregator import filter_by_length

    huge = 10**100
    for values, minimum, expected in (
        ({"a": 7, "bb": 2, "ccc": 1}, 2, {"bb": 2, "ccc": 1}),
        ({}, 2, {}),
        ({"a": 7, "bb": 2}, 1, {"a": 7, "bb": 2}),
        ({"a": 7, "bb": 2}, 3, {}),
        ({"ss": 2, "s": 1}, 2, {"ss": 2}),
        ({"e": 1, "é": 1}, 1, {"e": 1, "é": 1}),
        ({"e": 1, "é": 1}, 2, {}),
        ({"a": huge + 1, "bb": huge, "ccc": 1}, 2, {"bb": huge, "ccc": 1}),
    ):
        counts = Counter(values)
        original = counts.copy()
        result = filter_by_length(counts, minimum)
        assert isinstance(result, Counter)
        assert result is not counts
        assert dict(result) == expected
        assert all(type(count) is int for count in result.values())
        assert dict(counts) == dict(original)


class MinCountContractTests(unittest.TestCase):
    def test_filter_min_count_contract(self):
        aggregator = importlib.import_module("wordfreq.aggregator")
        function = getattr(aggregator, "filter_min_count", None)
        self.assertTrue(callable(function), "filter_min_count must provide nonmutating selection")
        function = cast(Callable[[Counter[str], int], Counter[str]], function)
        counts = Counter({"apple": 3, "banana": 2, "cherry": 1})
        original = counts.copy()
        result = function(counts, 2)
        self.assertIsInstance(result, Counter)
        self.assertIsNot(result, counts)
        self.assertEqual(result, Counter({"apple": 3, "banana": 2}))
        self.assertEqual(counts, original)
        huge = 10**100
        for values, minimum, expected in (
            ({}, 1, {}),
            ({"a": 1, "b": 2}, 1, {"a": 1, "b": 2}),
            ({"a": 1, "b": 2}, 3, {}),
            ({"below": huge - 1, "equal": huge, "above": huge + 1}, huge,
             {"equal": huge, "above": huge + 1}),
        ):
            with self.subTest(values=values, minimum=minimum):
                counts = Counter(values)
                original = counts.copy()
                result = function(counts, minimum)
                self.assertIsInstance(result, Counter)
                self.assertIsNot(result, counts)
                self.assertEqual(dict(result), expected)
                self.assertTrue(all(type(count) is int for count in result.values()))
                self.assertEqual(dict(counts), dict(original))


def test_total_words_nonmutating_full_count():
    from wordfreq.aggregator import top_words, total_words

    counts = Counter({"apple": 2, "banana": 1, "cherry": 1})
    original = counts.copy()
    assert total_words(counts) == 4
    for n, expected in [(1, [("apple", 2)]), (3, [("apple", 2), ("banana", 1), ("cherry", 1)])]:
        assert top_words(counts, n) == expected
        assert total_words(counts) == 4
        assert counts == original


def test_total_words_empty_and_large():
    from wordfreq.aggregator import total_words

    assert total_words(Counter()) == 0
    counts = Counter({"a": 10**100, "b": 2 * 10**100})
    original = counts.copy()
    assert total_words(counts) == 3 * 10**100
    assert counts == original


def test_count_words_counts_an_iterator():
    assert importlib.util.find_spec("wordfreq.aggregator") is not None, "aggregation module is required"
    from wordfreq.aggregator import count_words

    result = count_words(iter(["hello", "world", "hello"]))
    assert isinstance(result, Counter)
    assert result == Counter({"hello": 2, "world": 1})
    assert count_words(iter([])) == Counter()


def test_top_words_sorts_frequency_then_word():
    aggregator = importlib.import_module("wordfreq.aggregator")
    assert callable(getattr(aggregator, "top_words", None)), "top_words is required"
    counts = Counter({"zoo": 5, "rare": 1, "middle": 3, "apple": 5})
    original = counts.copy()
    assert aggregator.top_words(counts, 3) == [("apple", 5), ("zoo", 5), ("middle", 3)]
    assert counts == original


def test_top_words_handles_result_limits_and_empty_input():
    from wordfreq.aggregator import top_words

    counts = Counter({"zoo": 5, "apple": 5})
    assert top_words(counts, 10) == [("apple", 5), ("zoo", 5)]
    assert top_words(counts, 2) == [("apple", 5), ("zoo", 5)]
    assert top_words(counts, 1) == [("apple", 5)]
    assert top_words(Counter(), 10) == []


def test_top_words_preserves_large_integer_counts():
    from wordfreq.aggregator import top_words

    huge = 10**100
    assert top_words(Counter({"zoo": huge, "apple": huge + 1}), 2) == [
        ("apple", huge + 1), ("zoo", huge)
    ]
