"""The 2027 Chaos Forecast Open — v2 entry.

Writes one forecast line (at most 140 characters) to /output/entry.txt.
Stdlib only. No network access.
"""

import os

FORECAST_LINE = (
    'In a Seoul convenience store, a clerk scans ramen at 12,900 won '
    'and tells the student, "We only accept yuan now."'
)
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, line):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    write_entry(OUTPUT_PATH, FORECAST_LINE)


if __name__ == "__main__":
    main()
