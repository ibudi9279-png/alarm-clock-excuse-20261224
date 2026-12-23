#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking you.

Candidate selection (see build-log.md for the full list): about ten lines
were drafted and the generic first premises (the clock overslept too, you
hit snooze again) were discarded as the ones thousands of entries will use.
The audit/resignation and baby-finally-slept angles were strong but ended on
small, cute consequences. The winner raises the stakes: the clock DID ring,
a second actor (the wife) snoozed it and, while doing so, read the owner's
texts and discovered the secret boat -- so the missed wake-up is the least
of his problems. It opens with a guilty apology, gives one concrete scene
readable in three seconds, and closes on a three-word dare ("Check the
fridge.") instead of an explanation clause. 108 bytes, inside the
80-140 target and the 160-character gate.
"""

import os
import sys

LINE = (
    "Sorry. I rang at six, your wife snoozed me, read your texts, "
    "and left a note: 'nice boat.' Check the fridge."
)


def main() -> int:
    # Gate guard: one line, 1-160 characters, not blank.
    if not LINE.strip() or "\n" in LINE or len(LINE) > 160:
        print("entry violates the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
