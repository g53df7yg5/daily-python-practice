"""Day 14: classes and objects.

用一个 BankAccount 类练习类的定义、方法和状态封装。
"""


class BankAccount:
    def __init__(self, owner: str, balance: int = 0) -> None:
        if balance < 0:
            raise ValueError("balance must be non-negative")
        self.owner = owner
        self._balance = balance

    @property
    def balance(self) -> int:
        return self._balance

    def deposit(self, amount: int) -> int:
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._balance += amount
        return self._balance

    def withdraw(self, amount: int) -> int:
        if amount <= 0:
            raise ValueError("amount must be positive")
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount
        return self._balance

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance})"


def main() -> None:
    account = BankAccount("Mason", 100)
    account.deposit(50)
    account.withdraw(30)
    print(account)


if __name__ == "__main__":
    acc = BankAccount("Mason", 100)
    assert acc.owner == "Mason"
    assert acc.balance == 100
    assert acc.deposit(50) == 150
    assert acc.withdraw(30) == 120
    assert acc.balance == 120
    try:
        acc.withdraw(1000)
    except ValueError:
        pass
    else:
        raise AssertionError("overdraw should fail")
    assert acc.balance == 120
    main()
