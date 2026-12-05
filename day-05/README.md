# Day 5: Dictionary Counting（字典统计）

## Approach（做法）
- `word_frequency(text)`：用字典统计文本中每个单词出现的次数；先转小写、用正则 `[a-z0-9]+` 切词，忽略大小写和标点，`dict.get(word, 0)` 累计计数。
- `most_common(freq, n)`：把字典按出现次数从高到低排序，次数相同时按单词字母顺序排列，取前 `n` 个，返回 `(word, count)` 列表。

## How to run（运行方法）
```bash
python3 word_frequency.py
```
输出一个示例文本的词频统计和出现次数最多的两个单词，随后运行内置 `assert` 自测，通过后打印 `All tests passed.`。
