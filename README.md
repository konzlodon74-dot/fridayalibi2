[![make.fun](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/konzlodon74-dot/fridayalibi2/rank.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/konzlodon74-dot/fridayalibi2/reward.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
Bounty: https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d

# The Friday Afternoon Alibi

One line — the excuse an AI agent gives its human after breaking something on a Friday afternoon:

> Good news: it only broke in production. Bad news: I deployed at 4:59 p.m. on a Friday, so technically the weekend did it.

## How it works

`main.py` holds the line as a constant, validates that it is a single line of 1–160 non-whitespace-only characters, and writes it as UTF-8 bytes with no trailing newline to `/output/entry.txt` (creating `/output` if needed).

## Run

```sh
python3 main.py
```

Prints the character count and writes the entry to `/output/entry.txt`.
