"""Cat-on-shoes excuse for the morning standoff."""

import pathlib

TEXT = (
    "Running late: my cat is asleep on both shoes, purring like a tiny landlord "
    "who just raised the rent and dares me to move."
)


def emit() -> None:
    folder = pathlib.Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "entry.txt").open("w", encoding="utf-8") as stream:
        stream.write(TEXT + "\n")


if __name__ == "__main__":
    emit()
