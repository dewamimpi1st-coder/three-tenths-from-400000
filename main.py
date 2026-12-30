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


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
