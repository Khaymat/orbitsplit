"""CLI: demo | settle | verify"""
import argparse, json
from decimal import Decimal
from .core import Expense, balances, settle
from . import stellar_client as sc

DEMO = [
    Expense("Ana", Decimal("90.00"), ("Ana", "Ben", "Cia"), "dinner"),
    Expense("Ben", Decimal("30.00"), ("Ana", "Ben", "Cia"), "taxi"),
    Expense("Cia", Decimal("12.00"), ("Ben", "Cia"), "coffee"),
]

def demo_memo(transfers):
    return sc.receipt_memo("demo-group", transfers)

def show(expenses):
    print("Balances:", {k: str(v) for k, v in balances(expenses).items()})
    transfers = settle(expenses)
    for t in transfers:
        print(f"  {t.sender} -> {t.receiver}: {t.amount} XLM")
    return transfers

def main():
    ap = argparse.ArgumentParser(prog="orbitsplit")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("demo")
    sub.add_parser("settle")
    v = sub.add_parser("verify"); v.add_argument("tx_hash")
    args = ap.parse_args()
    if args.cmd == "demo":
        show(DEMO)
    elif args.cmd == "verify":
        result = sc.verify(args.tx_hash, demo_memo(settle(DEMO)))
        print(json.dumps(result, indent=2))
        if not result["successful"] or not result["memo_matches"]:
            raise SystemExit(1)
    elif args.cmd == "settle":
        from stellar_sdk import Keypair
        transfers = show(DEMO)
        people = {p: Keypair.random() for p in ("Ana", "Ben", "Cia")}
        for name, kp in people.items():
            sc.fund(kp.public_key)
            print(f"funded {name}: {kp.public_key}")
        memo = demo_memo(transfers)
        for t in transfers:
            res = sc.pay(people[t.sender].secret,
                         people[t.receiver].public_key, t.amount, memo)
            print(f"settled {t.sender}->{t.receiver} {t.amount} XLM tx={res['hash']}")

if __name__ == "__main__":
    main()
