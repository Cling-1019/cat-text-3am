"""Entry: the 3 a.m. text your cat would send you."""

import os
from pathlib import Path

ENTRY = ("wake up. the hallway made a noise and i have decided it is "
         "your responsibility now. bring snacks")


def emit(text):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    emit(ENTRY)
