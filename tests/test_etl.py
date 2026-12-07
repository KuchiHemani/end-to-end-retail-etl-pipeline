
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from etl import transform


def sample_order(**overrides):
    order = {
        "order_id": "1",
        "order_date": "2026-01-01",
        "customer_id": "C1",
        "product": "Book",
        "category": "Books",
        "quantity": "2",
        "unit_price": "100",
        "status": "completed"
    }
    order.update(overrides)
    return order


class TestRetailETL(unittest.TestCase):

    def test_completed_revenue(self):
        rows, bad = transform([sample_order()])
        self.assertEqual(rows[0]["revenue"], 200.0)
        self.assertEqual(len(bad), 0)

    def test_cancelled_revenue_is_zero(self):
        rows, bad = transform([
            sample_order(status="cancelled")
        ])
        self.assertEqual(rows[0]["revenue"], 0.0)
        self.assertEqual(len(bad), 0)

    def test_returned_revenue_is_zero(self):
        rows, bad = transform([
            sample_order(status="returned")
        ])
        self.assertEqual(rows[0]["revenue"], 0.0)
        self.assertEqual(len(bad), 0)

    def test_invalid_quantity_rejected(self):
        rows, bad = transform([
            sample_order(quantity="0")
        ])
        self.assertEqual(len(rows), 0)
        self.assertEqual(len(bad), 1)

    def test_negative_price_rejected(self):
        rows, bad = transform([
            sample_order(unit_price="-10")
        ])
        self.assertEqual(len(rows), 0)
        self.assertEqual(len(bad), 1)

    def test_duplicate_order_rejected(self):
        rows, bad = transform([
            sample_order(),
            sample_order()
        ])
        self.assertEqual(len(rows), 1)
        self.assertEqual(len(bad), 1)

    def test_invalid_status_rejected(self):
        rows, bad = transform([
            sample_order(status="pending")
        ])
        self.assertEqual(len(rows), 0)
        self.assertEqual(len(bad), 1)


if __name__ == "__main__":
    unittest.main()
