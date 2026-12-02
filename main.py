"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (117 characters) to /output/entry.txt: a first-person
vampire pitch for SPF 50 sunscreen. No network, no input, no secrets.
"""

import os

TEXT = (
    "I am a vampire, I burn in eleven seconds, and SPF 50 is the only "
    "reason my gravestone says beloved instead of crispy."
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
