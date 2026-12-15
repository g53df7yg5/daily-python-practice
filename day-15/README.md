# Day 15: 异常处理

## 做法
- 自定义异常 `InvalidScoreError`（继承 `ValueError`）。
- `parse_score`：用 `try/except` 把非数字输入转成自定义异常，并校验分数在 0–100 之间。
- `average_score`：逐个解析，跳过无效分数，演示 `try/except/else/finally` 的完整结构；没有有效分数时抛异常。

## 运行方法
```bash
python3 day-15/exception_handling.py
```

运行后会先执行少量 `assert` 自测（含非法输入的情况），再打印一个平均分示例。
