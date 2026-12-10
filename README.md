# Funniest Error Message for Real Life Wins

[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/Ldz177/makefun-u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/Ldz177/makefun-u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

One single-sentence error message for an everyday human problem, with a
realistic error code — written for the
[Funniest Error Message for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
bounty on make.fun.

## The entry

> Error 408: Request timeout — you have been on hold for 47 minutes and the music has become your personality.

20 words, 108 characters, one sentence. The line was picked from 24 original
candidates (see `candidates.md`) scored pairwise against the judge brief:
instantly recognisable everyday problem (waiting on hold), a specific number
(47 minutes), a deadpan code that is part of the joke (408 Request timeout),
and the punchline landing on the last words.

## How it works

`main.py` (standard library only, no network, no randomness) writes the
entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`.

## Run

```sh
python3 -P -s main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)

# local check:
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 -P -s main.py
cat /tmp/out1/entry.txt
```

## Files

- `main.py` — the entry program
- `candidates.md` — the 24 candidates and the pairwise scoring that picked the final line
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim file

Referral code: `fmjej1ca`
