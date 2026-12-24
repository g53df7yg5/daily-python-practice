# Day 21: context managers

练习 Python 的上下文管理器（`with` 语句）：

- `Resource`：一个玩具资源，`__enter__` 打开它并返回自身，
  `__exit__` 无论代码块正常结束还是抛异常都会关闭它，并记录结束时
  的异常类型（正常结束为 `None`），且不抑制异常。
- `Indenter`：用嵌套的 `with` 跟踪缩进层级，进入时加一层、
  退出时减一层，`line(text)` 按当前层级生成带缩进的字符串。

## 运行方法

```bash
python3 day-21/context_managers.py
```

脚本内含 `assert` 自测（包括异常时清理仍执行的情形），全部通过时
会打印示例结果和 `All tests passed.`。
