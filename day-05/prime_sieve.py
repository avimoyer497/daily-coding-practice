"""Day 5: Prime numbers — Sieve of Eratosthenes.

Return all primes up to n, and test whether a single number is prime.
Run: python3 day-05/prime_sieve.py
"""


def sieve(n: int) -> list[int]:
    """Return all prime numbers <= n using the Sieve of Eratosthenes."""
    if n < 2:
        return []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    p = 2
    while p * p <= n:
        if is_prime[p]:
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False
        p += 1
    return [i for i, prime in enumerate(is_prime) if prime]


def is_prime(n: int) -> bool:
    """Return True if n is prime, False otherwise."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


if __name__ == "__main__":
    assert sieve(1) == []
    assert sieve(2) == [2]
    assert sieve(10) == [2, 3, 5, 7]
    assert sieve(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert len(sieve(100)) == 25
    assert sieve(100)[-1] == 97
    assert is_prime(2) and is_prime(97) and is_prime(101)
    assert not is_prime(0) and not is_prime(1)
    assert not is_prime(4) and not is_prime(100)
    assert all(is_prime(p) for p in sieve(100))
    print("primes up to 30:", sieve(30))
    print("primes up to 100:", len(sieve(100)))
    print("All asserts passed.")
