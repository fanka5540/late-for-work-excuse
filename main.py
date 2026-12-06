"""Contest entry for "One Line Only: The Late-for-Work Excuse Contest".

One excuse for being late that is not traffic, alarms or flat tyres:
a funeral procession for the office printer that it felt wrong to overtake.
Writes the entry line to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "Sorry I'm late — I got stuck behind a funeral procession for the office printer, and it felt wrong to overtake."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
