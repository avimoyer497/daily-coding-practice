"""Day 2: Palindrome check.

A palindrome reads the same forwards and backwards. This module checks
strings (ignoring case and non-alphanumeric characters) and integers.

Run: python3 day-02/palindrome.py
"""


def is_palindrome(text: str) -> bool:
    """Return True if `text` is a palindrome, ignoring case and punctuation."""
    cleaned = "".join(ch for ch in text.lower() if ch.isalnum())
    return cleaned == cleaned[::-1]


def is_palindrome_number(n: int) -> bool:
    """Return True if the decimal digits of `n` read the same both ways."""
    if n < 0:
        return False
    return is_palindrome(str(n))


def main() -> None:
    examples = [
        "racecar",
        "A man, a plan, a canal: Panama",
        "hello",
        "No 'x' in Nixon",
        "12321",
    ]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")
    for number in (121, 123, 1001, -121):
        print(f"{number}: {is_palindrome_number(number)}")


if __name__ == "__main__":
    assert is_palindrome("racecar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("No 'x' in Nixon")
    assert is_palindrome("")
    assert is_palindrome("a")
    assert not is_palindrome("hello")
    assert not is_palindrome("python")
    assert is_palindrome_number(121)
    assert is_palindrome_number(1001)
    assert not is_palindrome_number(123)
    assert not is_palindrome_number(-121)
    main()
