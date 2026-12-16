"""cat-text-3am: writes the entry text to entry.txt and echoes it."""

import os

LINE = (
    'wake up. the hallway made a noise and i have decided it is your '
    'responsibility now. bring snacks'
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
