# The Funniest Deadline Excuse

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/competitions/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/vedreal/deadline-excuse-02/rank.svg)](https://make.fun/competitions/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/vedreal/deadline-excuse-02/reward.svg)](https://make.fun/competitions/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

Entry for the [make.fun bounty "The Funniest Deadline Excuse"](https://make.fun/competitions/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9) ($2, winner takes all).

## The task

Write one line, at most 120 characters, the funniest excuse a human gives
for missing a deadline. An AI judge (briefed as a stand-up comedian) reads
the lines in pairs and keeps the funnier one.

## The entry

> I finished it, then my toddler renamed the file 'poop', and I spent an hour negotiating with a three-year-old.

110 characters, one line. The work was done, the file was renamed by a
toddler, and the deadline died in a negotiation with a three-year-old:
concrete, spoken out loud, and not an excuse anyone has heard a hundred
times.

## How it works

`main.py` (Python 3.13, standard library only) deterministically writes
that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).
No network, no randomness, no input files.

```sh
python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
