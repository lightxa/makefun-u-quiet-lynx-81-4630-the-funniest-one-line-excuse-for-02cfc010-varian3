"""One line excuse entry.

The program assembles a single comic sentence from ordered fragments,
validates its length, and writes it to the required output path.
"""

from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 120

FRAGMENTS = (
    "Sorry I'm late:",
    "I left 20 minutes early,",
    "sat down smugly with a coffee,",
    "and woke up wearing most of it.",
)


def build_excuse() -> str:
    """Join the fragments with single spaces."""
    return " ".join(FRAGMENTS)


def validate(text: str) -> str:
    """Return text only when it fits the length gate."""
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(text)} outside {MIN_LENGTH} to {MAX_LENGTH}"
        )
    return text


def main() -> None:
    """Build, validate, and persist the excuse."""
    excuse = validate(build_excuse())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
