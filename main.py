"""One-line entry for "One Line to Your Past Self Before That Trade".

Writes exactly one line -- a warning to my past self moments before a
specific trade -- to /output/entry.txt.

The line is assembled from three named parts (setup, warning,
call-to-action) joined deterministically by build_line(), then handed
to write_entry(), which owns all filesystem work.

Standard library only; deterministic; no network, no randomness,
no timestamps.
"""

from pathlib import Path

# The three parts of the entry line. Together they form exactly one
# sentence of advice to my past self, seconds before a 10x long.
SETUP = "Past me, that 10x long on BTC at $69,000 at 3 a.m. isn't courage "
WARNING = "\u2014 it's the top, "
CALL_TO_ACTION = "close it now and go to sleep before it liquidates you."

OUTPUT_PATH = Path("/output/entry.txt")


def build_line() -> str:
    """Assemble the entry line from its named parts, in order.

    The parts are joined with no separator: each part already carries
    the spacing and punctuation the final line needs, so the result is
    exactly the one intended sentence, nothing more.
    """
    parts = (SETUP, WARNING, CALL_TO_ACTION)
    return "".join(parts)


def write_entry(line: str) -> None:
    """Write ``line`` plus a trailing newline to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    write_entry(build_line())


if __name__ == "__main__":
    main()
