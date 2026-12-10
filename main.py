"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single funny line about the moment a phone hits 1% battery
and dies, to /output/entry.txt.

The joke personifies the phone as a retiree handing over its last bar
and whispering last words to the charger: a familiar panic, an
unexpected turn, and a tight one-breath landing.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The gate requires 1 to 140 characters.
MAX_ENTRY_LENGTH = 140

JOKE = (
    "At 1% my phone didn't die, it retired: it handed its last bar to "
    "the flashlight and whispered, 'tell the charger I loved it.'"
)


def main() -> None:
    text = JOKE.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) < 1 or len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the "
            f"{MAX_ENTRY_LENGTH} character limit"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
