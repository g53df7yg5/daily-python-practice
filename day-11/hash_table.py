"""Day 11: hash table.

用链地址法实现一个简单的哈希表，支持 put、get 和 delete。
"""


class HashTable:
    def __init__(self, size: int = 8) -> None:
        self._size = size
        self._buckets: list[list[tuple[str, int]]] = [[] for _ in range(size)]

    def _index(self, key: str) -> int:
        return hash(key) % self._size

    def put(self, key: str, value: int) -> None:
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key: str) -> int | None:
        for k, value in self._buckets[self._index(key)]:
            if k == key:
                return value
        return None

    def delete(self, key: str) -> bool:
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return True
        return False

    def keys(self) -> list[str]:
        return [k for bucket in self._buckets for k, _ in bucket]


def main() -> None:
    table = HashTable()
    table.put("apple", 3)
    table.put("banana", 5)
    table.put("apple", 4)
    print("apple:", table.get("apple"))
    print("banana:", table.get("banana"))
    print("keys:", sorted(table.keys()))


if __name__ == "__main__":
    t = HashTable()
    assert t.get("missing") is None
    assert t.delete("missing") is False
    t.put("apple", 3)
    t.put("banana", 5)
    assert t.get("apple") == 3
    assert t.get("banana") == 5
    t.put("apple", 4)
    assert t.get("apple") == 4
    assert sorted(t.keys()) == ["apple", "banana"]
    assert t.delete("banana") is True
    assert t.get("banana") is None
    assert t.delete("banana") is False
    main()
