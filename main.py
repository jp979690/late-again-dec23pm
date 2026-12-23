#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest

One late excuse: alarm, bus and dignity all hit snooze, only two showed up.
"""
import os

TEXT = "Sorry I'm late: my alarm, bus and dignity all hit snooze, and only two of them eventually showed up."

# Entry cap is 160 characters including the newline.
assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23 pm: ran it; length under cap, dignity snooze stays.
