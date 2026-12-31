# Day 23: LRU Cache — Forgetting the Least Recently Used

A fixed-capacity cache that evicts whichever entry was touched
longest ago, with O(1) `get` and `put`.

## Idea

When a full cache takes a new entry, something has to go. Least
Recently Used bets that the entry untouched for longest is the
least likely to be needed next. Python dicts remember insertion
order, so `OrderedDict.move_to_end` marks a key as freshly used
and the first key is always the eviction candidate — no scanning,
no timestamps. Both reading and writing count as use; merely
checking membership with `in` does not, which the asserts pin
down explicitly.

## Run

```bash
python3 day-23/lru_cache.py
```

Expected output: `All asserts passed.` plus the surviving keys
from oldest to newest.

## Files

- `lru_cache.py` — `LRUCache` with `get`, `put`, `__contains__`
  and `keys_oldest_first`; asserts cover eviction order, a read
  rescuing an entry from eviction, updates refreshing without
  growing, membership checks not counting as use, and rejecting
  non-positive capacity.
