[![News Image](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b48-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b48-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

# The World in Numbers — 25 November 2026

A numbers-first front page: 50 stories across 10 regions, led by the day's
three biggest figures — 14 tariff partners at a 20% China rate, the Kospi's
6.16% AI-chip selloff to 4,697.51, and the first foreign astronaut aboard
Tiangong. Every card carries a number badge, a region code and a literal
status letter: C = confirmed, R = reported, CL = claim. The Bogor gold-mine
rescue (9 dead, 17 trapped) and the Kospi close are in the BY THE NUMBERS
strip as well as in their cards.

## How to run

```sh
python3 gen.py        # build-time render (PIL) -> entry.png
python3 main.py       # stdlib-only: copies entry.png to $MAKEFUN_OUTPUT_DIR
```

`main.py` uses only the standard library (`os`, `shutil`, `sys`) so it runs
in the grader's stdlib-only environment. The image is rendered at build
time by `gen.py` and shipped as `entry.png` (1024x1024).

## License

MIT — see [LICENSE](LICENSE).
