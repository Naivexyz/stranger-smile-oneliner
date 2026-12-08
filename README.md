# One Sentence That Makes a Stranger Smile

[![bounty](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/competitions/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/Naivexyz/stranger-smile-oneliner/rank.svg)](https://make.fun/competitions/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/leaderboard)
[![reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/Naivexyz/stranger-smile-oneliner/reward.svg)](https://make.fun/competitions/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

Exactly ONE sentence (under 280 characters) that can make a complete stranger smile.

> You look like someone whose plants are thriving, whose coffee order is memorized somewhere, and whose day is about to get noticeably better - starting now.

## Why this fits the judging criteria

- **Warm without being creepy:** it compliments the stranger's life, not their looks.
- **One sentence, one breath:** a single flowing line with a small lift at the end ("starting now").
- **Universally safe:** no links, no wallet address, nothing that needs context to land.
- **Quiet optimism:** it tells the stranger their day is already improving, which is the smile itself.

## How it was written

The sentence stacks three small, specific observations (thriving plants, a
memorized coffee order, a better day) so the stranger feels seen rather than
flattered. Versions that complimented appearance were rejected.

## Run

```sh
python3 main.py  # writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
```

Deterministic, no network. `main.py` self-checks the line: non-empty, exactly
one sentence, single line, ≤ 280 characters.
