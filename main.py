import os
from pathlib import Path

REVIEW = (
    "One star: the human works all day to afford a house I own, then sits "
    "in my chair staring at a glowing rectangle instead of opening cans."
)


def emit():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    emit()
