"""Pure frequency counting, independent of input and output."""
from collections import Counter
from collections.abc import Iterable


def count_words(tokens: Iterable[str]) -> Counter[str]:
    """Count a token iterable without acquiring text."""
    return Counter(tokens)


def exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str]:
    """Copy nonexcluded normalized keys and their counts without mutation."""
    return Counter({word: count for word, count in counts.items() if word not in excluded})


def total_words(counts: Counter[str]) -> int:
    """Return the full count sum without modifying counts."""
    return sum(counts.values())


def filter_min_count(counts: Counter[str], minimum: int) -> Counter[str]:
    """Select counts at least the validated minimum without changing the input."""
    return Counter({word: count for word, count in counts.items() if count >= minimum})


def filter_max_count(counts: Counter[str], maximum: int | None) -> Counter[str]:
    """Copy counts at most the validated maximum, or all counts for None."""
    return Counter({word: count for word, count in counts.items()
                    if maximum is None or count <= maximum})


def filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]:
    """Select normalized keys at least the validated length without mutation."""
    return Counter({word: count for word, count in counts.items() if len(word) >= min_length})


def filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]:
    """Copy normalized keys at most the validated length, or all for None."""
    return Counter({word: count for word, count in counts.items()
                    if maximum is None or len(word) <= maximum})


def top_words(counts: Counter[str], n: int) -> list[tuple[str, int]]:
    """Return up to n pairs by descending count, then ascending word."""
    return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]
