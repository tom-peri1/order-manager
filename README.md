# Order Manager

A command-line app in Python for managing customer orders: add orders, update their status, cancel them, and view them sorted or filtered.

I wrote it as a study exercise for practicing decorators and `lambda`, working from a reference solution I studied with an AI tutor.

## Features

- Add orders (customer, product, quantity, price)
- Update an order's status: `new`, `shipped` or `cancelled`
- Cancel an order
- Show all orders with their total price
- Show orders sorted by total, from high to low
- Show only the orders with a given status
- Input checks: empty names, invalid IDs and non-positive numbers are rejected

## How to run

You need Python 3.10 or newer.

```
python order_manager.py
```

## What I practiced

- **A decorator** (`log_action`): prints a message before and after `add_order`, `update_status` and `cancel_order`, and says if the action succeeded. It uses `*args, **kwargs` so it works with any function.
- **`lambda`**: as the sort key in `sort_by_total`, and with `filter` in `filter_by_status`.
- `try` / `except` for checking that a price is a valid number
- Keeping the order logic separate from input and output, as in my [task manager](https://github.com/tom-peri1/task-manager)
