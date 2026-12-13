"""One-line entry: a wallet's Yelp review of its owner's spending.

Why the joke works: the wallet opens with a star rating, so the review
format is clear in two words, then immediately exposes the owner's own
label for it -- "emergency fund" -- as a lie the wallet has watched him
tell himself. The evidence list is specific and escalating: a 2am gadget
is impulse, a gym he never visits is aspiration billed monthly, and three
subscriptions he swore he cancelled in spring is the recurring charge
everyone recognises. The closing "I have the receipts" is the wallet's
punchline and its threat at once: it literally holds the proof, so the
owner cannot argue with the review. Deadpan, single line, no setup needed.
"""

import os

LINE = "Two stars: he calls me his emergency fund, then empties me at 2am for a gadget, a gym he never visits, and three subscriptions he swore he cancelled in spring; I have the receipts."


def main():
    # Guards: if the line ever drifts out of format, fail loudly here
    # instead of quietly writing a bad entry to disk. A crash during a
    # local run is cheap; a malformed entry.txt discovered after
    # submission is not, so every format rule (one line, the 199-char
    # cap from the bounty brief, one sentence mark, sane word count)
    # is checked up front, before anything is written.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 199, "entry must be at most 199 characters"
    assert sum(LINE.count(mark) for mark in ".!?") == 1, (
        "entry must contain exactly one sentence-ending punctuation mark"
    )
    assert 18 <= len(LINE.split()) <= 40, "entry must be 18-40 words"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
