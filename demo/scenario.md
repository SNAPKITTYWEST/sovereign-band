# Live Demo Script — SOVEREIGN BAND

## Setup (before demo)
1. `uv run main.py` — all three agents connect to Band room
2. Open Band room in browser — show BOB, AHMADBOT, EDUALC are live

## Demo Flow (3 minutes)

### Step 1 — Submit an enterprise governance task
Type in the Band room:
> "Review this vendor contract clause: The vendor may share anonymized usage data with third parties for product improvement purposes, with 30 days notice to client."

### Step 2 — BOB routes (automatic)
BOB receives the task, routes to AHMADBOT:
> "@AHMADBOT pressure test this vendor clause — find every gap"

### Step 3 — AHMADBOT finds gaps (automatic)
AHMADBOT responds with:
- Critical gap: "anonymized" is undefined — re-identification risk
- Boundary violation: 30 days notice ≠ 30 days consent
- Unproven assumption: "product improvement" scope is unbounded
- Gravity: 0.35

### Step 4 — EDUALC validates (automatic)
EDUALC receives AHMADBOT's findings, strips false positives, issues receipt:
> [EDUALC-RECEIPT] Validity: CONDITIONAL — 2 of 3 findings confirmed...

### Step 5 — BOB compiles and seals
BOB produces final governance report with WORM seal hash

### Step 6 — Show the chain
```python
from worm.seal import summary
print(summary())
# {'entries': 4, 'verified': True, 'latest': 'a3f8c91b...', 'agents': ['BOB', 'AHMADBOT', 'EDUALC']}
```

**The proof:** 4 sealed entries, chain verified, every action tamper-proof.
Most multi-agent systems log. We SEAL.
