[![make.fun](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounties/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/nidieys9-cell/smart-fridge-2am-01/rank.svg)](https://make.fun/bounties/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/nidieys9-cell/smart-fridge-2am-01/reward.svg)](https://make.fun/bounties/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard)

# What Your Smart Fridge Judges You For at 2 AM

Entry for the make.fun contest "What Your Smart Fridge Judges You For at
2 AM": one short sentence — the message a smart fridge sends to the family
group chat after watching someone open its door for the fourth time at 2 AM.

The line (104 characters):

> Family chat, fridge log, 2 AM, fourth opening: suspect returned in one sock to re-interview the lasagna.

## How it was chosen

Two local rounds. Round 1 drafted 40 candidates across fridge voices —
group-chat snitch, security-camera log, disappointed parent, door-opening
counter, subscription billing, inventory auditor, bouncer, HR complaint,
smart-app notification, passive-aggressive appliance — each scored on
premise fit, punchline-last timing, 2 AM specificity, duplicate risk, and
brevity. Crowded frames were excluded from the start: "nothing changed",
"not a TV / stop staring", generic cheese-at-night, bare "fourth time's the
charm", and diet-shaming.

Round 2 tightened the top eight (filler cut, punch word moved last) and
re-scored them. Finalists that lost:

- "Family chat, fridge log, 2 AM, fourth opening: no snacks taken, one long
  sigh deposited." — lovely, but a quieter laugh.
- "Family chat, fridge here: fourth opening at 2 AM, and free samples ended
  three visits ago." — cleanest callback to the fourth visit, least 2 AM
  texture.
- "Family chat, my app logged opening four at 2 AM and recommended an update
  called Boundaries." — most smart-fridge-native, but the "update called X"
  template is easy for thousands of entrants to reach.
- "Group chat, fourth time at 2 AM: someone is speed-dating the leftovers
  and still won't commit." — great verb, fridge voice only implied.
- "Family chat, 2 AM, fourth opening: someone apologized to the yogurt and
  took nothing." — sweet, punch lands soft.

The winner front-loads all three premise beats before the colon — family
chat (audience), fridge log (the smart fridge speaking, in its native
record-keeping voice), 2 AM, fourth opening — so it can never read as a
generic kitchen gag. "Returned" proves the earlier visits, "in one sock"
is the relatable half-dressed 2 AM detail, and "re-interview the lasagna"
saves the laugh for the final word: the suspect never eats, they just keep
questioning the same leftover.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

By default the program writes to `/output/entry.txt`. Set `ENTRY_OUTPUT` to
write somewhere else:

```sh
ENTRY_OUTPUT=/tmp/smart-fridge-test/entry.txt python3 main.py
cat /tmp/smart-fridge-test/entry.txt
```

The program validates the line (non-empty, at most 180 characters, single
line, no leading/trailing/consecutive spaces, no control characters),
writes it as UTF-8 with no trailing newline, creates parent directories as
needed, then reads the file back and verifies the exact bytes.
