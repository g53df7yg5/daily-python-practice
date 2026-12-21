"""Day 18: enumerate and zip.

enumerate() pairs each item with its index, and zip() pairs items
from two or more sequences position by position. Together they avoid
manual index bookkeeping when building numbered pairings.
"""


def numbered_pairs(names, scores):
    """Return ['1. name: score', ...] pairing names with scores.

    zip() stops at the shorter sequence, so extra items in the
    longer one are ignored. Numbering starts at 1 via enumerate().
    """
    return [
        f"{index}. {name}: {score}"
        for index, (name, score) in enumerate(zip(names, scores), start=1)
    ]


def first_index_of(items, target):
    """Return the index of the first occurrence of target, or -1."""
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1


def transpose(rows):
    """Transpose a rectangular list of lists using zip(*rows)."""
    return [list(column) for column in zip(*rows)]


if __name__ == "__main__":
    assert numbered_pairs(["ann", "bob"], [90, 85]) == ["1. ann: 90", "2. bob: 85"]
    assert numbered_pairs(["ann", "bob", "cat"], [90]) == ["1. ann: 90"]
    assert numbered_pairs([], []) == []

    assert first_index_of(["a", "b", "b"], "b") == 1
    assert first_index_of(["a", "b"], "z") == -1
    assert first_index_of([], "a") == -1

    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert transpose([[1]]) == [[1]]

    print(numbered_pairs(["ann", "bob", "cat"], [90, 85, 77]))
    print("All tests passed.")
