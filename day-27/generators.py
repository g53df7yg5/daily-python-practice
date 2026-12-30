"""Day 27: generators.

练习生成器：yield 惰性产出、生成器表达式、无限序列只取前几个。
"""
from collections.abc import Iterator


def countdown(n: int) -> Iterator[int]:
    while n > 0:
        yield n
        n -= 1


def squares(n: int) -> Iterator[int]:
    for i in range(1, n + 1):
        yield i * i


def fibonacci() -> Iterator[int]:
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def take(gen: Iterator[int], n: int) -> list[int]:
    return [next(gen) for _ in range(n)]


def main() -> None:
    print("countdown:", list(countdown(5)))
    print("squares:", list(squares(5)))
    print("fib first 8:", take(fibonacci(), 8))
    print("sum of squares:", sum(x * x for x in range(1, 6)))


if __name__ == "__main__":
    assert list(countdown(3)) == [3, 2, 1]
    assert list(countdown(0)) == []
    assert list(squares(4)) == [1, 4, 9, 16]
    assert take(fibonacci(), 6) == [0, 1, 1, 2, 3, 5]
    gen = squares(3)
    assert next(gen) == 1
    assert next(gen) == 4
    assert sum(x * x for x in range(1, 6)) == 55
    main()
