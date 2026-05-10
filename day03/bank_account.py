class BankAccount:
    """
    Day 3 Mission: Encapsulation
    - Balance should not be modified directly from outside.
    - Implement deposit, withdraw, and get_balance.
    - Add validation for negative amounts and insufficient funds.
    """
    def __init__(self, owner: str, initial_balance: int = 0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self._owner = owner
        self._balance = initial_balance

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    @property
    def balance(self) -> int:
        return self._balance

    @property
    def owner(self) -> str:
        return self._owner
