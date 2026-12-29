
import sqlite3
import os
from datetime import datetime
from pathlib import Path

from menu import MENU



DEFAULT_DATABASE_PATH = Path(__file__).parent / "restaurant.db"
DATABASE_PATH = Path(
    os.environ.get("RESTAURANT_DB_PATH", DEFAULT_DATABASE_PATH)
)


def initialize_database():
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS order_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                item_name TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK (quantity > 0),
                unit_price INTEGER NOT NULL CHECK (unit_price >= 0),
                FOREIGN KEY (order_id) REFERENCES orders(id)
            )
        """)


def save_order(order: dict) -> int | None:
    if not order:
        return None

    with sqlite3.connect(DATABASE_PATH) as connection:
        cursor = connection.execute(
            "INSERT INTO orders (created_at) VALUES (?)",
            (datetime.now().isoformat(timespec="seconds"),),
        )
        order_id = cursor.lastrowid

        connection.executemany(
            """
            INSERT INTO order_items
                (order_id, item_name, quantity, unit_price)
            VALUES (?, ?, ?, ?)
            """,
            [
                (order_id, item_name, quantity, MENU[item_name])
                for item_name, quantity in order.items()
            ],
        )

    return order_id

def list_orders() -> list[dict]:
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute("""
            SELECT
                orders.id,
                orders.created_at,
                COALESCE(
                    SUM(order_items.quantity * order_items.unit_price),
                    0
                ) AS total
            FROM orders
            LEFT JOIN order_items ON orders.id = order_items.order_id
            GROUP BY orders.id
            ORDER BY orders.id DESC
        """).fetchall()

    
    return [dict(row) for row in rows]


def get_order(order_id: int) -> dict | None:
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.row_factory = sqlite3.Row

        order_row = connection.execute(
            "SELECT id, created_at FROM orders WHERE id = ?",
            (order_id,),
        ).fetchone()

        if order_row is None:
            return None

        item_rows = connection.execute(
            """
            SELECT item_name, quantity, unit_price
            FROM order_items
            WHERE order_id = ?
            ORDER BY id
            """,
            (order_id,),
        ).fetchall()

    items = [dict(row) for row in item_rows]
    total = sum(
        item["quantity"] * item["unit_price"]
        for item in items
    )

    return {
        "id": order_row["id"],
        "created_at": order_row["created_at"],
        "items": items,
        "total": total,
    }

def delete_order(order_id: int) -> bool:
    with sqlite3.connect(DATABASE_PATH) as connection:
        order_row = connection.execute(
            "SELECT id FROM orders WHERE id = ?",
            (order_id,),
        ).fetchone()

        if order_row is None:
            return False

        connection.execute(
            "DELETE FROM order_items WHERE order_id = ?",
            (order_id,),
        )
        connection.execute(
            "DELETE FROM orders WHERE id = ?",
            (order_id,),
        )

    return True

