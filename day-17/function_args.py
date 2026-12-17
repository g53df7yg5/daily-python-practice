"""Day 17: function arguments.

练习位置参数、默认参数、*args、**kwargs 与关键字参数。
"""


def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"


def total(*numbers: int) -> int:
    return sum(numbers)


def describe(**info: str) -> str:
    return ", ".join(f"{key}={value}" for key, value in info.items())


def make_profile(name: str, *tags: str, role: str = "student", **extra: str) -> dict:
    profile = {"name": name, "role": role, "tags": list(tags)}
    profile.update(extra)
    return profile


def main() -> None:
    print(greet("Mason"))
    print(greet("Mason", greeting="Hi"))
    print("total:", total(1, 2, 3, 4))
    print(describe(city="Tokyo", hobby="coding"))
    print(make_profile("Mason", "python", "daily", city="Tokyo"))


if __name__ == "__main__":
    assert greet("Mason") == "Hello, Mason!"
    assert greet("Mason", greeting="Hi") == "Hi, Mason!"
    assert total() == 0
    assert total(1, 2, 3) == 6
    assert describe(city="Tokyo") == "city=Tokyo"
    p = make_profile("Mason", "python", role="learner", city="Tokyo")
    assert p == {"name": "Mason", "role": "learner", "tags": ["python"], "city": "Tokyo"}
    main()
