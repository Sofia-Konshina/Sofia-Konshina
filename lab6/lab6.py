"""Банковский счёт с необязательным уведомлением об операциях."""

from collections.abc import Callable


class BankAccount:
    def __init__(
        self,
        accountNumber: str,
        balance: float = 0.0,
        notifier: Callable[[str, str, float], None] | None = None,
    ) -> None:
        if balance < 0:
            raise ValueError("Negative balance")
        self.accountNumber = accountNumber
        self._balance = balance
        self._notifier = notifier

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._balance += amount
        if self._notifier is not None:
            self._notifier("deposit", self.accountNumber, amount)

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        if self._notifier is not None:
            self._notifier("withdraw", self.accountNumber, amount)

    def getBalance(self) -> float:
        return self._balance
