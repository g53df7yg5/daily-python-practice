"""Day 26: any and all.

练习 any / all：配合生成器表达式做条件检查，注意空集合的结果。
"""


def all_pass(scores: list[int], threshold: int = 60) -> bool:
    return all(s >= threshold for s in scores)


def any_negative(numbers: list[int]) -> bool:
    return any(n < 0 for n in numbers)


def has_vowel(word: str) -> bool:
    return any(ch in "aeiou" for ch in word.lower())


def all_same_length(words: list[str]) -> bool:
    return all(len(w) == len(words[0]) for w in words) if words else True


def main() -> None:
    print("all pass:", all_pass([90, 85, 77]))
    print("any negative:", any_negative([1, -2, 3]))
    print("has vowel (rhythm):", has_vowel("rhythm"))
    print("same length:", all_same_length(["cat", "dog", "fox"]))


if __name__ == "__main__":
    assert all_pass([90, 85]) is True
    assert all_pass([90, 50]) is False
    assert any_negative([1, 2]) is False
    assert any_negative([1, -1]) is True
    assert has_vowel("python") is True
    assert has_vowel("rhythm") is False
    assert all_same_length(["cat", "dog"]) is True
    assert all_same_length(["cat", "dogs"]) is False
    # 空集合：all 为 True，any 为 False
    assert all([]) is True
    assert any([]) is False
    main()
