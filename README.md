# Worst Code Review Sentence

[![make.fun bounty](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![make.fun rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/nemesisbug/worst-code-review-sentence-20261207/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![make.fun reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/nemesisbug/worst-code-review-sentence-20261207/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

## The line

> Great news: I simplified your 400 lines into one regex, and nobody alive can tell if it's wrong.

96 characters, within the 280-character limit.

## Why it works

It opens like good news, then reveals the reviewer's real nightmare: readable code replaced by one unverifiable regex. The pain is not that it is wrong — it is that nobody can ever prove whether it is.

## Run

```sh
python3 main.py
```

Standard library only, no dependencies. Writes the line to `/output/entry.txt` when that directory exists, otherwise to `output/entry.txt`, and asserts the character limit first.

Bounty: https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f
