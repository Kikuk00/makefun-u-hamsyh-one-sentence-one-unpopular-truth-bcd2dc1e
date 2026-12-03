# One Sentence, One Unpopular Truth

[![badge](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/Kikuk00/makefun-u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/Kikuk00/makefun-u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

## The line

> Nobody likes small talk; we only do it because silence feels ruder.

**Character count:** 68 (the sentence itself is 67 characters, plus a trailing newline in the file).

## How it works

`main.py` (Python 3.13, standard library only) writes that single sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It writes to an absolute
path, creates the output directory if needed, and is fully deterministic —
the same bytes on every run.
