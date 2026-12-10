"""Command-line argument parsing and component composition."""
import argparse
import re
import sys
import textwrap

from .aggregator import count_words, exclude_counts, filter_by_length, filter_max_count, filter_max_length, filter_min_count, top_words, total_words
from .formatters import format_json, format_text
from .sources import FileSource, InputError
from .tokenizer import iter_tokens, normalize_exclusions


def ascii_integer(value: str) -> int:
    """Parse an ASCII integer spelling without imposing a lower bound."""
    if re.fullmatch(r"[0-9]+|-[0-9]+", value) is None:
        raise argparse.ArgumentTypeError("expected an ASCII integer")
    return int(value)


def max_count_integer(value: str) -> int:
    """Parse maximum counts while preserving the runtime digit-limit cause."""
    if re.fullmatch(r"[0-9]+|-[0-9]+", value) is None:
        raise argparse.ArgumentTypeError("expected an ASCII integer")
    try:
        return int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("integer conversion digit limit exceeded") from error


class ExclusionHelpFormatter(argparse.HelpFormatter):
    """Wrap descriptions only at whitespace, never inside CLI tokens."""

    def _split_lines(self, text, width):
        text = self._whitespace_matcher.sub(" ", text).strip()
        return textwrap.wrap(text, width, break_long_words=False, break_on_hyphens=False)


class WordfreqParser(argparse.ArgumentParser):
    """Keep existing abbreviations, but require the full new option name."""

    def _parse_known_args(self, arg_strings, namespace, *args, **kwargs):
        previous = getattr(self, "_pending_exclusion", False)
        previous_max_length = getattr(self, "_pending_max_length", False)
        self._pending_exclusion = False
        self._pending_max_length = False
        try:
            return super()._parse_known_args(arg_strings, namespace, *args, **kwargs)
        finally:
            self._pending_exclusion = previous
            self._pending_max_length = previous_max_length

    def _parse_optional(self, arg_string) -> list[tuple[argparse.Action | None, str, str | None, str | None]] | None:
        pending = getattr(self, "_pending_exclusion", False)
        pending_max_length = getattr(self, "_pending_max_length", False)
        self._pending_exclusion = False
        self._pending_max_length = False
        candidates = super()._parse_optional(arg_string)
        # Extend only this action's next value classification; int still owns
        # conversion and the runtime digit limit. Never consume real options.
        if pending_max_length and (
            candidates is None or all(item[0] is None for item in candidates)
        ) and re.fullmatch(r"-\d(?:_?\d)*\s*", arg_string):
            return None
        # Classify only the next exclusion value in argparse's existing scan.
        # Real options and ambiguous candidates keep their original resolution;
        # action consumption, not this hook, owns missing-value diagnostics.
        if pending and arg_string.startswith("-") and (
            candidates is None or all(item[0] is None for item in candidates)
        ):
            if re.fullmatch(r"-(?:[0-9]+|[0-9]*\.[0-9]+)", arg_string):
                return None
            return [(None, arg_string, None, None)]
        if candidates and len(candidates) == 1:
            action, _, _, explicit = candidates[0]
            self._pending_max_length = (
                action is not None
                and action is self._option_string_actions.get("--max-length")
                and explicit is None
            )
            self._pending_exclusion = (
                action is not None
                and action is self._option_string_actions.get("--exclude")
                and explicit is None
            )
        return candidates

    def _get_option_tuples(self, option_string):
        candidates = super()._get_option_tuples(option_string)
        return [item for item in candidates if item[1] not in {"--min-count", "--min-length", "--max-count", "--max-length", "--reverse", "--word-first"}]


