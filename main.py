"""One-line comedy entry: a phone at 3% battery, saying its last words.

The joke is resentment with a receipt. This phone has endured a whole
lifetime of abuse -- dozens of drops, a toddler -- and none of that is
what kills it. What kills it is the owner burning its final percent on
the flashlight to hunt for a charger that was in their other hand the
whole time. Specific, visual, and the twist lands on the last words.
"""

import os

LINE = (
    "At 3%, after surviving 47 drops and your toddler, I'm dying because "
    "you used my flashlight to find the charger in your other hand."
)


def main():
    # Guard the 140-character gate locally so a future edit of the line
    # can never silently ship an invalid entry.
    assert 1 <= len(LINE) <= 140, len(LINE)
    # The gate reads exactly this file: one UTF-8 line, 1-140 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
