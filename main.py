#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — entry 1.

Writes the pitch text to /output/entry.txt. The pitch makes the case for
a whole kilo of pizza that still lands a high protein count: a Greek
yogurt and flour base, 300 g of smoky shredded chicken under bubbling
mozzarella, sweet peppers and red onion over garlicky passata — about
150 g of protein, 12 minutes in a home oven at 220C.
"""

import sys

PITCH = (
    "Picture it: a blistered, golden crust that actually crunches, "
    "300 g of smoky shredded chicken under a blanket of bubbling "
    "mozzarella, sweet peppers and red onion over garlicky passata. "
    "The base is Greek yogurt and flour \u2014 no powder, no cardboard. "
    "One kilo, about 150 g of protein, 12 minutes in a home oven at "
    "220\u00b0C. This is not a compromise pizza. This is the pizza you "
    "bake when you want the whole kilo and the macros too."
)

OUTPUT_PATH = "/output/entry.txt"


def check_pitch(text):
    """Gate: UTF-8 text of 1 to 600 characters, not only white space."""
    if not 1 <= len(text) <= 600:
        raise ValueError("pitch must be 1-600 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("pitch must not be only white space")
    text.encode("utf-8")


def main():
    check_pitch(PITCH)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    # Read it back: the file on disk must match the pitch byte for byte,
    # so a partial write or an encoding slip can never slip through.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != PITCH.encode("utf-8"):
        raise ValueError("written file does not match the pitch")
    print("wrote %d characters (%d bytes) to %s, verified"
          % (len(PITCH), len(written), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
