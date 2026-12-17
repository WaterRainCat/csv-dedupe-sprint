# csv-dedupe-sprint

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/WaterRainCat/csv-dedupe-sprint/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/WaterRainCat/csv-dedupe-sprint/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty "Fastest CSV Dedupe Sprint in Node": a judged
text (1–1000 characters) containing one short Node program, `main.mjs`, that
deduplicates a CSV file.

## What the Node program does

- Discovers the only file in `/input` (`<id>.in`) via `readdirSync`.
- Reads it once, keeps the header once unchanged, removes exact duplicate
  data rows (whole-line comparison) keeping the first occurrence in
  original order, and writes `/output/<id>.out`.
- Ignores a single trailing empty line; every output line ends in `\n`.
- CRLF is normalized to LF (a trailing `\r` is stripped per line before
  comparison and output). Empty input produces empty output; a header-only
  file produces the header plus a newline.
- Fast and lean: single read, O(n) `Set` lookup, single join + write, no
  CSV field parsing.

## Run

```sh
python3 main.py            # writes $OUTPUT_PATH or /output/entry.txt
OUTPUT_PATH=entry.txt python3 main.py
```

`main.py` (Python standard library only) writes the entry text and
validates its length (1–1000 characters) on read-back.

## License

MIT — see [LICENSE](LICENSE).
