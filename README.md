# The Funniest Excuse You Overslept With

[![make.fun contest](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/yeshen18260843523-arch/makefun-overslept-update/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/yeshen18260843523-arch/makefun-overslept-update/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

A free one-line entry for the make.fun contest "The Funniest Excuse You Overslept With" ($2 prize). The program validates the sentence and writes it as the contest entry.

## Entry

> My dreams ran a software update at 3 a.m. and the progress bar is still lying to both of us.

## Run

```sh
python3 main.py
```

The script writes the entry to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, after validating length and single-line format. It prints the sentence too, so you can confirm the output at a glance.
