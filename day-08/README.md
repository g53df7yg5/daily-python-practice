# Day 8: 文件处理

## 做法
- `write_sample(path, text)`：用 `pathlib.Path.write_text` 写一个 UTF-8 文本文件。
- `count_stats(path)`：读回文件内容，统计行数（`\n` 的个数）、单词数（按空白切分）和字符数，返回字典。

## 运行方法
```bash
python3 day-08/file_handling.py
```

运行后会先在临时目录里做 `assert` 自测（含空文件的情况），再在当前目录生成一个 `sample.txt` 并打印它的统计结果。
