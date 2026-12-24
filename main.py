#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text — make.fun free bounty entry.

Brief: one witty text message UNDER 159 characters that an empty desk
coffee mug would send its owner at 3 PM begging for an afternoon refill;
clean, characterful, everyday office humor.

Three original candidates drafted in this session:
1. "3:00 PM. I'm just a cold ring stain with a handle now. Refill me
   before you reply-all to the wrong thread again." (112 chars)
2. "It's 3 PM. I've been empty since standup and now I'm just holding
   your sad desk air. Coffee. Please." (100 chars)
3. "3 PM check-in: I'm dry, you're blinking at a spreadsheet like it
   owes you money. Refill me, we both survive." (108 chars)

Chosen: candidate 1. Why: most specific self-image (cold ring stain
with a handle — the mug describing what it has become), fresh angle
(the mug as witness to the owner's mistakes, not just thirsty), a
concrete office twist (reply-all to the wrong thread) that makes the
refill feel urgent and protective, and tight wording with a clear
3 PM timestamp. Candidate 2 is charming but softer; candidate 3's
spreadsheet joke is good but more familiar.
"""

import os
from pathlib import Path

ENTRY = (
    "3:00 PM. I'm just a cold ring stain with a handle now. "
    "Refill me before you reply-all to the wrong thread again."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        target = out / "entry.txt"
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
