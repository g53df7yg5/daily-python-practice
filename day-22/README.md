# Day 22: dataclasses

练习 Python 的数据类（`dataclasses` 模块）：

- `Task`：一个待办事项，`@dataclass` 根据字段注解自动生成
  `__init__`、`__repr__` 和 `__eq__`；`field(default_factory=list)`
  让每个实例拥有自己独立的列表默认值，不会互相共享。
- `Point`：`frozen=True` 的不可变二维点，实例可哈希（能放进
  `set`），修改属性会抛 `FrozenInstanceError`；`distance_to`
  计算两点间距离。

## 运行方法

```bash
python3 day-22/dataclasses_practice.py
```

脚本内含 `assert` 自测（默认值、可变默认值的隔离、相等比较、
冻结与哈希），全部通过时会打印示例结果和 `All tests passed.`。
