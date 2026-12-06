#!/usr/bin/env python3
"""Last Slice, One Line — one funny line from the last slice of pizza.

Writes the line to /output/entry.txt (UTF-8, 126 Unicode code points,
inside the 1-140 gate). Deterministic, standard library only, no network.

The line itself: the slice speaks. Its brothers got eaten crust-first,
everyone fought over the last pepperoni, and then the lid came down on
it like it was the terms and conditions — unread, unagreed, unchosen.
The concrete detail is the box and the pepperoni fight; the punch is
the terms-and-conditions comparison landing at the very end.
"""

import os

TEXT = (
    "They ate my brothers crust-first, fought over the last pepperoni, "
    "then shut the lid on me like I was the terms and conditions."
)


def main() -> None:
    # Guard the gate at build time: the sealed scorer only accepts
    # 1-140 characters of UTF-8 text, not only white space.
    assert 1 <= len(TEXT) <= 140, f"entry is {len(TEXT)} chars, gate is 1-140"
    assert TEXT.strip(), "entry must not be only white space"
    # The grader mounts /output; create it defensively for local runs too.
    # TEXT is exactly 126 Unicode code points: inside the 1-140 gate.
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
