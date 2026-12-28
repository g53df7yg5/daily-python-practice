# Day 25: f-string 格式化

## 做法
- `f"{name} scored {score} points"`：把变量直接嵌进字符串。
- 数字格式：`f"${amount:,.2f}"` 千分位加两位小数，`f"{ratio:.1%}"` 百分比。
- 对齐填充：`f"{name:<8}{score:>4}"` 左对齐占 8 格、右对齐占 4 格，拼表格行。
- 调试写法 `f"{x=}"` 同时打印变量名和值。

## 运行方法
```bash
python3 day-25/fstring_formatting.py
```

运行后会先执行少量 `assert` 自测，再打印几个示例。
