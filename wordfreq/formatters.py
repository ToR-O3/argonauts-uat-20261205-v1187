"""Pure output formatting; callers own writing and exit decisions."""
import json


def _format_percent(count: int, total_count: int) -> str:
    """Format an exact percentage rounded half-up to two decimal places."""
    q, r = divmod(count * 10000, total_count)
    if 2 * r >= total_count:
        q += 1
    return f"{q // 100}.{q % 100:02d}"


def format_text(pairs: list[tuple[str, int]], *, total_count: int | None = None) -> str:
    """Format count-first tab-separated lines, or nothing for no pairs."""
    if total_count is None:
        return "".join(f"{count}\t{word}\n" for word, count in pairs)
    return "".join(
        f"{count}\t{word}\t{_format_percent(count, total_count)}%\n"
        for word, count in pairs
    )


def format_json(pairs: list[tuple[str, int]], *, total_count: int | None = None) -> str:
    """Format ordered word/count objects as one ASCII-safe JSON line."""
    items = [{"word": word, "count": count} for word, count in pairs]
    if total_count is not None:
        for item in items:
            item["percent"] = _format_percent(item["count"], total_count)
    return json.dumps(items, ensure_ascii=True) + "\n"
