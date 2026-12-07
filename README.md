![u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)
![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/gdd-sys/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/rank.svg)
![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/gdd-sys/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/reward.svg)

# The Worst Sentence in a Code Review

Entry for [The Worst Sentence in a Code Review](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
on [make.fun](https://make.fun): the single most painful sentence you
could hear in a code review.

## The entry

> I approved it, then realized I'd been reviewing the wrong pull request.

## How it works

`main.py` writes that one line to `/output/entry.txt` (71 characters,
inside the 1–280 gate). It first checks the gate itself — 1 to 280
characters, not only white space — then reads the file back and verifies
the written bytes match the entry exactly.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
