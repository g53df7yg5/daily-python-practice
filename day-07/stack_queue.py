"""Day 7: stack and queue.

用列表实现栈（后进先出）和队列（先进先出）。
"""

from collections import deque


class Stack:
    def __init__(self) -> None:
        self._items: list[int] = []

    def push(self, value: int) -> None:
        self._items.append(value)

    def pop(self) -> int:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> int:
        if not self._items:
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items


class Queue:
    def __init__(self) -> None:
        self._items: deque[int] = deque()

    def enqueue(self, value: int) -> None:
        self._items.append(value)

    def dequeue(self) -> int:
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def front(self) -> int:
        if not self._items:
            raise IndexError("front of empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items


def main() -> None:
    stack = Stack()
    for value in (1, 2, 3):
        stack.push(value)
    print("stack pops:", [stack.pop(), stack.pop(), stack.pop()])

    queue = Queue()
    for value in (1, 2, 3):
        queue.enqueue(value)
    print("queue dequeues:", [queue.dequeue(), queue.dequeue(), queue.dequeue()])


if __name__ == "__main__":
    s = Stack()
    assert s.is_empty()
    s.push(1)
    s.push(2)
    assert s.peek() == 2
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.is_empty()

    q = Queue()
    assert q.is_empty()
    q.enqueue(1)
    q.enqueue(2)
    assert q.front() == 1
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    assert q.is_empty()
    main()
