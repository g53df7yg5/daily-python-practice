# Day 29: itertools

练习标准库 `itertools` 的惰性迭代器组合：

- `flatten`：用 `chain.from_iterable` 把一层嵌套展平，不先拼大列表。
- `first_n`：用 `islice` 取任意可迭代对象的前 `n` 个元素，
  对无穷迭代器也安全，不会多消费。
- `running_totals`：用 `accumulate` 得到逐步累加的运行总和。
- `count_consecutive`：用 `groupby` 做游程编码，只合并相邻的
  重复值，不相邻的相同值各自成段。

## 运行方法

```bash
python3 day-29/itertools_practice.py
```

脚本内含 `assert` 自测（展平、有限与无穷迭代器的切片、
运行总和、游程编码与边界情况），全部通过时会打印示例结果和
`All tests passed.`。
