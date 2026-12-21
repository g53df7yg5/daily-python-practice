# Day 18: enumerate and zip

练习 Python 内置函数 `enumerate()` 和 `zip()`：

- `numbered_pairs(names, scores)`：用 `zip()` 把名字和分数逐位配对，
  再用 `enumerate(..., start=1)` 加上从 1 开始的编号，生成
  `["1. ann: 90", ...]` 这样的列表。`zip()` 以较短的序列为准，
  多出的元素会被忽略。
- `first_index_of(items, target)`：用 `enumerate()` 同时拿到下标和元素，
  找到目标第一次出现的位置，找不到返回 `-1`。
- `transpose(rows)`：用 `zip(*rows)` 把二维列表的行列互换（转置）。

## 运行方法

```bash
python3 day-18/enumerate_and_zip.py
```

脚本内含 `assert` 自测，全部通过时会打印示例结果和 `All tests passed.`。
