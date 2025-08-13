
import time, json, hashlib, random

def mine_block(payload: str, difficulty: int = 2):
    prefix = "0" * max(1, difficulty)
    nonce = 0
    while True:
        block = {
            "ts": int(time.time()),
            "nonce": nonce,
            "payload": payload,
            "prev": "00deadbeef"
        }
        blob = json.dumps(block, sort_keys=True).encode()
        digest = hashlib.sha256(blob).hexdigest()
        if digest.startswith(prefix):
            block["hash"] = digest
            return block
        nonce += 1

def extract_payload(block_json: str):
    data = json.loads(block_json)
    return data["payload"]
