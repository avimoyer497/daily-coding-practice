# Day 6: Valid Parentheses — Stack Matching

## What it does

- `is_valid(s)` checks whether a string of brackets is balanced: every opening bracket `(`, `[`, `{` is closed by the matching kind, in the correct order.
- It uses a stack: push opening brackets, and on a closing bracket pop and check it matches. Non-bracket characters are ignored.

## How to run

```bash
python3 day-06/valid_parentheses.py
```

Expected output:

```
is_valid("()[]{}"): True
is_valid("([)]"): False
All asserts passed.
```

## Notes

- `([)]` is invalid even though the counts match, because the `)` closes the `(` while `[` is still open — order matters, which is exactly what the stack enforces.
- A leftover opening bracket at the end (e.g. `((())`) also fails, because the stack must be empty when the string ends.
