"""Meridian triage agent on Amazon Bedrock AgentCore Runtime.

The SAME sense->think->guard->act pipeline as the Lambda deploy (../handler.py),
re-homed onto the managed runtime that supplementary/agentcore.md teaches:

    1. receives {"dispute_id": N} via `agentcore invoke`
    2. reads the dispute + evidence from the LIVE Meridian API   (sense)
    3. reasons over Reg E policy on Bedrock (Claude Haiku 4.5)   (think)
    4. runs the citation tripwire                                 (guard)
    5. writes the recommendation back as a ticket                 (act)

What changed vs Lambda, and why it's the lesson:
  - no DEMO_TOKEN header — AgentCore invocations are IAM-authed at the door
    (and AgentCore Identity is the production OBO answer, see W16)
  - no 15-minute ceiling — sessions run in per-session microVMs
  - the wrapper is 3 lines: BedrockAgentCoreApp + @app.entrypoint + app.run()

Runtime deps: bedrock-agentcore + boto3 + stdlib. See requirements.txt.
"""
import json
import os
import re
import urllib.request
import uuid

import boto3
from bedrock_agentcore import BedrockAgentCoreApp

BASE_URL = os.environ["MERIDIAN_BASE_URL"]
API_KEY = os.environ["MERIDIAN_API_KEY"]
MODEL_ID = os.environ.get(
    "MODEL_ID", "us.anthropic.claude-haiku-4-5-20251001-v1:0")

CITATION = re.compile(r"\[chunks?\s*\d[\d,\s–—-]*\]", re.I)  # [chunk 24] or [chunks 21-24, 4]
MONEY_CLAIM = re.compile(r"provisional credit|refund|reimburse", re.I)

bedrock = boto3.client("bedrock-runtime")
app = BedrockAgentCoreApp()


def _meridian(path, method="GET", body=None, idem_key=None):
    req = urllib.request.Request(
        BASE_URL + path, method=method,
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": f"Bearer {API_KEY}",
                 "Content-Type": "application/json",
                 **({"Idempotency-Key": idem_key} if idem_key else {})})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read())


def _claude(prompt, max_tokens=500):
    resp = bedrock.converse_stream(
        modelId=MODEL_ID,
        messages=[{"role": "user", "content": [{"text": prompt}]}],
        inferenceConfig={"maxTokens": max_tokens, "temperature": 0.2})
    return "".join(
        ev["contentBlockDelta"]["delta"].get("text", "")
        for ev in resp["stream"] if "contentBlockDelta" in ev)


@app.entrypoint
def invoke(payload):
    dispute_id = int((payload or {}).get("dispute_id", 29))

    # 1-2. SENSE — read the product
    d = _meridian(f"/disputes/{dispute_id}")["dispute"]
    ev = _meridian(f"/disputes/{dispute_id}/evidence")["evidence"]
    chunks = _meridian("/policies?query=regulation+e+provisional+credit")["chunks"][:6]

    # 3. THINK — one grounded Bedrock call
    policy_text = "\n".join(
        f"[chunk {c['chunk_id']}] {c['section']}: {c['content']}" for c in chunks)
    answer = _claude(
        "You are the Policy agent at Meridian Bank.\n"
        f"Dispute: {json.dumps({k: str(d.get(k)) for k in ('dispute_id','dispute_type','reason_code','amount_cents','sla_breached','reg_e_due_at','provisional_credit_issued')})}\n"
        f"Evidence on file: {len(ev)} artifact(s) across "
        f"{len({e['source_system'] for e in ev})} system(s).\n"
        f"Policy context:\n{policy_text}\n\n"
        "In 3-4 sentences: does Regulation E provisional credit apply, and what "
        "should the analyst do? Every provisional-credit statement MUST cite its "
        "chunk as [chunk NN]. End with one line "
        "'RECOMMENDATION: <ISSUE_PROVISIONAL_CREDIT | DENY | HUMAN_REVIEW>'.")

    # 4. GUARD — the tripwire travels WITH the agent into production
    guarded = bool(MONEY_CLAIM.search(answer)) and not CITATION.search(answer)
    subject = ("HUMAN REVIEW NEEDED — guardrail tripped (AgentCore agent)"
               if guarded else f"AgentCore-agent recommendation — dispute {dispute_id}")
    text = ("[guardrail-blocked output withheld] Uncited money-moving claim; "
            "a human analyst must decide." if guarded else answer)

    # 5. ACT — write back into the product (idempotent)
    ticket = _meridian(
        f"/disputes/{dispute_id}/tickets", "POST",
        {"channel": "chat", "subject": subject, "body": text[:1800]},
        idem_key=f"agentcore-{dispute_id}-{uuid.uuid4().hex[:8]}")["ticket"]

    return {
        "dispute_id": dispute_id,
        "guardrail_tripped": guarded,
        "ticket_id": ticket["ticket_id"],
        "recommendation": text,
        "see_it_live": BASE_URL.replace("/api/v1", "") + f"/disputes/{dispute_id}",
    }


if __name__ == "__main__":
    app.run()
