# Day 4: 二分查找

## 做法
在已排序列表中用左右指针不断取中点比较：等于目标就返回下标，小于目标就往右半边找，大于目标就往左半边找，找完没有就返回 -1。时间复杂度 O(log n)。

核心函数是 `binary_search(sorted_list, target)`。

## 运行方法
```bash
python3 day-04/binary_search.py
```

运行后会先执行少量 `assert` 自测，再打印几个例子的查找结果。
