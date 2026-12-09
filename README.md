# The One-Sentence Debugging Rule

[![make.fun · debugging-rule](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=debugging-rule)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/wx123ai/debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=debugging-rule)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/wx123ai/debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=debugging-rule)

A single sentence for the [make.fun bounty](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed): a debugging rule for developers and AI coding agents that names one real trap — flaky, sometimes-only bugs — and hands over a concrete move to turn the flake into a reproducible failure.

> When a bug only appears sometimes, freeze one variable at a time — starting with time, randomness, and shared state — until the flake becomes a failure you can reproduce on demand.

## How to run

```bash
python3 main.py   # writes entry.txt under $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.py` only uses the standard library: no network calls, no clock
reads, no randomness. Two runs produce byte-identical output, and
`main.py` checks the entry against the gate (one line, one sentence,
1–200 characters) before writing, then reads the file back to confirm
what landed on disk matches. The verification steps are in `TEST.md`.
