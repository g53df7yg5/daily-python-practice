"""Day 25: f-string formatting.

练习 f-string：变量插值、数字格式、对齐填充、调试写法。
"""


def greeting(name: str, score: int) -> str:
    return f"{name} scored {score} points"


def money(amount: float) -> str:
    return f"${amount:,.2f}"


def percent(ratio: float) -> str:
    return f"{ratio:.1%}"


def table_row(name: str, score: int) -> str:
    return f"{name:<8}{score:>4}"


def main() -> None:
    print(greeting("ann", 90))
    print(money(1234567.8))
    print(percent(0.856))
    for name, score in [("ann", 90), ("bob", 85), ("cat", 100)]:
        print(table_row(name, score))
    x = 42
    print(f"{x=}")  # 调试写法：同时打印变量名和值


if __name__ == "__main__":
    assert greeting("ann", 90) == "ann scored 90 points"
    assert money(1234.5) == "$1,234.50"
    assert percent(0.5) == "50.0%"
    assert table_row("ann", 90) == "ann       90"
    assert f"{3.14159:.2f}" == "3.14"
    assert f"{7:03d}" == "007"
    main()
