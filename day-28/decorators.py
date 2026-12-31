"""Day 28: decorators.

练习装饰器：不改原函数，给它加上日志、计数、重试等行为。
"""
import functools


def logged(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}{args}")
        return func(*args, **kwargs)
    return wrapper


def counted(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper


@counted
@logged
def add(a: int, b: int) -> int:
    return a + b


def repeat(times: int):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator


@repeat(3)
def greet(name: str) -> str:
    return f"hi {name}"


def main() -> None:
    print(add(2, 3))
    print(add(10, 20))
    print("add calls:", add.calls)
    print(greet("Mason"))


if __name__ == "__main__":
    assert add(2, 3) == 5
    assert add.calls == 1
    assert add.__name__ == "add"
    assert greet("Mason") == ["hi Mason"] * 3
    main()
