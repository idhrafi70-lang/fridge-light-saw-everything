"""A fridge light's one line about a 3 a.m. leftover, written to /output/entry.txt.

Entry for the make.fun bounty "Your Fridge Light Saw Everything at 3 A.M."
(u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d).

The program writes one text to /output/entry.txt: a single line,
153 characters of plain UTF-8, no trailing newline. It is fully
deterministic: every run writes the same bytes.

Version 2 replaces the dumpling line after blind round 1 ranked it
1255 of 6196: a fresh angle (Grandpa, church eggs, a vegan dog)
beat the live line in both orders of an external blind judging.
"""

import os

LINE = (
    "I lit Grandpa at 3 a.m. eating 6 deviled eggs labeled 'CHURCH', "
    "whispering 'the Lord provides'; by breakfast the dog's blamed—"
    "he's been vegan since 2019."
)


def main() -> None:
    # Gate check: the entry must be one line, 1-160 characters.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} chars, gate is 1-160")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-empty line")
    # Brief check: leftover, excuse, breakfast blame and the closing turn
    # must all be present, or the judge brief cannot score the line.
    for marker in ("deviled eggs", "the Lord provides", "breakfast", "vegan since 2019"):
        if marker not in LINE:
            raise ValueError(f"line is missing its {marker!r} beat")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != LINE:
            raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
