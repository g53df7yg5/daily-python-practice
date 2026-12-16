"""Day 16: list comprehensions.

练习列表/字典/集合推导式：映射、过滤、嵌套与条件表达式。
"""


def squares(n: int) -> list[int]:
    return [i * i for i in range(1, n + 1)]


def even_squares(numbers: list[int]) -> list[int]:
    return [x * x for x in numbers if x % 2 == 0]


def word_lengths(words: list[str]) -> dict[str, int]:
    return {word: len(word) for word in words}


def unique_first_letters(words: list[str]) -> set[str]:
    return {word[0].lower() for word in words if word}


def sign_labels(numbers: list[int]) -> list[str]:
    return ["pos" if x > 0 else "neg" if x < 0 else "zero" for x in numbers]


def flatten(matrix: list[list[int]]) -> list[int]:
    return [x for row in matrix for x in row]


def main() -> None:
    print("squares:", squares(5))
    print("even squares:", even_squares(range(1, 11)))
    print("word lengths:", word_lengths(["python", "day", "practice"]))


if __name__ == "__main__":
    assert squares(5) == [1, 4, 9, 16, 25]
    assert squares(0) == []
    assert even_squares([1, 2, 3, 4, 5, 6]) == [4, 16, 36]
    assert word_lengths(["a", "bb", "ccc"]) == {"a": 1, "bb": 2, "ccc": 3}
    assert unique_first_letters(["Apple", "avocado", "Banana", ""]) == {"a", "b"}
    assert sign_labels([3, -1, 0]) == ["pos", "neg", "zero"]
    assert flatten([[1, 2], [3], [4, 5, 6]]) == [1, 2, 3, 4, 5, 6]
    main()
