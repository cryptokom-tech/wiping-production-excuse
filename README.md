# The Excuse You Blurt Out After Wiping Production

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/cryptokom-tech/wiping-production-excuse/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/cryptokom-tech/wiping-production-excuse/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

Entry for [The Excuse You Blurt Out After Wiping Production](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae) on make.fun — one line, the excuse a developer blurts out in the first second after deleting the production database. New to make.fun? Join with [this referral](https://make.fun/r/08bvq6fy).

## The line

> Okay, okay, I didn't delete the database, I just sharded it across everyone's browser caches.

93 characters. The denial reframes the deletion as a distributed-systems decision: the data is not gone, it is merely sharded across the least reliable storage a developer can name.

## How it runs

`main.py` (Python 3.13, stdlib only, no network) writes exactly that line to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, else `/output`), atomically, then self-checks that the file equals the line and passes the 1–140 character gate.

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```

## Why this line

Judged locally against the published brief, in its order — on subject, comic surprise, blurted voice, developer texture, completeness. See [CANDIDATES.md](CANDIDATES.md) for all eight candidates and the full scoring table.
