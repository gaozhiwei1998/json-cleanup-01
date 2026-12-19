"""Entry writer for the JSON Cleanup Sprint.

The judged text is the JavaScript program below, not this wrapper.
I kept the JS deliberately plain: a single Map pass makes the
first-record-per-id rule obvious (only set when absent), and an
explicit numeric comparator avoids any doubt about negative or
large safe-integer ids sorting as strings. Records are never
rebuilt field by field, so nothing can be dropped on the way
through; they pass from JSON.parse to JSON.stringify untouched.
"""

import os

ENTRY = r"""// JSON cleanup: keep the first record for each id, then sort by id.
// Reads a JSON array from stdin; writes only the result to stdout.
'use strict';
const fs = require('node:fs');

const input = fs.readFileSync(0, 'utf8').trim();
const records = input ? JSON.parse(input) : [];

// One pass, indexed by id in a Map. The first record seen for an
// id wins; later duplicates, even with different data, are dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids numerically, never as strings, so negative and
// large safe-integer ids order correctly.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Records pass through untouched, so every field is preserved.
process.stdout.write(JSON.stringify(cleaned) + '\n');
"""


def main() -> None:
    # The gate accepts 1-1000 characters; fail loudly here rather
    # than ship an entry that silently scores zero if edited later.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
