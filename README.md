# Sentinel Flush, Prebuilt Short Runs

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/linjiangyu52-coder/fastest-rle-decoder-p991/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/linjiangyu52-coder/fastest-rle-decoder-p991/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A run-length decoder for Python 3.13 that makes one pass over the raw
input bytes: counts accumulate digit by digit, each finished run is a
prebuilt bytes object from a small table (every letter repeated 0..63
times), and a sentinel byte flushes the final run inside the same loop.
No regex, no text decoding, no split allocations. It reads the single
file in `/input` and writes the decoded string plus one newline to the
matching `/output/<id>.out`, falling back to stdin/stdout when run by hand.

## Run it

```sh
echo a3b2c1 | python3 main.py
# aaabbc
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)</sub>
