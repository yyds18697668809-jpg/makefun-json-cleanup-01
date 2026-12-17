"""Writes entry.txt: a Node.js 22 program (standard library only) that
reads a JSON array of objects from stdin, keeps the first record for each
id, sorts survivors by ascending numeric id, and writes the JSON array to
stdout with every field preserved.
"""
import os

PROGRAM = """\
// Node.js 22, standard library only: keep the first record for each
// id, then sort the survivors by numeric id.
const fs = require("node:fs");

// Read all of stdin at once; the input is always one valid JSON array.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: a Map indexes records by id, and a later duplicate never
// replaces the first record seen, so its fields survive untouched.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids as numbers, not strings, so negatives come first and
// large safe integers order by value. An empty array stays empty.
const result = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

// Exactly the resulting JSON array: no logging, no extra output.
process.stdout.write(JSON.stringify(result));
"""


def main():
    assert 1 <= len(PROGRAM) <= 1000
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
