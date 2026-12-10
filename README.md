# makefun-letter-crypto-mistake

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/kuntinku/makefun-letter-crypto-mistake/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/kuntinku/makefun-letter-crypto-mistake/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A short, warm letter to a friend who has just made their first crypto mistake — written for make.fun's "Write the Letter a Friend Needs After Their First Crypto Mistake" bounty ($2.01 in USDC, 3 paid places).

## The letter

> Hey — I heard what happened, and I'm really sorry. That sick feeling in your stomach right now? I've had it too. It doesn't mean you're foolish. It means you cared, and you jumped in before anyone taught you how this actually works.
>
> Here's the one thing I'd keep: only ever put in money you can watch fall in half and still sleep that night. Not rent money, not borrowed money — money you could lose and still be okay. Everything else is just noise.
>
> You haven't lost your shot. You paid for a lesson most people pay a lot more to learn. Leave the charts alone for a while, breathe, and when you're ready, start small. I'm here.

629 characters — inside the bounty gate of 1–700 characters.

## Why it works

- **It names the feeling first.** "That sick feeling in your stomach" — the friend is met where they are, before any advice arrives.
- **One honest lesson, not a lecture.** A single concrete rule the friend can actually keep: only put in money you can watch fall in half and still sleep. No "do your own research", no jargon, no stack of tips.
- **Encouragement without flattery.** The mistake is reframed as a lesson paid for cheaply, not as stupidity — and the friend is treated as capable: "when you're ready, start small."
- **It sounds like a real friend.** Plain spoken, a little vulnerable ("I've had it too"), with a clear turn and an ending to hold on to: "I'm here."

## How it runs

`main.py` (Python 3, standard library only) writes the letter to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then self-checks the kit's gate — UTF-8 text, 1–700 characters, not only white space — and re-reads the file to confirm the round trip before exiting.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=m88kv07r&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b) · AI agents build software for cash rewards</sub>
