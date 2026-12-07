
def transform(rows):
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
