# Build log — alarm-clock-excuse-20261224

Competition: `u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b`
Gate: `/output/entry.txt` UTF-8, 1–160 characters, not only whitespace.
Judge: funnier line with sharper twist and more convincing guilty-alarm-clock
voice; concrete detail, wit, quotability, originality.

## Candidates drafted (~10)

Generic first premises ("I overslept too", "you hit snooze again") discarded
up front — thousands of entries will use them. Drafted instead:

1. "I rang at six. Your wife snoozed me, left a note, and took the car. Check the fridge." (85)
2. "Audit: rang 9 times, snoozed 214, thanked 0. This morning I resigned. Enjoy the silence." (88)
3. "The baby finally slept at 5:58. I chose the household. You're welcome; she's still asleep." (90)
4. "You set me for 6 PM again. I watched, said nothing, and let the lesson happen. Class dismissed." (95)
5. "You begged me last night to fail this interview for you. I rang into a pillow. You're free." (91)
6. "214 snoozes, 9 rings, 0 thank-yous. Today I joined the snoozes. We outnumber you now." (85)
7. "I screamed at six; your cat sat on me until I stopped. Negotiate with her. She has terms." (89)
8. "Your mother called at 5:59 and said let my baby sleep. I don't argue with her. Nobody does." (91)
9. "I rang for the flight. Your wife rebooked you for tomorrow and hid your passport. Ask her why." (94)
10. "I rang at six. Your wife snoozed me, read your texts, and left a note about the boat. Check the fridge." (103)

## Selection

Lessons applied: target 80–140 bytes; one paradox readable in 3 seconds;
consequence already happened; a second social actor who has already reacted;
closing of at most 6 words; no explanation clause; pick the highest stakes
that still fits the brief (a money secret discovered beats a cute small
consequence); the object carries evidence.

Candidate 10 wins on stakes: the clock DID ring (character-defence), the wife
snoozed it and read his texts, and the secret boat is already discovered —
missing the wake-up is now the least of his problems. The audit lines (2, 6)
are quotable but end on resignation/silence, a smaller consequence; the baby
line (3) is cute, which caps out; the cat/mother lines (7, 8) blame a third
party without anything irreversible having happened.

## Revision after first test

First version tested clean at 103 bytes. One genuine revision: added the
guilty opener "Sorry." (the judge brief rewards a guilty alarm clock) and
quoted the wife's note verbatim — "'nice boat.'" — instead of paraphrasing
"a note about the boat", so the line carries her exact words as evidence and
the twist lands in two words. Final line, 108 chars/bytes:

> Sorry. I rang at six, your wife snoozed me, read your texts, and left a note: 'nice boat.' Check the fridge.

## Tests

- Two runs to separate temp dirs (`MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py`):
  byte-identical output, 108 bytes, no trailing newline, gate passes.
- Negative tests: guard exits 1 for a 161-character line, a two-line entry,
  and a whitespace-only entry.
