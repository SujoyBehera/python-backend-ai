
class InsufficientBalanceError(ValueError):
    pass


class BankAccount:
    def __init__(self, owner: str, balance: float):
        self.owner = owner
        self.balance = balance
        self.seen_tx: set[str] = set()


class FeeBankAccount(BankAccount):
    def __init__(self, owner: str, balance: float, fee: float):
        super().__init__(owner, balance)
        self.fee = fee

    def withdraw(self, amount: float, tx_id: str) -> float:
        if tx_id in self.seen_tx:
            return self.balance

        total_cost = amount + self.fee

        if total_cost > self.balance:
            raise InsufficientBalanceError("Low balance")

        self.balance -= total_cost
        self.seen_tx.add(tx_id)
        return self.balance


if __name__ == "__main__":
    acc = FeeBankAccount("sujoy", 100.0, fee=5.0)

    assert acc.owner == "sujoy"
    assert acc.withdraw(30.0, "tx1") == 65.0
    assert acc.withdraw(30.0, "tx1") == 65.0

    try:
        acc.withdraw(70.0, "tx2")
        assert False
    except InsufficientBalanceError:
        pass

    print("Passed! ✅")

  

  
    