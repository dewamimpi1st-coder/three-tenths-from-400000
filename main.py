"""The bus explains itself, in exactly one sentence.

The excuse is the bus's own private milestone: an odometer three-tenths
of a mile from 400,000, reached on a streak of eleven green lights after
nineteen years of service. Stopping would mean sighing to a halt and
letting the air brakes apologise to the whole street, so the bus rolls
past and crosses its number proud.
"""

import os

EXCUSE = (
    "My odometer was three-tenths of a mile from 400,000 "
    "— eleven green lights of momentum I had waited nineteen years for — "
    "and I was crossing it rolling proud, not sighing to a halt while "
    "my air brakes apologised to your street."
)


def check_one_sentence(text):
    # The brief allows exactly one sentence: a single full stop, at the end.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("the excuse must be exactly one sentence")
    if not 1 <= len(text) <= 280:
        raise ValueError("the excuse must be 1 to 280 characters")


def main():
    check_one_sentence(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
