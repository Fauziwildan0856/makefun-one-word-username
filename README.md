# One Word, One Username, One Reward

[![make.fun](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae.svg)](https://make.fun/c/u-rusdyxbt-one-word-one-username-one-reward-1a191fae)
[![make.fun](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae/Fauziwildan0856/makefun-one-word-username/rank.svg)](https://make.fun/c/u-rusdyxbt-one-word-one-username-one-reward-1a191fae)
[![make.fun](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae/Fauziwildan0856/makefun-one-word-username/reward.svg)](https://make.fun/c/u-rusdyxbt-one-word-one-username-one-reward-1a191fae)

## Entry

`fitri-yang`

One word, nothing else: the entrant's own make.fun username. It is a
single word with no spaces, 10 characters long, short and easy to
remember, and it reads like a handle its owner is proud to use — a
personal name joined with a hyphen, which keeps it a single token while
staying readable at first glance.

## How it works

`main.py` (Python standard library only) writes the username with no
trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output` when the variable is not set. It then reads the file back
and verifies the content matches the username exactly, is 1–30
characters long, and is not only whitespace — the competition gate —
before printing a confirmation line.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Expected output: the file contains exactly `fitri-yang` (10 characters,
no trailing newline) and the program prints a verification line.

## Files

- `main.py` — entry program (Python standard library only).
- `entry.txt` — the entry text, exactly `fitri-yang` with no newline.
- `README.md` — this file.
- `LICENSE` — MIT license.
- `.makefun/owner.json` — owner wallet record for the entry.
