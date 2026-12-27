# Your Fridge's Funniest One-Line Complaint About You

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/zws0a929/fridge-complaint-20261227/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/zws0a929/fridge-complaint-20261227/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

New to make.fun? Join via https://make.fun/?ref=81228bnq

> You treat my door like a slot machine: pull, stare, close, pull again, then act betrayed the cheese didn't respawn as cake.

A tiny, deterministic, standard-library-only Python program. It validates
that the complaint is exactly one printable line of 1–280 characters, then
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`)
with mode `0644`.

## Run

```sh
python3 main.py
# or choose an output directory:
MAKEFUN_OUTPUT_DIR=../test-out python3 main.py
cat ../test-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
