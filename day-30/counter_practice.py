"""Day 30: collections.Counter practice.

Count word frequencies and find the most common words,
using Counter instead of a hand-written dict loop.
"""

from collections import Counter


def word_counts(text):
    """Return a Counter of lowercase words in text."""
    words = text.lower().split()
    return Counter(words)


def top_words(text, n=3):
    """Return the n most common (word, count) pairs."""
    return word_counts(text).most_common(n)


def first_unique_word(text):
    """Return the first word that appears exactly once, or None."""
    counts = word_counts(text)
    for word in text.lower().split():
        if counts[word] == 1:
            return word
    return None


if __name__ == "__main__":
    sample = "the cat sat on the mat the cat slept"
    assert word_counts(sample)["the"] == 3
    assert word_counts(sample)["cat"] == 2
    assert top_words(sample, 2) == [("the", 3), ("cat", 2)]
    assert first_unique_word(sample) == "sat"
    assert first_unique_word("a a b b") is None
    assert word_counts("") == Counter()
    print("Day 30 counter practice: all tests passed")
    print(top_words(sample))
