"""Day 23: LRU Cache — Forgetting the Least Recently Used.

A cache with room for only a few entries has to choose what to
throw away. Least Recently Used bets that whatever was touched
longest ago is the least likely to be needed next, so it is the
one evicted when a new entry arrives at a full cache.

Both operations must stay O(1): a plain dict gives O(1) lookup,
and Python dicts remember insertion order, so re-inserting a key
moves it to the "most recent" end and the first key is always
the eviction candidate. `OrderedDict.move_to_end` does exactly
that bookkeeping.

Run: python3 day-23/lru_cache.py
"""

from collections import OrderedDict


class LRUCache:
    """Fixed-capacity cache; `get` and `put` both count as use."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._entries = OrderedDict()

    def get(self, key, default=None):
        """Return the value and mark `key` most recently used."""
        if key not in self._entries:
            return default
        self._entries.move_to_end(key)
        return self._entries[key]

    def put(self, key, value):
        """Insert or update; evict the LRU entry if over capacity."""
        if key in self._entries:
            self._entries.move_to_end(key)
        self._entries[key] = value
        if len(self._entries) > self.capacity:
            self._entries.popitem(last=False)

    def __contains__(self, key):
        # Checking membership is not a use: order stays untouched.
        return key in self._entries

    def __len__(self):
        return len(self._entries)

    def keys_oldest_first(self):
        return list(self._entries)


if __name__ == "__main__":
    cache = LRUCache(3)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)
    assert cache.keys_oldest_first() == ["a", "b", "c"]

    # Reading "a" rescues it: "b" is now least recently used.
    assert cache.get("a") == 1
    cache.put("d", 4)
    assert "b" not in cache
    assert cache.keys_oldest_first() == ["c", "a", "d"]
    assert cache.get("b") is None
    assert cache.get("missing", -1) == -1

    # Updating an existing key refreshes it without growing.
    cache.put("c", 30)
    assert len(cache) == 3
    assert cache.keys_oldest_first() == ["a", "d", "c"]
    assert cache.get("c") == 30

    # Membership checks do not count as use.
    assert "a" in cache
    cache.put("e", 5)
    assert "a" not in cache
    assert cache.keys_oldest_first() == ["d", "c", "e"]

    # Capacity must be positive.
    try:
        LRUCache(0)
    except ValueError:
        pass
    else:
        raise AssertionError("capacity 0 should raise ValueError")

    print("All asserts passed.")
    print(f"oldest -> newest: {cache.keys_oldest_first()}")
