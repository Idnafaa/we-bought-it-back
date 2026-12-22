#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""We Bought It Back — a gift tag that changes the whole story.

The tag starts like a sentimental prank: a candle scented like the
house Mum sold, with an apology attached. Then the last clause
turns it into news — the family bought the house back — so the
smallest gift under the tree carries the biggest one.
"""

import os

TAG_LIMIT = 120

RECIPIENT = "Mum"
GIFT = "a candle that smells like the house you sold"
APOLOGY = "Sorry"
REVEAL = "also, we bought it back"
GREETING = "Merry Christmas, surprise!"


def write_tag():
    """Lay out the tag exactly as it would be tied to the parcel."""
    return (
        f"To {RECIPIENT}: {GIFT}. "
        f"{APOLOGY} \u2014 {REVEAL}. {GREETING}"
    )


def inspect(tag):
    """The tag must name Mum, keep the reveal, and fit the gate."""
    for needed in ("To Mum:", "bought it back", "Merry Christmas"):
        if needed not in tag:
            raise ValueError(f"tag is missing: {needed}")
    if "\n" in tag or not 1 <= len(tag) <= TAG_LIMIT:
        raise ValueError(f"tag overflows at {len(tag)} chars")
    return tag


def parcel_shelf():
    """Where the finished tag is left for the scorer to find."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    )
    return chosen if chosen else "/output"


def main():
    folder = parcel_shelf()
    os.makedirs(folder, exist_ok=True)
    tag = inspect(write_tag())
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(tag + "\n")
    print(f"tied entry.txt ({len(tag)}/{TAG_LIMIT} chars)")


if __name__ == "__main__":
    main()
