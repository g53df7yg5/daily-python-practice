# Day 26: any 和 all

## 做法
- `all(条件 for x in ...)`：全部满足才为 True，如全部及格。
- `any(条件 for x in ...)`：有一个满足就为 True，如存在负数、含有元音。
- 配合生成器表达式不用先建中间列表，而且会短路：结果一确定就停。
- 空集合的约定：`all([])` 是 True，`any([])` 是 False。

## 运行方法
```bash
python3 day-26/any_and_all.py
```

运行后会先执行少量 `assert` 自测，再打印几个示例。
