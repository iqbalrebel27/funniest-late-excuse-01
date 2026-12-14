# The Funniest One-Line Late Excuse

[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/iqbalrebel27/funniest-late-excuse-01/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/iqbalrebel27/funniest-late-excuse-01/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

A tiny program that writes one single-sentence excuse for being late to
`entry.txt`: an apology-shaped opening, one specific modern scene (a
self-checkout machine voice), and a single deadpan pivot in the final clause
that re-aims the machine's stock phrase at the speaker. No traffic, alarm,
cat or GPS cliches; the joke lands on the speaker, so it stays good-natured.
The text is validated in code against the bounty gate (UTF-8, 1-160
characters, one line, one sentence) before it is written.

## Run

```sh
python3 main.py
cat output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
