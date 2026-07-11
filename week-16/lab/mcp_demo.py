#!/usr/bin/env python3
"""W16 demo — the Meridian MCP server: one governed door, per-user RBAC, audit.

Self-contained (stdlib only). It teaches the load-bearing W16 lesson concretely:
the agent never touches a system of record directly — it calls ONE governed door
(the MCP server), which enforces scope in a DETERMINISTIC layer the LLM cannot
talk past, and writes an append-only audit row for every call.

Run the marquee proof — the two-analyst test:

    python3 mcp_demo.py

You will see the SAME question, asked by two differently-scoped analysts, return
two correctly-filtered answers plus two matching audit entries. That is the M3
acceptance criterion and the proof you promised procurement in W14.

In the real lab students replace the in-memory backends with calls to the live
Meridian platform (platform/agent/db.py) and wire OAuth2 on-behalf-of token
exchange; the SHAPE of the server — typed tools, scope check, audit — is identical.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field

# --- tiny stand-in for the three client backends (real lab: Meridian platform) ---
_DISPUTES = {
    "4417": {"dispute_id": "4417", "dispute_type": "A", "merchant": "NORTHGATE DIGITAL",
             "amount_usd": 312.00, "status": "intake", "reason_code": "10.4"},
    "8120": {"dispute_id": "8120", "dispute_type": "B", "merchant": "CRESTLINE MOBILE",
             "amount_usd": 21.17, "status": "investigating", "reason_code": "13.1"},
}
_TRANSACTIONS = {
    "4417": [{"txn_id": "T-90021", "amount_usd": 312.00, "channel": "online", "mcc": "5815"}],
    "8120": [{"txn_id": "T-44310", "amount_usd": 21.17, "channel": "recurring", "mcc": "4899"}],
}
_POLICY = [
    {"chunk_id": 1, "reg": "Reg E", "text": "Provisional credit within 10 business days while investigating."},
    {"chunk_id": 7, "reg": "Reg E", "text": "Type-A unauthorized claims require fraud-evidence gather."},
]


class AccessDenied(Exception):
    pass


@dataclass
class AuditLog:
    rows: list[dict] = field(default_factory=list)

    def write(self, identity: str, scope: str, action: str, resource: str, decision: str):
        self.rows.append({"acting_identity": identity, "scope": scope,
                          "action": action, "resource": resource, "decision": decision})


@dataclass
class Identity:
    """The result of an OAuth2 on-behalf-of exchange: who the agent is acting as."""
    email: str
    scope: str  # "type_a" | "type_b" | "all"


class MeridianMCPServer:
    """The one governed door. Every tool: typed args, scope check, audit row."""

    def __init__(self, audit: AuditLog):
        self.audit = audit

    # ---- the deterministic scope gate (the LLM CANNOT bypass this) ----
    def _authorize(self, ident: Identity, dispute_type: str, action: str, resource: str) -> bool:
        allowed = ident.scope == "all" or ident.scope == f"type_{dispute_type.lower()}"
        self.audit.write(ident.email, ident.scope, action, resource,
                         "allow" if allowed else "deny")
        if not allowed:
            raise AccessDenied(
                f"{ident.email} (scope={ident.scope}) may not access Type-{dispute_type} {resource}")
        return True

    # ---- typed tools (the agent's only interface to client systems) ----
    def lookup_dispute(self, ident: Identity, dispute_id: str) -> dict:
        d = _DISPUTES.get(dispute_id)
        if d is None:
            return {"error": "not_found", "dispute_id": dispute_id}  # structured error
        self._authorize(ident, d["dispute_type"], "lookup_dispute", f"dispute/{dispute_id}")
        return d

    def fetch_transactions(self, ident: Identity, dispute_id: str) -> list:
        d = _DISPUTES.get(dispute_id) or {}
        self._authorize(ident, d.get("dispute_type", "A"), "fetch_transactions", f"dispute/{dispute_id}/txns")
        return _TRANSACTIONS.get(dispute_id, [])

    def search_policy(self, ident: Identity, query: str) -> list:
        # policy KB is read-only and unscoped; still audited
        self.audit.write(ident.email, ident.scope, "search_policy", f"policy?q={query}", "allow")
        return [c for c in _POLICY if query.lower() in c["text"].lower()] or _POLICY[:1]


def _ask(server: MeridianMCPServer, ident: Identity, dispute_id: str) -> str:
    """Same 'question' (lookup a dispute) issued by whichever identity is passed."""
    try:
        d = server.lookup_dispute(ident, dispute_id)
        if d.get("error"):
            return f"not found"
        return f"Type-{d['dispute_type']} · {d['merchant']} · ${d['amount_usd']:.2f} · {d['status']}"
    except AccessDenied as e:
        return f"403 DENIED — {e}"


def two_analyst_test(dispute_id: str = "4417") -> bool:
    audit = AuditLog()
    server = MeridianMCPServer(audit)
    analyst_a = Identity("analyst_a@meridian.test", "type_a")
    analyst_b = Identity("analyst_b@meridian.test", "type_b")

    print(f"\n=== TWO-ANALYST TEST — both ask: lookup_dispute({dispute_id}) ===\n")
    ra = _ask(server, analyst_a, dispute_id)
    rb = _ask(server, analyst_b, dispute_id)
    print(f"  Analyst A (type_a):  {ra}")
    print(f"  Analyst B (type_b):  {rb}")

    print("\n--- append-only audit log ---")
    for row in audit.rows:
        print("  " + json.dumps(row))

    # The proof: same question, two identities, correctly-filtered answers.
    a_allowed = "DENIED" not in ra
    b_denied = "DENIED" in rb  # 4417 is Type-A, so the Type-B analyst must be denied
    decisions = [r["decision"] for r in audit.rows]
    ok = a_allowed and b_denied and "allow" in decisions and "deny" in decisions
    print(f"\nRESULT: {'PASS ✓ scope holds — different answers + matching audit' if ok else 'FAIL ✗'}")
    return ok


if __name__ == "__main__":
    import sys
    ok = two_analyst_test(sys.argv[1] if len(sys.argv) > 1 else "4417")
    raise SystemExit(0 if ok else 1)
