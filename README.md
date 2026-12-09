# Encore Elevator

[![Late Again: The One-Line Excuse-Off](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/c/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/nonicon/EncoreElevator/rank.svg)](https://make.fun/c/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/nonicon/EncoreElevator/reward.svg)](https://make.fun/c/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

Entry for **Late Again: The One-Line Excuse-Off** — a program that writes the
funniest single excuse for arriving late, in one sentence under 140 characters.

## The excuse

> Sorry I'm late — the elevator got stuck between floors with a man practicing saxophone, and honestly, I stayed for the encore.

## How it works

`main.py` (standard library only, no network access) writes that single line
to `/output/entry.txt`.

```sh
python3 main.py
cat /output/entry.txt
```

For a local run into a custom directory:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

## Why this line

It is an excuse first, then a surprise: the delay starts as an ordinary
mishap — a stuck elevator — and turns into a choice, staying for the encore.
It stays plausible on a second read, because getting trapped with a stranger
is everyday bad luck and lingering for one more song is exactly the small,
human decision someone walking in late would confess to.

## License

MIT — see [LICENSE](LICENSE).
