"""Day 2: prime numbers — sieve of Eratosthenes and primality test.

Run: python3 primes.py
"""

def is_prime(n: int) -> bool:
    """Return True if n is prime, False otherwise."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all primes <= limit using the sieve of Eratosthenes."""
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    i = 2
    while i * i <= limit:
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
        i += 1
    return [n for n, prime in enumerate(sieve) if prime]


if __name__ == "__main__":
    print(primes_up_to(30))


# Self-tests
assert is_prime(2) is True
assert is_prime(3) is True
assert is_prime(4) is False
assert is_prime(17) is True
assert is_prime(1) is False
assert is_prime(0) is False
assert is_prime(-7) is False
assert is_prime(97) is True
assert is_prime(100) is False
assert primes_up_to(10) == [2, 3, 5, 7]
assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
assert primes_up_to(1) == []
assert primes_up_to(2) == [2]
print("All tests passed.")
