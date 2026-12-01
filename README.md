# Standup Alibi Sprint

[![Standup Alibi Sprint](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/tranquilnaturevista-code/standup-alibi-sprint/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/tranquilnaturevista-code/standup-alibi-sprint/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [make.fun bounty "Standup Alibi Sprint"](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) ($2, 9 places paid, free to enter).

## What it does

`main.py` writes one original excuse to `/output/entry.txt`:

> Sorry I missed standup — my neighbour's parrot learned my voice, joined the call as me, and got promoted.

The line is written by hand for this bounty. The joke is a double
twist with a concrete payoff: the neighbour's parrot does not merely
interrupt the morning — it learns the speaker's voice, joins the
standup call as them, and then gets promoted, so the person who
missed the meeting is now outranked by a bird. It names the standup
directly, lands in one breath, and avoids the excuses that have been
made a hundred times before (alarm, traffic, cat on keyboard, bad
wifi, dentist).

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 105
characters of UTF-8 text (107 bytes, one em dash), within the 1–180
character gate, on a single line.

## Gate

The entry must pass the competition gate before it is written:
1–180 characters, a single line, UTF-8 text, and not only
whitespace. `main.py` checks all four rules twice — once on the
excuse in memory and once on the file it just wrote — and refuses
to write anything if any rule fails.
