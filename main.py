"""Sell Sunscreen to a Vampire — make.fun entry (rev2).

Writes one line (107 characters) to /output/entry.txt: a first-person
vampire pitch for SPF 50 sunscreen. The vampire buys, tans so hard his
own bats stop recognizing him, and buys a second bottle plus a name tag.
No network, no input, no secrets.
"""

import os

TEXT = (
    "I bought SPF 50 and got so tan my own bats stopped recognizing me. "
    "I bought a second bottle and a name tag."
)


def main():
    # The kit gate admits one line of 1-199 characters; fail loudly
    # instead of shipping a blank, multi-line, or over-long entry.
    assert "\n" not in TEXT, "entry must be a single line"
    assert 1 <= len(TEXT) <= 199, "entry must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
