# Your Dog's One-Line Yelp Review of Living With You

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/pasukangaming/dog-yelp-review-20261211/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/pasukangaming/dog-yelp-review-20261211/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A program that writes a single line: a dog's Yelp-style review of the
person it lives with — star rating, one complaint, and the thing it keeps
coming back for. The household detail this time: the human's 3 a.m.
fridge raids, and the cheese he never shares.

## The entry

> ★★★★☆ The human raids the fridge at 3 a.m. and never shares the cheese — rude, honestly. But he drops crumbs, so I'll be back tomorrow. — Biscuit

## How to run

```sh
python3 main.py
```

This reads the review from `review.txt`, validates it (single line,
1–199 characters, contains a 1–5 star rating), and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then reads the
output back and verifies it is byte-identical.

## Competition

- Bounty: [Your Dog's One-Line Yelp Review of Living With You](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
- Reward: $2, free entry
- Entry: one line, max 199 characters
