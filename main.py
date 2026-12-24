"""Late-again excuse, negotiated with the snooze button."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late: my alarm went off, I negotiated snooze terms "
    "like a union rep, and management lost."
)


def file_excuse() -> None:
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    file_excuse()
