"""What Your Rice Cooker Has Been Waiting to Say.

A tiny deterministic program for the make.fun bounty
u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.

It writes one line, in the voice of a rice cooker that has watched its
person from the kitchen counter for nine years, to /output/entry.txt.
The line is fixed: the same input always produces the same output, so
two runs are byte identical.
"""

import os

LINE = (
    "You always press my button twice, as if the second press is the one "
    "that believes in you \u2014 nine years, and I've never once corrected you."
)


def main() -> None:
    text = LINE.strip()
    # The gate seals entry.txt at 1 to 140 UTF-8 characters; refuse loudly
    # instead of writing an entry the judge would never see.
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
