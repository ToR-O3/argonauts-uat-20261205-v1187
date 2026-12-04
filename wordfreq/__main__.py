"""Command-line argument parsing and component composition."""
import argparse
import sys

from .aggregator import count_words, top_words, total_words
from .formatters import format_json, format_text
from .sources import FileSource, InputError
from .tokenizer import iter_tokens


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="wordfreq")
    parser.add_argument("filename")
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--format", choices=["text", "json"], default="text")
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
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.top < 1:
        parser.error("--top must be >= 1")
    try:
        text = FileSource(args.filename).read_text()
    except InputError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
    counts = count_words(iter_tokens(text))
    total_count = total_words(counts) if args.percent else None
    pairs = top_words(counts, args.top)
    if args.sort == "word":
        pairs = sorted(pairs, key=lambda wc: wc[0])
    formatter = format_json if args.format == "json" else format_text
    output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)
    sys.stdout.write(output)
    sys.exit(0)


if __name__ == "__main__":
    main()
