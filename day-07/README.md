# Day 7: 栈和队列

## 做法
- `Stack`：用列表实现，后进先出。`push` 放到末尾，`pop` 取走末尾，`peek` 看一眼栈顶。
- `Queue`：用 `collections.deque` 实现，先进先出。`enqueue` 放到队尾，`dequeue` 取走队头，`front` 看一眼队头。空的时候取元素会抛 `IndexError`。

## 运行方法
```bash
python3 day-07/stack_queue.py
```

运行后会先执行少量 `assert` 自测，再打印栈和队列的出栈、出队顺序。
