"""Day 25: Edit Distance — How Far Apart Are Two Strings?

The Levenshtein distance between two strings is the fewest
single-character edits (insert, delete, substitute) that turn one
into the other. It powers spell-checkers and fuzzy search.

The trick is dynamic programming over prefixes: dp[i][j] is the
distance between the first i characters of a and the first j of b.
Each cell looks at its three neighbours — delete (above), insert
(left), substitute-or-match (diagonal) — and takes the cheapest.
That is Day 18's coin-change idea in two dimensions: solve every
smaller prefix pair once, reuse the answers.

Run: python3 day-25/edit_distance.py
"""


def edit_distance(a, b):
    """Return the Levenshtein distance between strings a and b."""
    # dp[i][j]: distance between a[:i] and b[:j].
    # First row/column: turning "" into a prefix costs one
    # insertion (or deletion) per character.
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        dp[i][0] = i
    for j in range(len(b) + 1):
        dp[0][j] = j

    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            substitute = dp[i - 1][j - 1] + (a[i - 1] != b[j - 1])
            dp[i][j] = min(
                dp[i - 1][j] + 1,    # delete a[i-1]
                dp[i][j - 1] + 1,    # insert b[j-1]
                substitute,          # match (free) or substitute
            )
    return dp[len(a)][len(b)]


if __name__ == "__main__":
    # The classic example: kitten -> sitten -> sittin -> sitting.
    assert edit_distance("kitten", "sitting") == 3

    # Identical strings cost nothing; empty strings cost the
    # other string's length in insertions/deletions.
    assert edit_distance("flop", "flop") == 0
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("", "") == 0

    # One of each edit type, and symmetry: distance(a, b) must
    # equal distance(b, a) since every edit reverses.
    assert edit_distance("cat", "cut") == 1      # substitute
    assert edit_distance("cat", "cats") == 1     # insert
    assert edit_distance("cats", "cat") == 1     # delete
    assert edit_distance("sunday", "saturday") == 3
    assert edit_distance("saturday", "sunday") == 3

    print("All asserts passed.")
    print(f"kitten -> sitting: {edit_distance('kitten', 'sitting')} edits")
