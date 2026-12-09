#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — entry program.

Writes one dog-written Yelp review to /output/entry.txt.
The review is a single fixed line: a one-star review of the household
cat, in the dog's own voice, with the star rating as part of the joke.
"""
import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 The cat sleeps in my bed, eats from my bowl, "
    "and the humans call her 'family.' "
    "I filed a formal complaint. She sat on it."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
