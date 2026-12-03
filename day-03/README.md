# Day 3: Sorting（排序）

## Approach（做法）
- `merge_sort(items)`：归并排序（Merge Sort），递归地把列表分成两半分别排序，再用 `_merge` 合并两个有序列表；返回新列表，不修改原列表。
- `_merge(left, right)`：双指针合并两个已排序的列表。

## How to run（运行方法）
```bash
python3 merge_sort.py
```
输出一个示例排序结果，随后运行内置 `assert` 自测，通过后打印 `All tests passed.`。
