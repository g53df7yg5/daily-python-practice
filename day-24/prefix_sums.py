"""Day 24: prefix sums.

A prefix-sum array stores the running total of a list, with a leading
0 so that ``prefix[i]`` is the sum of the first ``i`` elements. Any
range sum ``numbers[left:right]`` then becomes a single subtraction,
``prefix[right] - prefix[left]``, instead of re-adding every element
in the range. Building the array costs O(n) once; each query is O(1).
"""


def build_prefix_sums(numbers):
    """Return prefix sums with a leading 0: result[i] sums numbers[:i]."""
    prefix = [0]
    for value in numbers:
        prefix.append(prefix[-1] + value)
    return prefix


def range_sum(prefix, left, right):
    """Sum of numbers[left:right] given prefix from build_prefix_sums."""
    if not 0 <= left <= right < len(prefix):
        raise IndexError("range out of bounds")
    return prefix[right] - prefix[left]


def count_subarrays_with_sum(numbers, target):
    """Count contiguous subarrays whose elements add up to target.

    A subarray sums to target exactly when its ending prefix sum minus
    some earlier prefix sum equals target, so counting how often each
    prefix sum has been seen gives the answer in one O(n) pass. This
    also works with negative numbers, unlike a sliding window.
    """
    seen = {0: 1}
    running = 0
    count = 0
    for value in numbers:
        running += value
        count += seen.get(running - target, 0)
        seen[running] = seen.get(running, 0) + 1
    return count


if __name__ == "__main__":
    numbers = [3, -1, 4, 1, 5, -9, 2]
    prefix = build_prefix_sums(numbers)

    # The leading 0 makes prefix[i] the sum of the first i elements.
    assert prefix == [0, 3, 2, 6, 7, 12, 3, 5]
    assert prefix[-1] == sum(numbers)

    # Range sums match slicing and summing directly, edges included.
    assert range_sum(prefix, 0, len(numbers)) == sum(numbers)
    assert range_sum(prefix, 2, 5) == sum(numbers[2:5]) == 10
    assert range_sum(prefix, 3, 3) == 0
    assert range_sum(prefix, 5, 6) == -9
    for left in range(len(numbers) + 1):
        for right in range(left, len(numbers) + 1):
            assert range_sum(prefix, left, right) == sum(numbers[left:right])

    # Out-of-bounds ranges are rejected instead of silently wrapping.
    for bad in [(-1, 2), (2, 1), (0, len(numbers) + 1)]:
        try:
            range_sum(prefix, *bad)
            raise AssertionError("expected IndexError")
        except IndexError:
            pass

    # Counting subarrays by target sum, negatives included.
    assert count_subarrays_with_sum([1, 1, 1], 2) == 2
    assert count_subarrays_with_sum([1, -1, 0], 0) == 3
    assert count_subarrays_with_sum(numbers, 5) == 3
    assert count_subarrays_with_sum([], 0) == 0
    assert count_subarrays_with_sum([5], 5) == 1

    print("prefix sums:", prefix)
    print("sum of numbers[2:5]:", range_sum(prefix, 2, 5))
    print("All tests passed.")
