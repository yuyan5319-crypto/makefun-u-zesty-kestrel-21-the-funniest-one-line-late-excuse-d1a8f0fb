#!/usr/bin/env python3
"""Twenty Minutes Early, Somehow Late — one single-sentence late excuse.

Writes exactly one line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output), per the bounty gate:
UTF-8 text of 1 to 160 characters, not only white space.
"""

import os
import re

# The whole entry: one sentence, one twist. Early bird, lost on the victory lap.
EXCUSE = (
    "Sorry I'm late — I arrived twenty minutes early, panicked about "
    "looking eager, walked around the block, and got lost in my own neighborhood."
)


def check(text: str) -> None:
    """Fail loudly rather than submit an invalid line.

    Gate: 1-160 characters, not only white space. Judge brief: a single
    sentence, so count sentence-ending punctuation only when followed by
    whitespace or end-of-text (domains/abbreviations must not inflate it).
    """
    assert 1 <= len(text) <= 160, f"length {len(text)} outside 1..160"
    assert text.strip(), "excuse must not be blank"
    sentences = len(re.findall(r"[.!?](?:\s|$)", text))
    assert sentences == 1, f"expected exactly 1 sentence, found {sentences}"


def main() -> None:
    check(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    # Read back what actually landed on disk and re-validate it.
    with open(path, encoding="utf-8") as fh:
        check(fh.read().strip())


if __name__ == "__main__":
    main()
