# Idea

The bounty asks for a judged text (1–1000 chars) containing one short Node
program that deduplicates a CSV: discover `/input/<id>.in`, write
`/output/<id>.out`, header once unchanged, exact duplicate data rows
removed keeping first occurrence and original order, whole-line comparison,
one trailing empty line ignored, newline-terminated output lines.

Design choices, in judging order (correctness, speed/leanness, clarity):

- **Correctness first.** Split the single read on `\n`, pop exactly one
  trailing empty element (so `a\n\n` still keeps one empty data row, while
  `a\n` and `a` agree), seed output with the header without adding it to
  the seen-set (a data row equal to the header is kept once), and join
  with `\n` plus a final `\n` so every output line is terminated.
- **CRLF decision:** strip one trailing `\r` per line before comparison
  and output, normalizing CRLF input to LF. This is consistent for both
  dedupe and output, and is stated in a code comment and the closing line.
- **Empty file:** no header exists, so write a zero-byte output rather
  than inventing a blank header line. Header-only input yields the header
  plus newline, with or without a final newline in the input.
- **Speed/leanness:** one `readFileSync`, O(n) `Set` membership on whole
  lines (no CSV parsing, no hashing of parsed fields), one `join`, one
  `writeFileSync`. `mkdirSync(..., {recursive:true})` makes `/output`
  creation safe whether or not it already exists.
- **Clarity within budget:** short comments mark each spec rule inline;
  a two-sentence closer explains the performance shape and edge cases.
  The text lands around 900 characters, leaving headroom under the cap.

`main.py` is standard-library only, writes to `$OUTPUT_PATH` or
`/output/entry.txt`, then reads the file back and asserts byte equality
and the 1–1000 character limit.
