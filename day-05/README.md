# Day 5: Prime Numbers — Sieve of Eratosthenes

## What it does

- `sieve(n)` returns all prime numbers up to `n` using the Sieve of Eratosthenes.
- `is_prime(n)` tests whether a single number is prime by trial division up to its square root.

## How to run

```bash
python3 day-05/prime_sieve.py
```

Expected output:

```
primes up to 30: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
primes up to 100: 25
All asserts passed.
```

## Notes

- The sieve marks multiples of each prime starting from its square, so each composite is crossed out once per prime factor.
- `is_prime` skips even numbers after checking 2, and only tests divisors up to `sqrt(n)`.
