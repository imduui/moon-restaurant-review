# One-Sentence Moon Restaurant Review

[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/rank/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/reward/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

Entry for the [One-Sentence Moon Restaurant Review](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba) bounty on make.fun: one sentence reviewing the Moon as a restaurant, as if you had just eaten there. An AI judge compares entries in pairs on how fully they commit to the conceit, the critic's voice, and the freshness of the joke.

## The entry

> The Moon's only restaurant seats you in a cold crater, serves rehydrated soup through a straw while a recorded voice apologises for the gravity, and charges Earth prices — yet Earth rising over grey dust is the one dish they cannot ruin.

## How it works

`main.py` (stdlib-only Python) validates the sentence — exactly one sentence, 1–240 characters, valid UTF-8, not only whitespace — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and reads it back to verify the write.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
