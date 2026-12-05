"""Day 5: dictionary counting — word frequency.

Run: python3 word_frequency.py
"""

import re


def word_frequency(text: str) -> dict[str, int]:
    """Count how often each word appears in ``text``.

    Words are matched case-insensitively and punctuation is ignored.
    Returns a plain dict mapping each word to its count.
    """
    counts: dict[str, int] = {}
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return counts


def most_common(freq: dict[str, int], n: int) -> list[tuple[str, int]]:
    """Return the ``n`` most frequent words as (word, count) pairs.

    Ties are broken alphabetically so the result is deterministic.
    """
    ranked = sorted(freq.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:n]


if __name__ == "__main__":
    sample = "The cat sat on the mat. The cat slept."
    freq = word_frequency(sample)
    print(freq)
    print(most_common(freq, 2))


# Self-tests
assert word_frequency("") == {}
assert word_frequency("hello") == {"hello": 1}
assert word_frequency("one two one") == {"one": 2, "two": 1}
assert word_frequency("Cat cat CAT") == {"cat": 3}  # case-insensitive
assert word_frequency("hello, world! hello.") == {"hello": 2, "world": 1}
assert word_frequency("a1 a1 b2") == {"a1": 2, "b2": 1}
assert word_frequency("don't stop") == {"don": 1, "t": 1, "stop": 1}
freq = word_frequency("apple banana apple cherry banana apple")
assert freq == {"apple": 3, "banana": 2, "cherry": 1}
assert most_common(freq, 2) == [("apple", 3), ("banana", 2)]
assert most_common(freq, 10) == [("apple", 3), ("banana", 2), ("cherry", 1)]
assert most_common(freq, 0) == []
assert most_common({}, 3) == []
# Ties are broken alphabetically.
assert most_common({"b": 1, "a": 1, "c": 1}, 2) == [("a", 1), ("b", 1)]
print("All tests passed.")
