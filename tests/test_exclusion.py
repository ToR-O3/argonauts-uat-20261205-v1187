"""Pure exclusion contracts: whole-value normalization and fresh counters."""
from collections import Counter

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
