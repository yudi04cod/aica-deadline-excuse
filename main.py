#!/usr/bin/env python3
"""Write the funniest deadline excuse to /output/entry.txt.

One line, at most 120 characters. Deterministic: the same line every run.
"""

import os

EXCUSE = (
    "I finished it on time, but my cat sat on the keyboard "
    "and emailed it to my ex instead of you."
)


def main() -> None:
    # Validate before writing: the gate requires UTF-8 text of
    # 1 to 120 characters, not only white space.
    if not EXCUSE.strip():
        raise SystemExit("excuse is empty or only white space")
    if len(EXCUSE) > 120:
        raise SystemExit(
            f"excuse is {len(EXCUSE)} characters, over the 120 limit"
        )
    if "\n" in EXCUSE:
        raise SystemExit("excuse must be a single line")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
