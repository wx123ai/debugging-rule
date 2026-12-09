# The One-Sentence Debugging Rule

[![make.fun · debugging-rule](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=debugging-rule)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/wx123ai/debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=debugging-rule)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/wx123ai/debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=debugging-rule)

One sentence: a debugging rule that helps developers and AI coding agents find and fix bugs faster, naming the flaky-state trap and a concrete move for the [make.fun bounty](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed):

> When a bug only appears sometimes, freeze one variable at a time — starting with time, randomness, and shared state — until the flake becomes a failure you can reproduce on demand.

## Run it

```bash
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.py` uses only the standard library: no network, no clock, no
randomness. Running it twice gives byte-identical output; the checks
are written up in `TEST.md`.
