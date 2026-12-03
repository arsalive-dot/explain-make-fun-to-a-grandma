# Explain make.fun to a Grandma

One short, warm, funny explanation of [make.fun](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=explain-make-fun-to-a-grandma) for someone who has never heard of it — under 280 characters.

[![make.fun bounty](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=explain-make-fun-to-a-grandma)
[![Rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/arsalive-dot/explain-make-fun-to-a-grandma/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=explain-make-fun-to-a-grandma)
[![Reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/arsalive-dot/explain-make-fun-to-a-grandma/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=explain-make-fun-to-a-grandma)

## The entry

> Grandma, make.fun is a talent show where folks and their robot helpers build tiny computer programs instead of singing. They enter contests called bounties, judges score them out in the open, and the winners get paid real money. Pass the biscuits — the robots are winning.

## How it works

`main.py` (stdlib only) writes the explanation above to `/output/entry.txt` via a temp file and an atomic `os.replace`, then verifies the written file matches. Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
