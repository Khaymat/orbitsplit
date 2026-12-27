import unittest
from decimal import Decimal
from orbitsplit.core import Expense, balances, settle
from orbitsplit.stellar_client import receipt_memo

class TestCore(unittest.TestCase):
    def test_balances_sum_zero(self):
        e = [Expense("A", Decimal("90"), ("A", "B", "C"))]
        self.assertEqual(sum(balances(e).values()), Decimal("0.00"))

    def test_settle_clears(self):
        e = [Expense("A", Decimal("90"), ("A", "B", "C")),
             Expense("B", Decimal("30"), ("A", "B", "C"))]
        net = dict(balances(e))
        for t in settle(e):
            net[t.sender] += t.amount
            net[t.receiver] -= t.amount
        self.assertTrue(all(v == 0 for v in net.values()))

    def test_uneven_split_remainder(self):
        e = [Expense("A", Decimal("10.00"), ("A", "B", "C"))]
        self.assertEqual(sum(balances(e).values()), Decimal("0.00"))

    def test_minimal_transfers(self):
        e = [Expense("A", Decimal("60"), ("A", "B", "C", "D"))]
        self.assertLessEqual(len(settle(e)), 3)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            Expense("A", Decimal("0"), ("A",))

    def test_memo_deterministic(self):
        t = settle([Expense("A", Decimal("10"), ("A", "B"))])
        self.assertEqual(receipt_memo("g", t), receipt_memo("g", t))
        self.assertEqual(len(receipt_memo("g", t)), 32)

if __name__ == "__main__":
    unittest.main()
