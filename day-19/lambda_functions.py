"""Day 19: lambda functions.

练习 lambda 匿名函数，以及与 sorted / map / filter 的配合。
"""


def sort_by_length(words: list[str]) -> list[str]:
    return sorted(words, key=lambda w: len(w))


def sort_by_score(students: list[tuple[str, int]]) -> list[tuple[str, int]]:
    return sorted(students, key=lambda s: s[1], reverse=True)


def double_all(numbers: list[int]) -> list[int]:
    return list(map(lambda x: x * 2, numbers))


def positives(numbers: list[int]) -> list[int]:
    return list(filter(lambda x: x > 0, numbers))


def main() -> None:
    print(sort_by_length(["python", "day", "practice", "go"]))
    print(sort_by_score([("ann", 90), ("bob", 85), ("cat", 95)]))
    print(double_all([1, 2, 3]))
    print(positives([-2, 0, 3, 5]))


if __name__ == "__main__":
    assert sort_by_length(["python", "day", "go"]) == ["go", "day", "python"]
    assert sort_by_score([("ann", 90), ("bob", 85)]) == [("ann", 90), ("bob", 85)]
    assert double_all([1, 2, 3]) == [2, 4, 6]
    assert double_all([]) == []
    assert positives([-2, 0, 3, 5]) == [3, 5]
    add = lambda a, b: a + b  # noqa: E731 - 练习 lambda 赋值
    assert add(2, 3) == 5
    main()
