# Day 2: Palindrome Check

Check whether a string or an integer reads the same forwards and backwards.
For strings, case and non-alphanumeric characters (spaces, punctuation) are
ignored, so `"A man, a plan, a canal: Panama"` counts as a palindrome.

## Run

```bash
python3 day-02/palindrome.py
```

## How it works

- `is_palindrome(text)`: lowercases the text, keeps only alphanumeric
  characters, then compares the result with its reverse.
- `is_palindrome_number(n)`: negative numbers are never palindromes;
  otherwise it checks the decimal digits the same way.

## Self-test

The script asserts that `"racecar"`, `"A man, a plan, a canal: Panama"`,
`"No 'x' in Nixon"`, `""` and `"a"` are palindromes, that `"hello"` and
`"python"` are not, and that `121` and `1001` are palindromic numbers while
`123` and `-121` are not, before printing the examples.
