# Day 17: 函数参数

## 做法
- 默认参数：`greet(name, greeting="Hello")`。
- `*args`：`total` 接收任意多个数字并求和。
- `**kwargs`：`describe` 把任意关键字参数拼成字符串。
- 组合用法：`make_profile` 同时用位置参数、`*tags`、关键字参数 `role` 和 `**extra`。

## 运行方法
```bash
python3 day-17/function_args.py
```

运行后会先执行少量 `assert` 自测，再打印几个示例。
