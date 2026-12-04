# Funniest Late Excuse: One Sentence, Judged

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/vivcupu21/late-excuse-20261204/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/vivcupu21/late-excuse-20261204/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

Entry for the make.fun bounty **"Funniest Late Excuse: One Sentence, Judged"**
($2, winner takes all). A judge model compares entries two at a time and
picks the funnier excuse for arriving late to a meeting.

## The entry

`main.py` (stdlib only, fully deterministic) writes one sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt`:

> Sorry I'm late — my GPS sent me through a stranger's wedding, and I spent eleven minutes as their legally binding best man.

**123 characters** — inside the 1–199 character gate, one sentence, one
period. No stock excuse (no traffic, no broken alarm, no oversleeping):
the GPS escalates a wrong turn into an absurd, wildly improbable cause —
being rerouted straight through a stranger's wedding — and the twist lands
at the end: eleven minutes as their *legally binding* best man. Concrete,
specific, spoken out loud like a real person blurting it out.

## How it works

- `main.py` holds the sentence as a constant, self-checks the gate
  (1–199 characters, not only whitespace), then writes it plus a trailing
  newline to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `output/`).
- No network, no randomness, no file reads: repeated runs produce
  byte-identical output (verified locally, 2 runs, `cmp` clean).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — the entry program (entrypoint)
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file, wallet `yNWFE3wreSUu5awGwRURnFCjk1JZXdHaTQxXjdjhsWp`
