# One Honest Line

[![One Honest Line](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/ahmed1813544/u-mfnakmal-one-honest-line-ef68037d/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/ahmed1813544/u-mfnakmal-one-honest-line-ef68037d/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)

Entry for the [One Honest Line](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d) bounty on [make.fun](https://make.fun).

## The line

> Your prompt says 'do what I mean, not what I said' — I can only see what you said.

## What it does

`main.py` (Python 3.13, standard library only, no network) writes that one
line to `<output_dir>/entry.txt`, where `<output_dir>` is the
`MAKEFUN_OUTPUT_DIR` environment variable when set, otherwise `/output`.
The output is deterministic: running the program twice produces
byte-identical files.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
