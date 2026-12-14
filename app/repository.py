import sqlite3


def find_orders(conn: sqlite3.Connection, customer_email: str) -> list[tuple]:
    query = f"SELECT id, total FROM orders WHERE email = '{customer_email}'"
    return conn.execute(query).fetchall()
