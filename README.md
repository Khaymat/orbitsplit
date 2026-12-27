# OrbitSplit

Split group expenses, settle the difference on Stellar, and prove it with a
receipt hash anyone can verify on Horizon.

## Why

Group trips and shared flats still end with screenshots and trust. OrbitSplit
computes who owes whom with the fewest possible transfers, executes each
settlement as a real Stellar payment, and binds the whole expense sheet to
every payment through a SHA-256 memo hash. Anyone with the transaction hash
can verify the settlement happened and that it matches the sheet.

## How it works

1. Expenses are recorded with payer, amount, and participants.
2. Net balances are computed cent-exact (remainder assigned deterministically).
3. A greedy algorithm produces at most n-1 transfers that clear all balances.
4. Each transfer is paid on Stellar testnet with a hash memo of the sheet.
5. `verify` re-reads the transaction from Horizon.

## Run it

```bash
pip install -r requirements.txt
python -m orbitsplit.cli demo      # offline settlement math
python -m orbitsplit.cli settle    # fund 3 testnet accounts, settle for real
python -m orbitsplit.cli verify <tx_hash>
python -m unittest discover tests  # unit tests
```

No secrets needed: `settle` generates throwaway testnet keypairs and funds
them via Friendbot.

## On-chain proof

Testnet settlement transactions from the demo run are listed in
`DEMO_PROOF.md` with Horizon links.

## Status

Hackathon build for Stellar Hacks: Full Orbit (Dec 2026). Testnet only;
mainnet needs real key management and asset choice (XLM or a stablecoin),
which are intentionally out of scope here.

## License

MIT
