# Day 22: Trie — Sharing Prefixes Instead of Repeating Them

Store words by their prefixes, so autocomplete and prefix
queries cost the length of the prefix, not the size of the
dictionary.

## Idea

Day 16 walked a binary tree; a trie is a tree shaped by words.
Each node is one character of progress, so "app", "apple" and
"apply" share the same three nodes before splitting. A node
also marks whether a word ends there — that flag is what
separates "app" being a stored word from "app" merely being a
prefix of one, so `__contains__` and `has_prefix` can give
different answers for the same string.

## Run

```bash
python3 day-22/trie.py
```

Expected output: `All asserts passed.` plus the `app*`
autocomplete family.

## Files

- `trie.py` — `Trie` with `insert`, `__contains__`,
  `has_prefix` and `words_with_prefix`; asserts cover exact
  words vs bare prefixes, dead-end prefixes, sorted
  autocomplete (including the empty prefix listing everything),
  and inserting into an existing tree.
