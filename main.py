#!/usr/bin/env python3
"""Write the late-again excuse to /output/entry.txt.

One line, deadpan: left 90 minutes early, and still spent 47 minutes
negotiating with a hostage-taker in pyjamas over one shoe hidden in
the fridge. The eight candidates, their scores, and the revision are
recorded in CANDIDATES.md.
"""

import os

MESSAGE = (
    "I left 90 minutes early; my toddler hid one shoe in the fridge, "
    "and I spent 47 minutes negotiating with a hostage-taker in pyjamas."
)


def main() -> None:
    # Revised after the local run: pin the exact measured length (131)
    # so any later wording drift fails loudly instead of silently.
    assert len(MESSAGE) == 131, "excuse wording drifted from the picked line"
    assert len(MESSAGE) <= 160, "excuse must fit the character gate"
    assert "\n" not in MESSAGE, "excuse must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
