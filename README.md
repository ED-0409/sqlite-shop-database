# SQLite Shop

A small Python and SQLite project for managing a sample shop catalog and its
orders. It includes scripts for populating the database, practicing common SQL
operations, and demonstrating the difference between unsafe SQL string
concatenation and parameterized queries.

## Project structure

```text
.
├── code/
│   └── sql_injection_demo.py  # Compares unsafe and parameterized product searches
├── queries.sql                # Table definitions and example shop queries
├── seed.py                    # Adds sample products and orders to the database
├── shop.db                    # SQLite database
└── README.md
```

## Database

The database contains two tables:

- `products` stores each product's SKU, name, category, brand, price, and stock.
- `orders` stores the product reference, customer name, quantity, order date,
  and status. Each order references a product through `product_id`.

## Requirements

- Python 3
- SQLite (included with Python's standard `sqlite3` module)

No third-party Python packages are required.

## Usage

Run the sample data script from the project directory:

```bash
python seed.py
```

The script expects the `products` and `orders` tables to exist in `shop.db`.
Use the table definitions in `queries.sql` to create them if needed. The seed
script ignores products whose SKUs already exist, but adds its sample orders
each time it runs; run it once unless you intend to add those orders again.

Run the SQL statements in `queries.sql` in a SQLite-compatible database
client, selecting the statements or sections you need.

The SQL injection demo can be run with:

```bash
python code/sql_injection_demo.py
```

It shows why user input should be passed as a SQL parameter instead of being
concatenated into a query. It is an educational example; use the parameterized
query pattern in application code.
