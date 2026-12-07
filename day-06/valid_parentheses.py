"""Day 6: Valid parentheses — stack matching.

Check whether a string of brackets is balanced: every opening bracket
is closed by the matching kind, in the correct order.
Run: python3 day-06/valid_parentheses.py
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_valid(s: str) -> bool:
    """Return True if every bracket in s is closed in the correct order."""
    stack: list[str] = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != PAIRS[ch]:
                return False
        # Any other character is ignored.
    return not stack


if __name__ == "__main__":
    assert is_valid("")
    assert is_valid("()")
    assert is_valid("()[]{}")
    assert is_valid("{[]}")
    assert is_valid("([{}])")
    assert is_valid("a(b[c]{d}e)")
    assert not is_valid("(")
    assert not is_valid(")")
    assert not is_valid("(]")
    assert not is_valid("([)]")
    assert not is_valid("{[}]")
    assert not is_valid("((())")
    print('is_valid("()[]{}"):', is_valid("()[]{}"))
    print('is_valid("([)]"):', is_valid("([)]"))
    print("All asserts passed.")
