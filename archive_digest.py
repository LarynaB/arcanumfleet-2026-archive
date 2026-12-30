"""Deterministic 2026 Archive SHA-256 Digest & Solana Memo Attestation Builder."""

import hashlib
import json
from typing import Any, Dict, List

SOLANA_MEMO_PROGRAM_ID = "MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr"
SOLANA_MEMO_MAX_BYTES = 566


def build_solana_memo_attestation(owner: str, year: int, milestones: List[Dict[str, Any]]) -> Dict[str, Any]:
    canonical = json.dumps({"owner": owner, "year": year, "milestones": milestones}, sort_keys=True)
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    memo = f"arcanumfleet:{year}-archive:{digest}"
    return {
        "program": SOLANA_MEMO_PROGRAM_ID,
        "memo_utf8": memo,
        "memo_bytes": len(memo.encode("utf-8")),
        "within_limit": len(memo.encode("utf-8")) <= SOLANA_MEMO_MAX_BYTES,
        "sha256": digest,
    }
