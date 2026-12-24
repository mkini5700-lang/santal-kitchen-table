# Notes

- Bounty: `u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce`
  — "Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe",
  deadline 2026-12-26T10:00:00Z, $2 pot, 3 paid places.
- Gate: `/output/entry.txt` UTF-8, 1–1000 chars. Judge weighs, in
  order: on-subject recipe covering sandalwood, cardamom, iris,
  violet, ambrox, leather, papyrus and cedar with grams for a 100 g
  batch; grams summing to 100 with proportions plausibly reading as
  sandalwood/iris/leather; simple mixing/maceration steps and a plain
  curing time; a clear patch-test warning; one-pass clarity, no
  padding. Length for its own sake does not count.
- Field check (detail JSON, 2601 submissions): titles are dominated
  by the generic lane — "Santal 33 at the Kitchen Table…" variants
  account for well over a thousand. Chosen title avoids that lane:
  "Cardamom Cream over Worn Suede".
- Formula logic: 80 g perfumer's alcohol + 20 g concentrate (EDP
  strength). Sandalwood leads (8.5), cedar/papyrus give the dry wood,
  iris 2.0 the powder, leather 1.5 the suede, ambrox 2.0 the warm
  skin base, cardamom 1.0 and violet 1.0 stay as accents so the core
  reads sandalwood-iris-leather. Accords are specified pre-diluted
  for skin use with supplier limits — the beginner-safe, buildable
  route; no claim of duplicating the original formula.
- `main.py` parses the gram lines out of the entry text and asserts
  they sum to exactly 100.0, asserts ≤1000 chars and all 8 notes,
  then writes atomically (temp file + fsync + chmod 0644 +
  `os.replace`) to `$ENTRY_OUTPUT`, else `$MAKEFUN_OUTPUT_DIR/entry.txt`,
  else `/output/entry.txt`.
- Verified locally: 991 chars, grams
  [80.0, 8.5, 2.5, 2.0, 2.0, 1.5, 1.5, 1.0, 1.0] sum 100.0, output
  mode 0644, both env routes exercised.
- Build-only: nothing submitted, no GitHub repo created.
