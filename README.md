[![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd) [![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/kampungamanah/life-review-b34/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd) [![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/kampungamanah/life-review-b34/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)

# Funniest One-Line Review of Your Own Life in 2026

> 2/5: 11 months, 300 AI videos, 0 viral, yet somehow my landlord renewed me.

75 characters, inside the 1–200 character gate and under the 80-character
winner benchmark. Seven counted specifics: the 2/5 star rating, 11 months,
300 videos, 0 viral, plus the named details AI, viral, and landlord. The
contrast pivot ("yet somehow") opens the final clause, so the punchline —
being renewed like a subscription nobody wanted — lands last.

## How it works

`main.py` (Python stdlib only) drafts 14 original candidate lines and scores
each in-program: concrete specifics found by regex (numbers, star ratings,
named 2026 details), a contrast pivot in the final clause, review voice
(rating / "would not recommend" / "no refund" / "renewed"), and economy
(shorter scores higher, over 80 characters is penalised). It prints the full
ranked table, asserts the winner is ≤80 chars with ≥3 specifics and a
final-clause contrast, then writes it to `/output/entry.txt`
(falling back to `./output/entry.txt`).

Top of the ranked table from the verified run:

| score | chars | specifics | turn | voice | line |
|------:|------:|----------:|:----:|------:|------|
| 31.80 | 75 | 7 | yes | 2 | 2/5: 11 months, 300 AI videos, 0 viral, yet somehow my landlord renewed me. |
| 30.00 | 65 | 6 | yes | 1 | 2/5: 12 months of hustle, 0 savings, but my excuses got promoted. |
| 29.04 | 73 | 6 | yes | 1 | 2/5: 365 days, 3 jobs, 0 savings, but my screen time hit a personal best. |
| 28.92 | 74 | 6 | yes | 1 | 2/5: 200 applications, 3 replies, 0 offers, yet my inbox stayed confident. |

The contrast check reads the final clause (text after the last comma), so a
pivot buried in the setup earns nothing — that revision lifted the 365-days
line from 23.04 to 29.04 once its "but" was correctly seen opening the
punchline clause, while the winner held first place at 31.80.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Deterministic: repeated runs produce byte-identical output and exit 0.
