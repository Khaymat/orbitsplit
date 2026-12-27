"""Stellar testnet settlement via Horizon + stellar-sdk."""
import base64
import hashlib, json
from decimal import Decimal

HORIZON = "https://horizon-testnet.stellar.org"
FRIENDBOT = "https://friendbot.stellar.org"

def receipt_memo(group, transfers):
    """Hash the group and ordered transfers for a Stellar hash memo."""
    payload = json.dumps(
        {"group": group,
         "transfers": [[t.sender, t.receiver, str(t.amount)] for t in transfers]},
        sort_keys=True).encode()
    return hashlib.sha256(payload).digest()

def fund(public_key):
    import requests
    r = requests.get(FRIENDBOT, params={"addr": public_key}, timeout=60)
    r.raise_for_status()
    return r.json()

def pay(secret, destination, amount_xlm, memo_hash):
    """Send a real testnet payment carrying the receipt hash as memo."""
    from stellar_sdk import Asset, HashMemo, Keypair, Network, Server, TransactionBuilder
    server = Server(HORIZON)
    kp = Keypair.from_secret(secret)
    account = server.load_account(kp.public_key)
    tx = (TransactionBuilder(account, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=100)
          .append_payment_op(destination, Asset.native(), str(Decimal(amount_xlm)))
          .add_memo(HashMemo(memo_hash))
          .set_timeout(60).build())
    tx.sign(kp)
    return server.submit_transaction(tx)

def verify(tx_hash, expected_memo=None):
    import requests
    r = requests.get(f"{HORIZON}/transactions/{tx_hash}", timeout=30)
    r.raise_for_status()
    d = r.json()
    result = {key: d[key] for key in ("hash", "ledger", "successful")}
    result["memo_type"] = d.get("memo_type")
    if expected_memo is not None:
        result["memo_matches"] = (
            d.get("memo_type") == "hash"
            and d.get("memo") == base64.b64encode(expected_memo).decode("ascii")
        )
    return result
