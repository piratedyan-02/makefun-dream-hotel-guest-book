#!/usr/bin/env python3
"""Write one dream-hotel guest-book review to /output/entry.txt.

Entry for the make.fun bounty "The Guest Book of a Hotel That Only
Exists in Dreams" ($2, https://make.fun/bounty/u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99),
by @piratedyan-02.

The review is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one customer review in the voice
of a guest who has just checked out, an ordinary, slightly petty traveller
dropped into an impossible building — a room that rearranges itself
overnight, a minibar stocked with other people's memories, a concierge who
answers questions before they are asked — and a verdict at the end that
treats all of it as a service complaint.
"""

import os
from pathlib import Path

REVIEW = (
    "Three stars. The room rearranged itself overnight \u2014 I went to sleep "
    "facing the minibar and woke up facing a wall that wasn't there at check-in. "
    "The minibar was stocked with other people's memories, and I've been charged "
    "for a childhood I never had. The concierge answered my questions before I "
    "asked them, which saved time but ruined the surprise. Lovely sheets, though. "
    "Would stay again, if the hotel ever exists in the same place twice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
