"""Day 10: linked list.

实现一个单向链表，支持末尾追加、开头插入、查找和删除。
"""

from __future__ import annotations


class Node:
    def __init__(self, value: int, next: Node | None = None) -> None:
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None

    def append(self, value: int) -> None:
        if self.head is None:
            self.head = Node(value)
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = Node(value)

    def prepend(self, value: int) -> None:
        self.head = Node(value, self.head)

    def find(self, value: int) -> bool:
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def delete(self, value: int) -> bool:
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            return True
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                return True
            current = current.next
        return False

    def to_list(self) -> list[int]:
        values: list[int] = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values


def main() -> None:
    items = LinkedList()
    for value in (1, 2, 3):
        items.append(value)
    items.prepend(0)
    items.delete(2)
    print("linked list:", items.to_list())
    print("find 3:", items.find(3))


if __name__ == "__main__":
    ll = LinkedList()
    assert ll.to_list() == []
    assert ll.find(1) is False
    assert ll.delete(1) is False
    ll.append(1)
    ll.append(2)
    ll.append(3)
    assert ll.to_list() == [1, 2, 3]
    ll.prepend(0)
    assert ll.to_list() == [0, 1, 2, 3]
    assert ll.find(2) is True
    assert ll.find(9) is False
    assert ll.delete(2) is True
    assert ll.to_list() == [0, 1, 3]
    assert ll.delete(0) is True
    assert ll.to_list() == [1, 3]
    assert ll.delete(9) is False
    main()
