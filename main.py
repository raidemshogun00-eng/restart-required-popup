"""Entry for make.fun's "Restart Required to Update: The Honest One-Line Popup" bounty.

Writes one brutally honest restart-required popup line (<= 199 characters)
to /output/entry.txt, where the bounty harness reads it. The system saw
your 47 tabs and your meeting in 4 minutes, and ignored both.
"""

import os

LINE = (
    "Restart required to finish updating. Your 47 tabs and meeting in "
    "4 minutes were noted and ignored."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
