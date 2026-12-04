"""Day 4: binary search.

在已排序列表中用二分查找定位目标值，返回下标，未找到返回 -1。
"""


def binary_search(sorted_list: list[int], target: int) -> int:
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main() -> None:
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for target in [23, 2, 91, 7]:
        print(f"{target}: {binary_search(numbers, target)}")


if __name__ == "__main__":
    assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23) == 5
    assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 2) == 0
    assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 91) == 9
    assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 7) == -1
    assert binary_search([], 1) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 6) == -1
    main()
