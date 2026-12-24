"""The fridge speaks at 2 AM, briefly and under bright light."""

from pathlib import Path

CONFESSION = "Midnight-you ate everything; 2 AM-me is just the lit crime scene."


def confess() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    confess()
