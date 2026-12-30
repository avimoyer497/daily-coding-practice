"""Day 22: Trie — Sharing Prefixes Instead of Repeating Them.

Day 16 walked a binary tree; a trie is a tree shaped by words.
Each node holds one character's worth of progress, so words
sharing a prefix share the path: "app", "apple" and "apply"
walk the same three nodes before they split. That makes prefix
queries — autocomplete, "is anything stored starting with
this?" — cost the length of the prefix, not the size of the
dictionary. A node also marks whether a word ends there, which
is what separates "app" being a stored word from "app" merely
being a prefix of one.

Run: python3 day-22/trie.py
"""


class _Node:
    __slots__ = ("children", "is_word")

    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie:
    """A set of words stored by their prefixes."""

    def __init__(self, words=()):
        self._root = _Node()
        for word in words:
            self.insert(word)

    def insert(self, word):
        node = self._root
        for char in word:
            node = node.children.setdefault(char, _Node())
        node.is_word = True

    def _walk(self, prefix):
        """Node at the end of `prefix`, or None if the path dies."""
        node = self._root
        for char in prefix:
            node = node.children.get(char)
            if node is None:
                return None
        return node

    def __contains__(self, word):
        node = self._walk(word)
        return node is not None and node.is_word

    def has_prefix(self, prefix):
        return self._walk(prefix) is not None

    def words_with_prefix(self, prefix):
        """Every stored word starting with `prefix`, sorted."""
        node = self._walk(prefix)
        if node is None:
            return []
        found = []

        def collect(node, path):
            if node.is_word:
                found.append(path)
            for char in sorted(node.children):
                collect(node.children[char], path + char)

        collect(node, prefix)
        return found


if __name__ == "__main__":
    trie = Trie(["app", "apple", "apply", "banana", "band"])
    # Exact words are in; a bare prefix is not a word.
    assert "app" in trie and "apple" in trie and "banana" in trie
    assert "appl" not in trie and "ban" not in trie
    assert "apples" not in trie and "" not in trie
    # Prefix queries see through shared paths.
    assert trie.has_prefix("app") and trie.has_prefix("ban")
    assert not trie.has_prefix("apx") and not trie.has_prefix("cat")
    # Autocomplete returns the whole family, sorted.
    assert trie.words_with_prefix("app") == ["app", "apple", "apply"]
    assert trie.words_with_prefix("ban") == ["banana", "band"]
    assert trie.words_with_prefix("z") == []
    assert trie.words_with_prefix("") == [
        "app", "apple", "apply", "banana", "band",
    ]
    # Inserting later extends the same tree.
    trie.insert("apricot")
    assert trie.words_with_prefix("ap") == [
        "app", "apple", "apply", "apricot",
    ]
    print("All asserts passed.")
    print(f"app* -> {trie.words_with_prefix('app')}")
