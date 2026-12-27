# OrbitSplit

OrbitSplit splits expenses and pays the resulting balances on Stellar testnet.
In the demo, Ana paid 90 XLM for dinner, Ben paid 30 for a taxi, and Cia
paid 12 for coffee. Cia owes Ana 34 XLM and Ben owes Ana 16 XLM.

## How it works

1. Use positive amounts in whole cents (0.01 XLM). The first participant
   covers any cents left over after an equal split.
2. OrbitSplit matches debtors with creditors in at most n-1 transfers for
   n people. A different pairing can sometimes use fewer transfers.
3. Each payment carries the SHA-256 hash of the group name and ordered
   transfers. Different expenses can produce the same transfers.
4. `verify` checks the Horizon transaction status and compares the memo with
   the demo plan. It exits with code 1 if either check fails. A matching memo
   alone does not verify the payment amount, sender, or recipient.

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
