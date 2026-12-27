# Day 24: prefix sums

练习前缀和（prefix sums）：

- `build_prefix_sums`：构造带前导 0 的前缀和数组，`prefix[i]`
  表示前 `i` 个元素之和，构造一次是 O(n)。
- `range_sum`：区间和 `numbers[left:right]` 化为一次减法
  `prefix[right] - prefix[left]`，每次查询 O(1)，越界抛
  `IndexError`。
- `count_subarrays_with_sum`：用字典记录每个前缀和出现过的
  次数，一次遍历数出和为目标值的连续子数组个数；含负数也
  成立，这是滑动窗口做不到的。

## 运行方法

```bash
python3 day-24/prefix_sums.py
```

脚本内含 `assert` 自测（前缀和数值、所有区间的和与切片求和
对照、越界检查、目标和子数组计数），全部通过时会打印示例
结果和 `All tests passed.`。
