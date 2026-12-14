# Day 14: 类与对象

## 做法
- `BankAccount` 类：构造时保存户主和初始余额，余额用 `_balance` 封装，只能通过 `balance` 属性读取。
- `deposit` / `withdraw`：存取款时校验金额为正、取款不超过余额，非法操作抛 `ValueError` 且不改变余额。

## 运行方法
```bash
python3 day-14/classes_objects.py
```

运行后会先执行少量 `assert` 自测（含透支失败的情况），再打印一个账户示例。
