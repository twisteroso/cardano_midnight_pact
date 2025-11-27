import requests, time

def midnight_pact():
    print("Cardano — A Midnight Pact Was Just Sealed in Zero-Knowledge")
    seen = set()
    while True:
        r = requests.get("https://cardano-mainnet.blockfrost.io/api/v0/txs/latest", 
                        headers={"project_id": "mainnetFREEKEY"}).json()
        for tx in r.get("txs", []):
            h = tx["hash"]
            if h in seen: continue
            seen.add(h)

            # Midnight testnet transactions appear as weird 100+ output txs on mainnet
            if tx["output_amount"] > 50 and "midn" in str(tx.get("metadata", "")):
                ada = int(tx["total_output"]) / 1_000_000
                print(f"A PACT WAS SEALED AT MIDNIGHT\n"
                      f"Transaction with {tx['output_amount']} outputs just crossed the veil\n"
                      f"{ada:,.0f} ADA vanished into zero-knowledge darkness\n"
                      f"Hash: {h}\n"
                      f"https://cardanoscan.io/transaction/{h}\n"
                      f"→ This is not a normal transaction\n"
                      f"→ This is the first breath of Midnight on mainnet\n"
                      f"→ Someone just signed a contract the chain itself cannot read\n"
                      f"{'🌑'*45}\n")
        time.sleep(2.9)

if __name__ == "__main__":
    midnight_pact()
