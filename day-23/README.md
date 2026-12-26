# Day 23: 切片

## 做法
- `items[:n]` 取前 n 个，`items[-n:]` 取最后 n 个（n=0 要单独处理）。
- `items[::2]` 用步长隔一个取一个，`items[::-1]` 反转。
- `items[:]` 做浅拷贝；切片赋值 `result[1:-1] = values` 替换中间一段。
- 字符串同样可以切片，如 `"python"[1:4]`。

## 运行方法
```bash
python3 day-23/slicing.py
```

运行后会先执行少量 `assert` 自测，再打印几个示例。
