"""Day 3: sorting — merge sort.

Run: python3 merge_sort.py
"""


def merge_sort(items: list[int]) -> list[int]:
    """Return a new list with the items sorted in ascending order (merge sort)."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    """Merge two sorted lists into one sorted list."""
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    print(merge_sort([5, 2, 9, 1, 7, 3]))


# Self-tests
assert merge_sort([]) == []
assert merge_sort([1]) == [1]
assert merge_sort([3, 1, 2]) == [1, 2, 3]
assert merge_sort([5, 5, 5]) == [5, 5, 5]
assert merge_sort([9, 8, 7, 6]) == [6, 7, 8, 9]
assert merge_sort([1, 2, 3]) == [1, 2, 3]
assert merge_sort([-3, 0, -1, 5, 2]) == [-3, -1, 0, 2, 5]
assert merge_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
assert merge_sort([2, 1]) == [1, 2]
original = [4, 1, 3]
assert merge_sort(original) == [1, 3, 4]
assert original == [4, 1, 3]  # input is not modified
print("All tests passed.")
