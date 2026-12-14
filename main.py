"""Loaf Achieved: hand over the flour-dusted robot's proudest bake."""

import os
import shutil
from pathlib import Path

BAKED_PICTURE = "loaf.jpg"
SERVED_AS = "entry.png"


def picture_next_to_me() -> Path:
    """The finished picture travels in the repository beside this file."""
    return Path(__file__).resolve().parent / BAKED_PICTURE


def serving_counter() -> Path:
    """Where the grader expects the picture, honouring its override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(override) if override else Path("/output")


def present_the_loaf() -> Path:
    """Copy the baked picture onto the counter under its entry name."""
    picture = picture_next_to_me()
    if not picture.is_file():
        raise FileNotFoundError(f"missing baked picture: {picture}")
    counter = serving_counter()
    counter.mkdir(parents=True, exist_ok=True)
    placed = counter / SERVED_AS
    shutil.copyfile(picture, placed)
    print(f"Loaf achieved and served: {placed} ({placed.stat().st_size} bytes)")
    return placed


if __name__ == "__main__":
    present_the_loaf()
