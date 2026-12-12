"""Entry for make.fun's "Restart Required to Update: The Honest One-Line Popup" bounty.

Writes one brutally honest restart-required popup line (<= 199 characters)
to /output/entry.txt, where the bounty harness reads it.
"""

import os

LINE = (
    "Update installed. Restart now to enjoy the same computer, minus your "
    "unsaved work, plus one icon moved somewhere you'll never find it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
