"""Day 1: palindrome check.

判断一个字符串去掉大小写、空格和标点后，正读反读是否相同。
"""

import re


def is_palindrome(text: str) -> bool:
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]


def main() -> None:
    examples = ["level", "Racecar", "A man, a plan, a canal: Panama", "hello", ""]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")


if __name__ == "__main__":
    assert is_palindrome("level")
    assert is_palindrome("Racecar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("hello")
    assert is_palindrome("")
    assert is_palindrome("12321")
    assert not is_palindrome("12345")
    main()
