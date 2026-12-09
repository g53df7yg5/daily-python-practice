"""Day 9: string processing.

反转单词顺序、统计元音、判断两个词是否由相同字母组成。
"""


def reverse_words(sentence: str) -> str:
    return " ".join(reversed(sentence.split()))


def count_vowels(text: str) -> int:
    return sum(1 for ch in text.lower() if ch in "aeiou")


def is_anagram(first: str, second: str) -> bool:
    return sorted(first.lower()) == sorted(second.lower())


def main() -> None:
    print(reverse_words("hello world from python"))
    print("vowels in 'hello world':", count_vowels("hello world"))
    print("listen / silent anagram:", is_anagram("listen", "silent"))


if __name__ == "__main__":
    assert reverse_words("hello world from python") == "python from world hello"
    assert reverse_words("one") == "one"
    assert reverse_words("") == ""
    assert count_vowels("hello world") == 3
    assert count_vowels("rhythm") == 0
    assert count_vowels("AEIOU") == 5
    assert is_anagram("listen", "silent") is True
    assert is_anagram("hello", "world") is False
    assert is_anagram("Dormitory", "dirty room".replace(" ", "")) is True
    main()
