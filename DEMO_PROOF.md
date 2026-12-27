# On-chain proof (Stellar testnet)

Demo group: Ana paid 90, Ben paid 30, Cia paid 12. Settlement: Cia -> Ana
34 XLM, Ben -> Ana 16 XLM, each carrying the SHA-256 receipt hash of the
group name and ordered transfers as memo.

- Cia -> Ana 34 XLM: `019712c3a8c1c750162a3a5a0937482f065b337778dde47ae626575c504690d2`
  https://horizon-testnet.stellar.org/transactions/019712c3a8c1c750162a3a5a0937482f065b337778dde47ae626575c504690d2
- Ben -> Ana 16 XLM: `0f22c379417dcddd998606c49aac0e6e21ec4e1f73ef7b57f0635ab54340da2f`
  https://horizon-testnet.stellar.org/transactions/0f22c379417dcddd998606c49aac0e6e21ec4e1f73ef7b57f0635ab54340da2f

Verify locally: `python -m orbitsplit.cli verify <tx_hash>`
