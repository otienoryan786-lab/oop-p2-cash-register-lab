# Object Oriented Programming (OOP) Part 2 - Cash Register Lab

A Python `CashRegister` class that simulates a cash register for an e-commerce site: add items, apply a percentage discount, and void the last transaction.

## Features

- **Discount** (optional, 0-100 integer). Invalid values print `Not valid discount`.
- **add_item(item, price, quantity=1)** updates the total, the `items` list and `previous_transactions`.
- **apply_discount()** takes the discount percentage off the total and prints the new total. If there is no discount it prints `There is no discount to apply.`
- **void_last_transaction()** removes the most recent transaction from the total, `items` and `previous_transactions`.

## Usage

```python
from cash_register import CashRegister

register = CashRegister(20)          # 20% discount
register.add_item("macbook air", 1000)
register.apply_discount()            # After the discount, the total comes to $800.
register.add_item("mouse", 25, 2)
register.void_last_transaction()     # removes both mice
```

## Project structure

```
lib/cash_register.py              # CashRegister class
lib/testing/cash_register_test.py # tests
```

## Running the tests

```
pipenv install pytest
pipenv run pytest
```

## Screenshot

All 14 tests pass.

![Passing tests](screenshot.png)