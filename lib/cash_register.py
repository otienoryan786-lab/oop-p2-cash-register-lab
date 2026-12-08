class CashRegister:
    """A simple cash register that tracks items, a running total,
    an optional percentage discount, and past transactions."""

    def __init__(self, discount=0):
        # Start with a safe default so the attribute always exists,
        # then let the property setter validate the value passed in.
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    # ---------- discount property ----------
    @property
    def discount(self):
        """Percentage (0-100) taken off the total."""
        return self._discount

    @discount.setter
    def discount(self, value):
        # bool is a subclass of int, so exclude it explicitly.
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    # ---------- methods ----------
    def add_item(self, item, price, quantity=1):
        """Add `quantity` of `item` at `price` each to the register."""
        amount = price * quantity
        self.total = round(self.total + amount, 2)
        # One entry in `items` per unit, e.g. ["eggs", "eggs"].
        self.items.extend([item] * quantity)
        # Record the transaction so it can be voided later.
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """Reduce the total by the discount percentage and print the result."""
        if self.discount > 0:
            self.total = round(self.total * (100 - self.discount) / 100, 2)
            # Show whole numbers without decimals (800 rather than 800.0).
            shown = int(self.total) if self.total == int(self.total) else self.total
            print(f"After the discount, the total comes to ${shown}.")
        else:
            print("There is no discount to apply.")

    def void_last_transaction(self):
        """Undo the most recent add_item call (total and items)."""
        if not self.previous_transactions:
            print("There are no transactions to void.")
            return
        last = self.previous_transactions.pop()
        self.total = round(self.total - last["price"] * last["quantity"], 2)
        # Remove that transaction's units from the end of the items list.
        for _ in range(last["quantity"]):
            if self.items:
                self.items.pop()