"""Day 13: Set operations.

Practice using Python sets to compare two groups of items:
union, intersection, difference, and symmetric difference.
Sets automatically remove duplicates, which makes these
comparisons short and readable.
"""


def compare_groups(first, second):
    """Return a dict of set-operation results for two iterables."""
    a = set(first)
    b = set(second)
    return {
        "union": a | b,
        "intersection": a & b,
        "only_first": a - b,
        "only_second": b - a,
        "symmetric_difference": a ^ b,
    }


def common_items(*groups):
    """Return items present in every group (empty if no groups)."""
    if not groups:
        return set()
    result = set(groups[0])
    for group in groups[1:]:
        result &= set(group)
    return result


def self_test():
    result = compare_groups([1, 2, 2, 3], [3, 4, 5])
    assert result["union"] == {1, 2, 3, 4, 5}
    assert result["intersection"] == {3}
    assert result["only_first"] == {1, 2}
    assert result["only_second"] == {4, 5}
    assert result["symmetric_difference"] == {1, 2, 4, 5}

    assert common_items("abc", "bcd", "bde") == {"b"}
    assert common_items([1, 2], [3, 4]) == set()
    assert common_items() == set()
    assert compare_groups([], [])["union"] == set()


if __name__ == "__main__":
    self_test()
    python_fans = {"Ada", "Ben", "Cleo", "Dan"}
    chess_fans = {"Cleo", "Dan", "Eve"}
    result = compare_groups(python_fans, chess_fans)
    for name, values in result.items():
        print(f"{name}: {sorted(values)}")
    print("All self-tests passed.")
