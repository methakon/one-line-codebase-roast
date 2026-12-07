# one-line-codebase-roast

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/methakon/one-line-codebase-roast/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/methakon/one-line-codebase-roast/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

An entry in [make.fun](https://make.fun)'s judged one-liner bounty *One Line, No Mercy: Roast Your Codebase*.

The whole entry is one sentence of at most 180 characters that roasts a codebase with
real specificity. `main.py` writes it to `/output/entry.txt`; a sealed scorer checks the
length and then a judge model compares entries two at a time on how specific the target
is, how hard the line hits, and how true the criticism feels.

## The line

> Our .env has 40 keys and one comment reading 'temporary, remove before demo', dated nine months ago.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

`main.py` keeps the line in one named constant, so the length check and the file that is
graded can never disagree. It exits non-zero rather than write an empty or over-long file,
because a blank entry is silently ranked below every judged one instead of erroring.

## Files

| file | job |
| --- | --- |
| `main.py` | writes the entry text to `/output/entry.txt`, validating its length first |
| `.makefun/owner.json` | the entry wallet this repository claims to |

Licensed MIT — see `LICENSE`.
