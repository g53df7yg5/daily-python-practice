"""Day 21: context managers.

A context manager guarantees cleanup code runs when a ``with`` block
exits, whether it finishes normally or raises an exception. Any class
with ``__enter__`` and ``__exit__`` methods can be used with ``with``.
"""


class Resource:
    """A toy resource that tracks whether it is open.

    ``__enter__`` opens it and returns it for use in the block.
    ``__exit__`` always closes it and records the exception type that
    ended the block (or None), without suppressing the exception.
    """

    def __init__(self, name):
        self.name = name
        self.is_open = False
        self.exit_exception = None

    def __enter__(self):
        self.is_open = True
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.is_open = False
        self.exit_exception = exc_type
        return False  # never suppress exceptions from the block

    def read(self):
        if not self.is_open:
            raise ValueError(f"{self.name} is closed")
        return f"data from {self.name}"


class Indenter:
    """Context manager that tracks nesting depth for indented output."""

    def __init__(self):
        self.level = 0

    def __enter__(self):
        self.level += 1
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.level -= 1
        return False

    def line(self, text):
        return "  " * self.level + text


if __name__ == "__main__":
    resource = Resource("notes")
    assert not resource.is_open
    with resource as opened:
        assert opened is resource
        assert resource.is_open
        assert resource.read() == "data from notes"
    assert not resource.is_open
    assert resource.exit_exception is None

    # Cleanup still runs when the block raises.
    failing = Resource("broken")
    try:
        with failing:
            raise RuntimeError("boom")
    except RuntimeError:
        pass
    assert not failing.is_open
    assert failing.exit_exception is RuntimeError

    # Reading a closed resource is an error.
    try:
        resource.read()
        raise AssertionError("expected ValueError")
    except ValueError:
        pass

    indenter = Indenter()
    assert indenter.line("top") == "top"
    with indenter:
        assert indenter.line("one") == "  one"
        with indenter:
            assert indenter.line("two") == "    two"
        assert indenter.line("one again") == "  one again"
    assert indenter.level == 0

    with Resource("demo") as demo:
        print(demo.read())
    print("All tests passed.")
