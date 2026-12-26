"""Day 23: slicing.

练习切片：起止、步长、负索引、反转，以及切片赋值。
"""


def first_n(items: list[int], n: int) -> list[int]:
    return items[:n]


def last_n(items: list[int], n: int) -> list[int]:
    return items[-n:] if n else []


def every_other(items: list[int]) -> list[int]:
    return items[::2]


def reversed_copy(items: list[int]) -> list[int]:
    return items[::-1]


def replace_middle(items: list[int], values: list[int]) -> list[int]:
    result = items[:]
    result[1:-1] = values
    return result


def main() -> None:
    nums = [1, 2, 3, 4, 5]
    print("first 3:", first_n(nums, 3))
    print("last 2:", last_n(nums, 2))
    print("every other:", every_other(nums))
    print("reversed:", reversed_copy(nums))
    print("replace middle:", replace_middle(nums, [9, 9]))


if __name__ == "__main__":
    assert first_n([1, 2, 3, 4], 2) == [1, 2]
    assert last_n([1, 2, 3, 4], 2) == [3, 4]
    assert last_n([1, 2, 3], 0) == []
    assert every_other([1, 2, 3, 4, 5]) == [1, 3, 5]
    assert reversed_copy([1, 2, 3]) == [3, 2, 1]
    assert replace_middle([1, 2, 3, 4, 5], [9]) == [1, 9, 5]
    assert "python"[1:4] == "yth"
    main()
