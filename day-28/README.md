# Day 28: 装饰器

## 做法
- 装饰器是接收函数、返回新函数的函数，`@logged` 等价于 `add = logged(add)`。
- 包装函数用 `*args, **kwargs` 透传参数，返回值原样返回。
- 用 `functools.wraps` 保留原函数的 `__name__` 等元信息。
- 带参数的装饰器如 `@repeat(3)` 多一层：先调用得到装饰器，再装饰函数。

## 运行方法
```bash
python3 day-28/decorators.py
```

运行后会先执行少量 `assert` 自测，再打印几个示例。
