"""The Funniest Text Your Dog Would Send You.

Writes the single entry line to /output/entry.txt.
The line is a dog texting its owner after a feud with the cat:
the dog ate the cat's toy mouse, now squeaks whenever it sits,
and the cat keeps poking it like a doorbell. The dog's urgent
request is treats, not help.
"""

import os

ENTRY = (
    "The cat said you love her more, so I ate her toy mouse. Now "
    "I squeak every time I sit and she's poking me like a doorbell. "
    "Send treats, not help."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
