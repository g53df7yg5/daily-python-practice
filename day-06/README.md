# Day 6: 递归

## 做法
- `factorial(n)`：递归求阶乘，`n <= 1` 时返回 1，否则返回 `n * factorial(n - 1)`。
- `fibonacci(n)`：递归求斐波那契数，`n <= 1` 时返回 `n` 本身，否则返回前两项之和。负数输入抛 `ValueError`。

## 运行方法
```bash
python3 day-06/recursion.py
```

运行后会先执行少量 `assert` 自测，再打印 `factorial(5)` 和 `fibonacci(10)` 的结果。
