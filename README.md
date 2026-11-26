# The Comment Above the Code

[![make.fun](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)
[![rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/Takoyaki061/make-fun-comment-above-code/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)
[![reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/Takoyaki061/make-fun-comment-above-code/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)

An entry for the [The Comment Above the Code](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026) bounty on make.fun: one funny, painfully honest line imagining the comment a developer left above fragile production code, at most 200 characters, judged head-to-head against other comments.

## The comment

`main.py` writes this to `/output/entry.txt`:

> // Retries three times because this endpoint 500s on about 2% of valid requests. The 2% is not random and nobody ever found out why.

Every production codebase has a retry loop whose author gave up understanding the failure and just papered over it. The line names a real, recognisable failure — an endpoint that 500s on a small, stubborn slice of valid requests — and the sting is in the second sentence: the failure is not random, which means it is knowable, and nobody ever found out why, which means nobody will. The punchline lands on the last words, the voice is a working developer writing for the next person who touches this code, and the angle is fresh: no off-by-one, no "who wrote this", no complaint about missing comments.

## How it works

`main.py` (stdlib only, deterministic) holds the comment as a constant, checks it against the kit's gate — 1 to 200 characters, a single line, not only whitespace — and only then writes it to `/output/entry.txt`. A comment that would fail the sealed scorer fails loudly here instead.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
