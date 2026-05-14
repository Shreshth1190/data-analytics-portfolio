"""Build SQLite warehouse from synthetic e-commerce tables."""

from __future__ import annotations

import random
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DB_PATH = DATA / "ecommerce.db"


def _customers(n: int = 600) -> pd.DataFrame:
    rng_ids = list(range(1, n + 1))
    countries = (["US", "CA", "UK", "DE", "FR", "IN"] * (n // 6 + 1))[:n]
    signup = pd.date_range("2022-06-01", periods=n, freq="W")
    return pd.DataFrame(
        {"customer_id": rng_ids, "country": countries, "signup_date": signup.strftime("%Y-%m-%d")}
    )


def _products() -> pd.DataFrame:
    rows = [
        (1, "Electronics", 120.0),
        (2, "Electronics", 45.0),
        (3, "Apparel", 35.0),
        (4, "Apparel", 22.0),
        (5, "Home", 55.0),
        (6, "Home", 18.0),
        (7, "Sports", 40.0),
        (8, "Sports", 90.0),
    ]
    return pd.DataFrame(rows, columns=["product_id", "category", "list_price_usd"])


def _orders_and_lines(customers: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    random.seed(11)
    order_rows = []
    line_rows = []
    oid = 1
    cust_ids = customers["customer_id"].tolist()
    products = [1, 2, 3, 4, 5, 6, 7, 8]
    for _ in range(2200):
        cid = random.choice(cust_ids)
        day = random.randint(0, 499)
        d = pd.Timestamp("2023-01-01") + pd.Timedelta(days=day)
        order_rows.append((oid, cid, d.strftime("%Y-%m-%d")))
        n_lines = random.randint(1, 4)
        prods = random.sample(products, k=n_lines)
        for pid in prods:
            qty = random.randint(1, 3)
            price = max(9.99, round(random.gauss(40, 15), 2))
            line_rows.append((oid, int(pid), qty, price))
        oid += 1
    orders_df = pd.DataFrame(order_rows, columns=["order_id", "customer_id", "order_date"])
    lines_df = pd.DataFrame(line_rows, columns=["order_id", "product_id", "quantity", "unit_price_usd"])
    return orders_df, lines_df


def main() -> None:
    DATA.mkdir(exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    schema = (ROOT / "schema.sql").read_text(encoding="utf-8")
    customers = _customers()
    products = _products()
    orders_df, lines_df = _orders_and_lines(customers)

    con = sqlite3.connect(DB_PATH)
    try:
        con.executescript(schema)
        customers.to_sql("customers", con, if_exists="append", index=False)
        products.to_sql("products", con, if_exists="append", index=False)
        orders_df.to_sql("orders", con, if_exists="append", index=False)
        lines_df.to_sql("order_lines", con, if_exists="append", index=False)
        con.commit()
    finally:
        con.close()

    print("Built", DB_PATH.resolve())


if __name__ == "__main__":
    main()
