"""Day 15: exception handling.

练习 try/except/else/finally 与自定义异常。
"""


class InvalidScoreError(ValueError):
    """Raised when a score is outside 0-100."""


def parse_score(text: str) -> int:
    try:
        score = int(text)
    except ValueError as exc:
        raise InvalidScoreError(f"not a number: {text!r}") from exc
    if not 0 <= score <= 100:
        raise InvalidScoreError(f"score out of range: {score}")
    return score


def average_score(texts: list[str]) -> float:
    total = 0
    count = 0
    for text in texts:
        try:
            total += parse_score(text)
        except InvalidScoreError:
            continue
        else:
            count += 1
        finally:
            pass  # 练习 finally：无论成功失败都会执行
    if count == 0:
        raise InvalidScoreError("no valid scores")
    return total / count


def main() -> None:
    print("average:", average_score(["80", "90", "bad", "100", "120"]))


if __name__ == "__main__":
    assert parse_score("85") == 85
    assert parse_score("0") == 0
    assert parse_score("100") == 100
    for bad in ["abc", "-1", "101", ""]:
        try:
            parse_score(bad)
        except InvalidScoreError:
            pass
        else:
            raise AssertionError(f"{bad!r} should fail")
    assert average_score(["80", "90", "bad", "100", "120"]) == 90.0
    main()
