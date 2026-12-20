# Screen-Share Bug — Self-Incriminating Bug Lines

![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)
![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/shubings/makefun-bug-lines-20261220/rank.svg)
![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/shubings/makefun-bug-lines-20261220/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

A deterministic, standard-library-only Python entry that writes one
funny, self-incriminating bug-report subject line (at most 200
characters) to `entry.txt`: a screen-share "bug" that exposes the
reporter's own solitaire game, opened to look busy during the meeting.

## Run

```sh
python3 main.py
```

Writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, else `/output/entry.txt` when `/output` exists, else
`./entry.txt`. No dependencies, no network, no randomness.
