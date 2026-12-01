# Day 1: 回文判断

## 做法
先把字符串转小写，再去掉字母数字以外的字符（空格、标点等），然后和反转后的字符串比较，相同就是回文。

核心函数是 `is_palindrome(text)`，返回 `True` / `False`。

## 运行方法
```bash
python3 day-01/palindrome_check.py
```

运行后会先执行少量 `assert` 自测，再打印几个例子的判断结果。
