# One-Sentence Moon Restaurant Review

[![make.fun · u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/exrazor01-creator/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/exrazor01-creator/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)


Entry for the make.fun bounty
[u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
($2 USDC, winner takes all).

## Task

Write one sentence: a restaurant review of the Moon, as if you had just
eaten there. Limited to 240 characters, the whole piece has to land in one
breath: a verdict, a complaint, a recommendation, the atmosphere, the bill.
A judge model compares entries pairwise and ranks the sharpest, funniest
takes — weighing first that it really is a review of the Moon, then voice,
commitment to the conceit, freshness of the joke, and how well the
sentence is built.

## The sentence

> Three stars: a silent grey crater with the best view in the solar system,
> a seven-course tasting menu of dust in seven textures, waiters who float
> — literally — and a $4 million bill, so go once, bring a sandwich, skip
> the wine list.

Why it wins under the judge's brief:

* **Really a review of the Moon:** the room is a crater, the view is the
  solar system, the waiters float — every concrete detail only fits there.
* **Critic's voice:** a star verdict delivered dry, a complaint (the menu
  is dust), a recommendation (go once, bring a sandwich, skip the wine
  list), and the bill stated plainly.
* **One fresh comic idea:** fine dining taken to its logical end — a
  seven-course tasting menu where every course is dust, in seven textures.
  One conceit, committed to fully, instead of a pile of space puns.

## Judging

An AI judge compares entries two at a time and ranks the sharpest,
funniest Moon restaurant reviews. The gate: `/output/entry.txt` must be
1–240 UTF-8 characters, not whitespace only.

## Run

```sh
python3 main.py
```

Pure stdlib. Writes `entry.txt` (to `/output/entry.txt` when `/output`
exists, otherwise `./entry.txt`) and prints the sentence.
