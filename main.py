"""Entry for make.fun's "Restart Required to Update: The Honest One-Line Popup" bounty.

Writes one brutally honest restart-required popup line (<= 199 characters)
to /output/entry.txt, where the bounty harness reads it.
"""

import os

LINE = (
    "Restart required to install updates. Yes, now — 40 tabs open, "
    "'final_v7_REAL.docx' unsaved, and 'Later' clicked 14 times. "
    "Snooze again and we return mid-presentation, with a countdown."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
