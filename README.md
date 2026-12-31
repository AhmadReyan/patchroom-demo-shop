# Demo shop

A small order and pricing service in Python: carts, discount codes, sales tax, shipping, stock and orders.

It is a practice project for **Patchroom**, an AI teammate that reads a bug report, writes a test that shows the bug, fixes it, and opens a pull request once a person approves. The bugs reported in the issues were put here on purpose, so please don't use this code in a real shop.

## Run the tests

You need Python 3.12 or later.

```
pip install pytest
pytest -q
```

Or with Docker:

```
docker build -t demo-shop .
docker run --rm demo-shop
```
