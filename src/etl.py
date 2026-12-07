
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "orders.csv"
DB = ROOT / "output" / "retail_analytics.db"


def extract(path=SOURCE):
    """Extract order records from the source CSV."""
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def transform(rows):
    """Validate, clean and transform order records."""
    seen_ids = set()
    valid_statuses = {"completed", "cancelled", "returned"}
    clean = []
    rejected = []

    for row in rows:
        try:
            order_id = row["order_id"].strip()
            status = row["status"].strip().lower()
            quantity = int(row["quantity"])
            price = round(float(row["unit_price"]), 2)

            if not order_id:
                raise ValueError("Missing order ID")

            if order_id in seen_ids:
                raise ValueError("Duplicate order ID")

            if status not in valid_statuses:
                raise ValueError("Invalid order status")

            if quantity <= 0 or price < 0:
                raise ValueError("Invalid quantity or price")

            clean.append({
                "order_id": order_id,
                "order_date": row["order_date"],
                "customer_id": row["customer_id"].strip(),
                "product": row["product"].strip(),
                "category": row["category"].strip(),
                "quantity": quantity,
                "unit_price": price,
                "revenue": round(quantity * price, 2)
                    if status == "completed" else 0.0,
                "status": status
            })

            seen_ids.add(order_id)

        except (ValueError, KeyError) as exc:
            rejected.append({
                "order_id": row.get("order_id", "unknown"),
                "reason": str(exc)
            })

    return clean, rejected


def load(rows, db=DB):
    """Load transformed records into SQLite."""
    db = Path(db)
    db.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(db) as connection:
        connection.execute("DROP TABLE IF EXISTS orders")

        connection.execute("""
            CREATE TABLE orders (
                order_id TEXT PRIMARY KEY,
                order_date TEXT,
                customer_id TEXT,
                product TEXT,
                category TEXT,
                quantity INTEGER,
                unit_price REAL,
                revenue REAL,
                status TEXT
            )
        """)

        connection.executemany("""
            INSERT INTO orders VALUES (
                :order_id, :order_date, :customer_id,
                :product, :category, :quantity,
                :unit_price, :revenue, :status
            )
        """, rows)

        connection.commit()

        return connection.execute(
            "SELECT COUNT(*) FROM orders"
        ).fetchone()[0]


def main():
    raw = extract()
    clean, rejected = transform(raw)
    loaded = load(clean)

    total_revenue = round(
        sum(row["revenue"] for row in clean
            if row["status"] == "completed"),
        2
    )

    print("\n========== RETAIL ETL PIPELINE ==========")
    print(f"Extracted rows : {len(raw)}")
    print(f"Loaded rows    : {loaded}")
    print(f"Rejected rows  : {len(rejected)}")
    print(f"Completed sales: INR {total_revenue:,.2f}")
    print(f"Database       : {DB}")
    print("ETL status     : SUCCESS")
    print("=========================================\n")


if __name__ == "__main__":
    main()
