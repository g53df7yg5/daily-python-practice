"""Day 29: itertools.

The ``itertools`` module builds small, lazy iterators that compose
well: ``chain`` joins iterables without copying them into one list,
``islice`` takes a slice of any iterator (even an endless one),
``accumulate`` yields running totals, and ``groupby`` groups
consecutive equal keys. Nothing is computed until it is consumed,
so these helpers stay cheap on large or unbounded inputs.
"""

from itertools import accumulate, chain, groupby, islice


def flatten(groups):
    """Flatten one level of nesting, lazily, via chain.from_iterable."""
    return list(chain.from_iterable(groups))


def first_n(iterable, n):
    """Return the first ``n`` items of any iterable, endless included."""
    if n < 0:
        raise ValueError("n must be non-negative")
    return list(islice(iterable, n))


def running_totals(numbers):
    """Return running totals: result[i] is sum(numbers[:i + 1])."""
    return list(accumulate(numbers))


def count_consecutive(values):
    """Run-length encode consecutive duplicates as (value, count) pairs.

    ``groupby`` only groups neighbours, so [1, 1, 2, 1] keeps the last
    1 as its own run instead of merging it with the first two.
    """
    return [(value, len(list(run))) for value, run in groupby(values)]


def _count_up_from(start):
    """An endless counter, used to show islice never over-consumes."""
    value = start
    while True:
        yield value
        value += 1


if __name__ == "__main__":
    # chain.from_iterable flattens one level; empty groups are fine.
    assert flatten([[1, 2], [], [3], [4, 5]]) == [1, 2, 3, 4, 5]
    assert flatten([]) == []
    assert flatten(["ab", "cd"]) == ["a", "b", "c", "d"]

    # islice works on a finite iterable and stops early on endless ones.
    assert first_n([10, 20, 30, 40], 2) == [10, 20]
    assert first_n([10, 20], 5) == [10, 20]
    assert first_n(_count_up_from(7), 4) == [7, 8, 9, 10]
    assert first_n(_count_up_from(0), 0) == []
    try:
        first_n([1], -1)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass

    # accumulate yields each partial sum, matching manual running totals.
    assert running_totals([3, -1, 4, 1]) == [3, 2, 6, 7]
    assert running_totals([]) == []
    assert running_totals([5]) == [5]

    # groupby run-length encoding keeps non-consecutive repeats apart.
    assert count_consecutive([1, 1, 2, 2, 2, 1]) == [(1, 2), (2, 3), (1, 1)]
    assert count_consecutive("aaabcc") == [("a", 3), ("b", 1), ("c", 2)]
    assert count_consecutive([]) == []

    print("flattened:", flatten([[1, 2], [], [3]]))
    print("first 4 from 7:", first_n(_count_up_from(7), 4))
    print("running totals:", running_totals([3, -1, 4, 1]))
    print("runs:", count_consecutive([1, 1, 2, 2, 2, 1]))
    print("All tests passed.")
