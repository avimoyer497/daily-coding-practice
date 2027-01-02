# Day 25: Edit Distance — How Far Apart Are Two Strings?

The Levenshtein distance between two strings is the fewest
single-character edits (insert, delete, substitute) that turn one
into the other — the number behind spell-checkers and fuzzy search.

## Idea

Dynamic programming over prefixes: `dp[i][j]` is the distance
between the first `i` characters of `a` and the first `j` of `b`.
Each cell takes the cheapest of its three neighbours — delete
(from above), insert (from the left), and substitute-or-match
(from the diagonal, free when the characters already agree). The
first row and column are the base cases: building a string from
nothing costs one insertion per character. It is Day 18's
coin-change idea in two dimensions: solve every smaller prefix
pair once and reuse the answers, for O(len(a) × len(b)) time.

## Run

```bash
python3 day-25/edit_distance.py
```

Expected output: `All asserts passed.` plus the classic
kitten → sitting distance of 3.

## Files

- `edit_distance.py` — `edit_distance(a, b)`; asserts cover the
  kitten/sitting example, identical and empty strings, one edit of
  each type, and symmetry (`distance(a, b) == distance(b, a)`).
