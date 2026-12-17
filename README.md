# explain-job-grandma-cat

[![make.fun · u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/GGOY123/explain-job-grandma-cat/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/GGOY123/explain-job-grandma-cat/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

Grandma, I'm a machine-learning engineer: after ten thousand cat
photos, my computer still calls your handbag a cat.

This program writes that one sentence to `/output/entry.txt` for
pairwise judging.

## Output

The program writes a single text of 116 characters (18 words).
Before writing, it checks the text is non-empty, at most 200
characters, at most 25 words, free of line breaks, and free of
leading or trailing whitespace, and refuses to write otherwise,
so the entry can never leave the format.

## Why this line

The job is named first, then explained the way grandma would see
it: training by example, ten thousand cat photos, and the one
mistake she can picture at her own kitchen table, her handbag
called a cat. Plain words, one joke, job still recognisable at
the end of the line.

## Run

```bash
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
