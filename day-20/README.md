# Day 20: 元组解包

## 做法
- 函数返回元组，调用处一次解包成多个变量，如 `low, high = min_max(...)`。
- 星号解包：`first, *rest = items` 收集剩余元素。
- 交换变量不用临时变量：`a, b = b, a`。
- 把坐标元组解包成 `x, y` 再使用。

## 运行方法
```bash
python3 day-20/tuple_unpacking.py
```

运行后会先执行少量 `assert` 自测，再打印几个示例。
