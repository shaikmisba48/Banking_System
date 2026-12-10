# Banking System

A terminal-based banking simulator I built to practise Python, object-oriented programming, and SQLite. It saves accounts and transactions locally so you can pick up where you left off.

## What it does

- Create a Savings or Current account and get an automatically generated eight-digit account number.
- Open an existing account, check its balance, deposit money, or withdraw money. The menu accepts whole-number amounts.
- View deposit and withdrawal history, including the amount, resulting balance, and timestamp.
- Close an account when its balance is zero. This permanently deletes the account and its transaction history from the local database.

Savings accounts cannot overdraw. Current accounts allow an overdraft of up to 150 units.

## Run it locally

You need Python 3. The app uses Python’s built-in `sqlite3` module, so there’s nothing to install with `pip`.

```bash
git clone https://github.com/shaikmisba48/Banking_System.git
cd Banking_System
python3 main.py
```

On Windows, use `py main.py` if `python3` isn’t recognised.

To try it, create a Savings account with a made-up name and note the account number. Open the account, deposit 100, withdraw 30, then check the balance (70) and view the transaction history.

The app creates `Bank_Accounts.db` in your working directory when you create the first account. That file is ignored by Git.

## Project files

| File | Role |
| --- | --- |
| [`main.py`](main.py) | Main terminal menu |
| [`bankAccount.py`](bankAccount.py) | Account classes and withdrawal rules |
| [`database.py`](database.py) | SQLite storage for accounts, balances, and transactions |
| [`open_exisiting_acc.py`](open_exisiting_acc.py) | Menu for operating an existing account |
| [`close_acc.py`](close_acc.py) | Zero-balance account closure |
| [`restrictions.py`](restrictions.py) | Input validation helpers |

This is a learning project. Use made-up data, not real banking or personal information.
