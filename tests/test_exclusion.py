"""Pure exclusion contracts: whole-value normalization and fresh counters."""
from collections import Counter

import pytest

import wordfreq.aggregator as aggregator
import wordfreq.tokenizer as tokenizer


def test_normalize_exclusions_contract():
    normalize = getattr(tokenizer, "normalize_exclusions", None)
    assert callable(normalize), "normalize_exclusions must normalize whole exclusion values"
    values = ["APPLE", "apple", "banana"]
    result = normalize(values)
    assert type(result) is frozenset
    assert result == frozenset({"apple", "banana"})
    assert values == ["APPLE", "apple", "banana"]


def test_exclude_counts_contract():
    exclude = getattr(aggregator, "exclude_counts", None)
    assert callable(exclude), "exclude_counts must select into a new Counter"
    counts = Counter({"a": 3, "b": 2, "c": 2, "d": 1})
    original = counts.copy()
    for excluded, expected in (
        (frozenset({"a"}), {"b": 2, "c": 2, "d": 1}),
        (frozenset(), dict(original)),
    ):
        result = exclude(counts, excluded)
        assert type(result) is Counter
        assert result is not counts
        assert dict(result) == expected
        assert dict(counts) == dict(original)


@pytest.mark.parametrize("values,normalized", [
    ([], frozenset()),
    (["The", "the", "absent"], frozenset({"the", "absent"})),
    (["Straße", "STRASSE"], frozenset({"strasse"})),
    (["don't", "apple pear", "", " apple "], frozenset({"don't", "apple pear", "", " apple "})),
    (["cafe\u0301", "café"], frozenset({"cafe\u0301", "café"})),
    (["a", "a.*", "app"], frozenset({"a", "a.*", "app"})),
], ids=["empty", "duplicates", "casefold", "whole-values", "no-nfc", "literal"])
@pytest.mark.parametrize("as_generator", [False, True], ids=["list", "generator"])
def test_exclusion_core_boundaries(values, normalized, as_generator):
    original_values = values.copy()
    source = (value for value in values) if as_generator else values
    excluded = tokenizer.normalize_exclusions(source)
    assert type(excluded) is frozenset
    assert excluded == normalized
    assert values == original_values
    if as_generator:
        assert list(source) == []
    # Include normalized Unicode, exact-match near misses and a huge integer.
    original = {"the": 2, "strasse": 3, "cafe": 1, "café": 4,
                "apple": 10**100 + 1, "pear": 7, "a": 5}
    counts = Counter(original)
    expected = {word: count for word, count in original.items() if word not in normalized}
    result = aggregator.exclude_counts(counts, excluded)
    assert type(result) is Counter and result is not counts
    assert dict(result) == expected
    assert all(type(count) is int for count in result.values())
    assert dict(counts) == original
    # Empty, no-match, no-exclusion and all-excluded Counter boundaries.
    for source_counts, removal, fixed_expected in (
        ({}, frozenset(), {}),
        ({"apple": 10**100 + 1}, frozenset({"absent"}), {"apple": 10**100 + 1}),
        ({"apple": 2}, frozenset(), {"apple": 2}),
        ({"apple": 2}, frozenset({"apple"}), {}),
    ):
        source_counter = Counter(source_counts)
        selected = aggregator.exclude_counts(source_counter, removal)
        assert type(selected) is Counter and selected is not source_counter
        assert dict(selected) == fixed_expected
        assert dict(source_counter) == source_counts
