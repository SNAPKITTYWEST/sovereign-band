import hashlib
import json
import os
from datetime import datetime, timezone

WORM_PATH = os.path.join(os.path.dirname(__file__), "chain.json")

def _load_chain():
    if not os.path.exists(WORM_PATH):
        return []
    with open(WORM_PATH) as f:
        return json.load(f)

def _save_chain(chain):
    with open(WORM_PATH, "w") as f:
        json.dump(chain, f, indent=2)

def seal(agent: str, action: str, content: str, room_id: str = "") -> str:
    chain = _load_chain()
    prev_hash = chain[-1]["hash"] if chain else "0" * 64

    entry = {
        "seq":       len(chain),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "agent":     agent,
        "action":    action,
        "room_id":   room_id,
        "content":   content[:500],
        "prev_hash": prev_hash,
    }

    raw = json.dumps(entry, sort_keys=True).encode()
    entry["hash"] = hashlib.sha256(raw).hexdigest()

    chain.append(entry)
    _save_chain(chain)
    return entry["hash"]

def verify() -> bool:
    chain = _load_chain()
    for i, entry in enumerate(chain):
        stored_hash = entry.pop("hash")
        raw = json.dumps(entry, sort_keys=True).encode()
        computed = hashlib.sha256(raw).hexdigest()
        entry["hash"] = stored_hash
        if computed != stored_hash:
            return False
        if i > 0 and entry["prev_hash"] != chain[i-1]["hash"]:
            return False
    return True

def latest() -> dict:
    chain = _load_chain()
    return chain[-1] if chain else {}

def summary() -> dict:
    chain = _load_chain()
    return {
        "entries":  len(chain),
        "verified": verify(),
        "latest":   chain[-1]["hash"][:16] if chain else "empty",
        "agents":   list({e["agent"] for e in chain}),
    }
