"""Cheeseburger recipe entry, kept to a single appetizing line."""

import os

RECIPE = (
    "Toast a soft bun, smash a thin salted beef patty, melt American cheese on top, "
    "add pickles, diced onion, ketchup and mustard, wrap it warm for one minute."
)


def serve() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    serve()
