"""Day 22: dataclasses.

The ``@dataclass`` decorator generates ``__init__``, ``__repr__`` and
``__eq__`` from the annotated fields of a class, so simple data
containers need almost no boilerplate. ``field(default_factory=...)``
gives each instance its own mutable default, and ``frozen=True``
makes instances immutable (and hashable).
"""

from dataclasses import dataclass, field


@dataclass
class Task:
    """A to-do item with a title, a priority and a list of tags."""

    title: str
    priority: int = 1
    tags: list = field(default_factory=list)
    done: bool = False

    def complete(self):
        self.done = True


@dataclass(frozen=True)
class Point:
    """An immutable 2-D point; frozen dataclasses are hashable."""

    x: float
    y: float

    def distance_to(self, other):
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5


if __name__ == "__main__":
    # Generated __init__ takes fields in order; defaults fill the rest.
    task = Task("write tests")
    assert task.priority == 1
    assert task.tags == []
    assert not task.done
    task.complete()
    assert task.done

    # Each instance gets its own list from default_factory.
    other = Task("ship it", priority=3)
    task.tags.append("python")
    assert other.tags == []

    # Generated __eq__ compares field values, not identity.
    assert Task("a", 2) == Task("a", 2)
    assert Task("a", 2) != Task("a", 3)

    # Generated __repr__ shows the field values.
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"

    # Frozen instances are hashable and reject attribute changes.
    assert len({Point(0, 0), Point(0, 0), Point(3, 4)}) == 2
    assert Point(0, 0).distance_to(Point(3, 4)) == 5.0
    try:
        Point(1, 1).x = 9
        raise AssertionError("expected FrozenInstanceError")
    except Exception as exc:
        assert type(exc).__name__ == "FrozenInstanceError"

    print(Task("demo", priority=2, tags=["dataclass"]))
    print("All tests passed.")
