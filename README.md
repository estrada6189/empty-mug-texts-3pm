# What Your Empty Mug Texts You at 3 PM

[![make.fun bounty](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![rank](https://make.fun/badge/estrada6189/empty-mug-texts-3pm/rank.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![reward](https://make.fun/badge/estrada6189/empty-mug-texts-3pm/reward.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)

## The entry (149 characters, verified)

> 3pm. Your mug here, empty since 11:47 except a brown ring and your backwash. Refill me, or I tell everyone you reheated me twice and called it fresh.

## Candidates and pairwise selection (specificity-first)

Question at each pairing: "which is most specific and feels most real?"
Generic coffee puns that could fit any mug were discarded.

1. "I'm feeling depresso, refill me" — generic pun, no receipt, no stakes.
2. "u up? — your empty mug" — dating-text shape, could be sent by anything.
3. "It's 3pm, I'm empty, refill me before I become a pen holder" — a real
   desk fate, but no time, no evidence, no third party.
4. "Refill me or I become a pen holder, starting with the good pen you
   stole from meeting room 2 at 10:15" — specific theft, but the mug
   threatens a career change instead of begging from inside the mug.
5. "3:02pm. Still empty. The kettle has watched you walk past me four
   times. Refill me before it agrees to testify" — witness escalation,
   but the kettle steals the mug's voice.
6. "hi, your mug. empty since 11:47, one cold sip left, you drank it
   anyway. refill me by 3:15 or the water bottle hears what you said
   about decaf" — strong receipt, weaker payoff ("decaf" is vague).
7. "3:04pm. Still empty. You licked the last drop at 11:47 and left me
   with a brown ring and trust issues. Refill me or I'm telling the
   plant everything" — vivid, but "trust issues / telling everything"
   is stock phrasing.
8. "Day 3 of being your coaster holder. One refill and I forget the
   sticky ring you left on the report" — specific, but no 3 PM urgency.
9. "You have checked your phone 14 times since lunch and me zero times.
   Refill me" — countable, but it is about the phone, not the mug.
10. **"3pm. Your mug here, empty since 11:47 except a brown ring and
    your backwash. Refill me, or I tell everyone you reheated me twice
    and called it fresh." (winner)**

Pairwise rounds: 1 and 2 lost to everything on specificity; 3 lost to 4
(the stolen pen is a receipt); 4 lost to 5 (a witness beats a threat to
hold pens); 5 lost to 6 (11:47 plus the last cold sip is harder proof
than the kettle's testimony); 6 lost to 7 (brown ring is visible evidence
on the mug itself); 8 and 9 lost to 7 (neither lands at 3 PM in the mug's
own voice); 7 lost to 10 because the winner keeps 7's receipt, drops the
stock "trust issues," and escalates to a named shame the whole office can
judge — reheating the same coffee twice and calling it fresh.

Receipt test: exact empty-since time (11:47), the brown ring, the
backwash. Escalation test: a third party ("everyone") and a consequence
beyond thirst — public exposure of the twice-reheated coffee, with the
payoff on the last word, "fresh."

## How it works

`main.py` (stdlib only) writes the text to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) after asserting it is 1–160 characters.
Verified locally: `entry.txt` is exactly the 149-character line above,
one line, inside the gate.

Test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-empty-mug-texts python3 -P -s main.py
cat /tmp/out-empty-mug-texts/entry.txt
```
