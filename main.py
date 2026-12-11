"""Write one original one-line excuse for being late."""

from pathlib import Path

LINE = (
    "Sorry I'm late: I left 20 minutes early, sat down smugly "
    "with a coffee, and woke up wearing most of it."
)

assert 1 <= len(LINE) <= 120
assert "\n" not in LINE


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
