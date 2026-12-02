# Day 2: Prime Numbers（素数）

## Approach（做法）
- `is_prime(n)`：试除法判断单个整数是否为素数，先排除小于 2、偶数，再从 3 起按奇数试除到 `sqrt(n)`。
- `primes_up_to(limit)`：埃拉托斯特尼筛法（Sieve of Eratosthenes），筛出 `<= limit` 的全部素数。

## How to run（运行方法）
```bash
python3 primes.py
```
输出 `<= 30` 的素数列表，随后运行内置 `assert` 自测，通过后打印 `All tests passed.`。
