"""Pure settlement logic: no network, fully unit-testable."""
from dataclasses import dataclass
from decimal import Decimal, ROUND_DOWN

CENT = Decimal("0.01")

@dataclass(frozen=True)
class Expense:
    payer: str
    amount: Decimal
    participants: tuple
    label: str = ""

    def __post_init__(self):
        if not self.amount.is_finite() or self.amount <= 0:
            raise ValueError("amount must be finite and positive")
        if self.amount != self.amount.quantize(CENT):
            raise ValueError("amount must be a whole number of cents")
        if not self.participants:
            raise ValueError("participants must not be empty")
        if len(set(self.participants)) != len(self.participants):
            raise ValueError("participants must be unique")

@dataclass(frozen=True)
class Transfer:
    sender: str
    receiver: str
    amount: Decimal

def balances(expenses):
    """Net balance per person. Positive = should receive."""
    net = {}
    for e in expenses:
        share = (e.amount / len(e.participants)).quantize(CENT, rounding=ROUND_DOWN)
        remainder = e.amount - share * len(e.participants)
        net[e.payer] = net.get(e.payer, Decimal(0)) + e.amount
        for i, p in enumerate(e.participants):
            owed = share + (remainder if i == 0 else Decimal(0))
            net[p] = net.get(p, Decimal(0)) - owed
    return {k: v.quantize(CENT) for k, v in net.items()}

def settle(expenses):
    """Greedily clear balances in at most n-1 transfers."""
    net = {k: v for k, v in balances(expenses).items() if v != 0}
    debtors = sorted(([k, -v] for k, v in net.items() if v < 0), key=lambda x: -x[1])
    creditors = sorted(([k, v] for k, v in net.items() if v > 0), key=lambda x: -x[1])
    out, i, j = [], 0, 0
    while i < len(debtors) and j < len(creditors):
        pay = min(debtors[i][1], creditors[j][1])
        if pay > 0:
            out.append(Transfer(debtors[i][0], creditors[j][0], pay.quantize(CENT)))
        debtors[i][1] -= pay
        creditors[j][1] -= pay
        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1
    return out
