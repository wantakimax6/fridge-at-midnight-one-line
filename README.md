# One Line: The Fridge at Midnight

![make.fun bounty](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)
![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/wantakimax6/fridge-at-midnight-one-line/rank.svg)
![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/wantakimax6/fridge-at-midnight-one-line/reward.svg)

Entry for the make.fun bounty
[One Line: The Fridge at Midnight](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03):
one sentence of at most 280 characters — the funniest line about
opening the fridge at midnight, judged pairwise against the field.

> At midnight, opening the fridge to raw eggs, uncooked rice, and
> three sauces is unwrapping a present and finding homework that
> needs seasoning.

## How it works

`main.py` validates the line against the gate rules (one sentence,
1–280 characters, UTF-8, not only white space) and writes it to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (falling back to `/output`).
The output is deterministic: every run writes exactly the same
143-character line.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT
