import base64
import unittest
from unittest.mock import patch
from decimal import Decimal
from orbitsplit.cli import main
from orbitsplit.core import Expense, balances, settle
from orbitsplit.stellar_client import receipt_memo, verify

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

    def test_transfer_bound(self):
        e = [Expense("A", Decimal("60"), ("A", "B", "C", "D"))]
        self.assertLessEqual(len(settle(e)), 3)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            Expense("A", Decimal("0"), ("A",))

    def test_rejects_fractional_cents_and_nonfinite_amounts(self):
        for value in ("0.005", "NaN", "Infinity"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Expense("A", Decimal(value), ("B",))

    def test_remainder_goes_to_first_participant(self):
        e = Expense("P", Decimal("0.050"), ("A", "B", "C"))
        self.assertEqual(balances([e]), {
            "P": Decimal("0.05"), "A": Decimal("-0.03"),
            "B": Decimal("-0.01"), "C": Decimal("-0.01"),
        })

    @patch("requests.get")
    def test_verify_compares_hash_memo(self, get):
        memo = receipt_memo("group", [])
        tx = {"hash": "abc", "ledger": 1, "successful": True, "memo_type": "hash",
              "memo": base64.b64encode(memo).decode("ascii")}
        get.return_value.json.return_value = tx
        self.assertTrue(verify("abc", memo)["memo_matches"])
        self.assertFalse(verify("abc", receipt_memo("other", []))["memo_matches"])
        tx["memo_type"] = "text"
        self.assertFalse(verify("abc", memo)["memo_matches"])

    @patch("sys.argv", ["orbitsplit", "verify", "abc"])
    @patch("builtins.print")
    @patch("orbitsplit.cli.sc.verify")
    def test_verify_exit_status(self, lookup, output):
        for success, match in [(False, True), (True, False), (True, True)]:
            lookup.return_value = {"successful": success, "memo_matches": match}
            with self.subTest(success=success, match=match):
                if success and match:
                    main()
                else:
                    with self.assertRaises(SystemExit) as error:
                        main()
                    self.assertEqual(error.exception.code, 1)

    def test_memo_deterministic(self):
        t = settle([Expense("A", Decimal("10"), ("A", "B"))])
        self.assertEqual(receipt_memo("g", t), receipt_memo("g", t))
        self.assertEqual(len(receipt_memo("g", t)), 32)

if __name__ == "__main__":
    unittest.main()
