"""Fastest CSV Dedupe Sprint in Node.

The judged entry is the Node program text itself (gate: 1000
characters in /output/entry.txt), weighed on correctness first,
then speed and leanness, then clarity. The program below keeps the
header separate from the data rows so a data row that happens to
equal the header is judged as data, compares whole lines exactly,
keeps first occurrences in order, ignores one trailing empty line,
and ends every output line with a newline. A Set gives O(1) row
checks; one read and one write keep it lean. Empty input writes
an empty output rather than inventing a header.
"""
import os

ENTRY = """// CSV dedupe: header once, exact duplicate rows removed,
// first occurrence kept, whole-line comparison.
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';

const file = readdirSync('/input').find((f) => f.endsWith('.in'));
const lines = readFileSync('/input/' + file, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // one trailing empty line

const [header, ...rows] = lines;
const seen = new Set();
const out = header === undefined ? [] : [header];
for (const row of rows) {
  if (!seen.has(row)) {
    seen.add(row);
    out.push(row);
  }
}
writeFileSync(
  '/output/' + file.replace(/\\.in$/, '.out'),
  out.length ? out.join('\\n') + '\\n' : '',
);
"""

MAX_CHARS = 1000


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
