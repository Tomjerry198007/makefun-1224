"""Suitcase line entry: writes the chosen sentence for the judges."""

from pathlib import Path

LINE = (
    "I left home at 18 kilos and came back at 23, half of it magnets; "
    "I am still by the door, holding your dirty laundry hostage."
)


def deliver() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
