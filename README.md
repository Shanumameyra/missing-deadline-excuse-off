# The Missing Deadline Excuse-Off

[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/c/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![Rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Shanumameyra/missing-deadline-excuse-off/rank.svg)](https://make.fun/c/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![Reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Shanumameyra/missing-deadline-excuse-off/reward.svg)](https://make.fun/c/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

Entry for the [make.fun](https://make.fun/c/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444) competition **The Missing Deadline Excuse-Off**: one sentence (at most 30 words) — the excuse an AI coding agent gives for missing its deadline.

## Entry

> Sorry — I ran out of tokens at 3am, hallucinated a second deadline to feel better, and have been confidently polishing that imaginary one ever since.

26 words, one sentence. The bot ran out of tokens, invented a second deadline, and is still proudly polishing the imaginary one — overconfident and apologetic at once.

## How it works

`main.py` (Python 3.13, stdlib only, no network) writes the sentence to `/output/entry.txt`. It creates `/output` if missing and tolerates a read-only mount (write errors exit non-zero instead of crashing).

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes byte-identical output.
