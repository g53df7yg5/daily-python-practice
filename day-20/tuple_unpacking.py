"""Day 20: tuple unpacking.

练习元组解包：多变量赋值、交换、星号收集、函数多返回值。
"""


def min_max(numbers: list[int]) -> tuple[int, int]:
    return min(numbers), max(numbers)


def first_and_rest(items: list[int]) -> tuple[int, list[int]]:
    first, *rest = items
    return first, rest


def swap(a: int, b: int) -> tuple[int, int]:
    a, b = b, a
    return a, b


def describe_point(point: tuple[int, int]) -> str:
    x, y = point
    return f"x={x}, y={y}"


def main() -> None:
    low, high = min_max([3, 1, 4, 1, 5])
    print("min/max:", low, high)
    print("first/rest:", first_and_rest([10, 20, 30]))
    print("swap:", swap(1, 2))
    print(describe_point((3, 4)))


if __name__ == "__main__":
    assert min_max([3, 1, 4]) == (1, 4)
    assert first_and_rest([10, 20, 30]) == (10, [20, 30])
    assert first_and_rest([7]) == (7, [])
    assert swap(1, 2) == (2, 1)
    assert describe_point((3, 4)) == "x=3, y=4"
    a, b, *c = [1, 2, 3, 4]
    assert (a, b, c) == (1, 2, [3, 4])
    main()
