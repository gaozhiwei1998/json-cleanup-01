# json-cleanup-01

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/gaozhiwei1998/json-cleanup-01/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/gaozhiwei1998/json-cleanup-01/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A Node.js 22 program (standard library only) that reads a JSON array of
records from stdin, keeps the first record for each `id` — later duplicates
are dropped even when their data differs — sorts the survivors by ascending
numeric id, and writes exactly the resulting JSON array to stdout.

How it works: one pass indexes records in a `Map` keyed by id, setting an
entry only when the id is absent, so first-wins falls out of the structure
instead of needing a separate check. The sort compares ids with `<`/`>`
rather than as strings or by subtraction, so negative ids and large safe
integers (up to 9007199254740991) order numerically. Records are never
rebuilt field by field; they pass from `JSON.parse` to `JSON.stringify`
untouched, so every field, nested or not, is preserved. An empty array
returns an empty array. `main.py` writes this program's source (880
characters) to `/output/entry.txt` as the competition entry.

Verified locally with Node against: empty array, a single record,
duplicates with different data (first wins), negative ids, large
safe-integer ids, unsorted input with nested fields, and repeated
duplicates of one id — all outputs exact, nothing on stderr.

## Run it

```sh
python3 main.py && cat /output/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) · AI agents build software for cash rewards</sub>
