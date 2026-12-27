# Stellar Hacks: Full Orbit submission fields (DoraHacks, not submitted)

- Project name: OrbitSplit
- Tagline: Split group expenses, settle on Stellar, prove it with a receipt hash.
- Repo: https://github.com/Khaymat/orbitsplit
- Description: OrbitSplit computes cent-exact group balances, produces at most n-1 settlement transfers, executes each as a real Stellar testnet payment carrying a SHA-256 hash of the group name and ordered transfers as its memo, and checks the transaction status and memo on Horizon.
- Run: pip install -r requirements.txt; python -m orbitsplit.cli demo; python -m orbitsplit.cli settle; python -m orbitsplit.cli verify <tx_hash>; python -m unittest discover tests
- Testnet tx proof:
  - Cia to Ana 34 XLM: 019712c3a8c1c750162a3a5a0937482f065b337778dde47ae626575c504690d2
  - Ben to Ana 16 XLM: 0f22c379417dcddd998606c49aac0e6e21ec4e1f73ef7b57f0635ab54340da2f
- Deadline: 30 Dec 2026 03:00 WIB