def build_parser() -> argparse.ArgumentParser:
    parser = WordfreqParser(prog="wordfreq", formatter_class=ExclusionHelpFormatter)
    parser.add_argument("filename")
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument(
        "--exclude", action="append", default=[], metavar="WORD",
        help=("repeat to exclude words by whole-value casefold exact match; "
              "values are not split or trimmed; no NFC/NFD equivalence; "
              "combining marks follow existing word boundaries; "
              "leading '-' values: --exclude=VALUE (accepted does not mean matched); "
              "--exclude=-word is accepted but does not match word; "
              "space-separated -word is a missing-value error, -5 is accepted; "
              r"space-separated negatives must match ASCII -(?:[0-9]+|[0-9]*\.[0-9]+) "
              "(integers or decimals only); unique prefixes --e and --ex are accepted; "
              "future options may make abbreviations ambiguous; prefer full --exclude; "
              "example: --exclude the --exclude a"),
    )
    parser.add_argument(
        "--min-count", type=ascii_integer, default=1, metavar="N",
        help="keep words with count >= N (default: 1)",
    )
    parser.add_argument(
        "--max-count", type=max_count_integer, default=None, metavar="N",
        help=("keep words with count <= N; exclude words with count greater than N; "
              "integer >= 1; no upper limit when omitted (default: none)"),
    )
    parser.add_argument(
        "--min-length", type=int, default=1, metavar="N",
        help=("keep words with length >= N; integer >= 1; default: 1; "
              "Unicode code points after casefold"),
    )
    parser.add_argument(
        "--max-length", type=int, default=None, metavar="N",
        help=("keep words with length <= N; exclude words longer than N; "
              "integer >= 1; Unicode code points after casefold; "
              "no upper limit when omitted; full option name only"),
    )
    parser.add_argument(
        "--sort", choices=["count", "word"], default="count",
        help=("display order (default: count); count: descending frequency, "
              "ties by ascending normalized word; word: ascending Unicode code point order "
              "of casefold normalized words, not locale collation; "
              "select top words first (--top default: 10), then apply display order"),
    )
    parser.add_argument(
        "--percent", action="store_true", default=False,
        help=("no value; disabled by default; percentage of all counted words before top, "
              "rounded half up to 2 decimal places; extra text column with %%; "
              "JSON percent string without %%"),
    )
    parser.add_argument(
        "--reverse", action="store_true", default=False,
        help=("no value; disabled by default; full option name only; finally reverse "
              "after --exclude, --min-count, --max-count, --min-length, --max-length, "
              "--top and --sort; text and JSON; percent values and denominator unchanged"),
    )
    parser.add_argument(
        "--word-first", action="store_true", default=False,
        help=("no value; disabled by default; full option name only; "
              "text: word<TAB>count; with --percent: word<TAB>count<TAB>percent%%; "
              "JSON unchanged"),
    )
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.top < 1:
        parser.error("--top must be >= 1")
    if args.min_count < 1:
        parser.error("--min-count must be >= 1")
    if args.min_length < 1:
        parser.error("--min-length must be >= 1")
    if args.max_count is not None and args.max_count < 1:
        parser.error("--max-count must be >= 1")
    if args.max_length is not None and args.max_length < 1:
        parser.error("--max-length must be >= 1")
    excluded = normalize_exclusions(args.exclude)
    try:
        text = FileSource(args.filename).read_text()
    except InputError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
    counts = count_words(iter_tokens(text))
    remaining_counts = exclude_counts(counts, excluded)
    total_count = total_words(remaining_counts) if args.percent else None
    filtered_counts = filter_min_count(remaining_counts, args.min_count)
    maximum_filtered_counts = filter_max_count(filtered_counts, args.max_count)
    length_filtered_counts = filter_by_length(maximum_filtered_counts, args.min_length)
    maximum_length_filtered_counts = filter_max_length(length_filtered_counts, args.max_length)
    pairs = top_words(maximum_length_filtered_counts, args.top)
    if args.sort == "word":
        pairs = sorted(pairs, key=lambda wc: wc[0])
    if args.reverse:
        pairs = list(reversed(pairs))
    formatter = format_json if args.format == "json" else format_text
    if args.format == "text" and args.word_first:
        output = (format_text(pairs, total_count=total_count, word_first=True)
                  if args.percent else format_text(pairs, word_first=True))
    else:
        output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)
    sys.stdout.write(output)
    sys.exit(0)


if __name__ == "__main__":
    main()
