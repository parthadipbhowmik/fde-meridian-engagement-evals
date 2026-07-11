# Deploy It Yourself — from clone to a running agent in the client's estate

**Week 15 take-home.** By the end of this you will have deployed the Meridian
triage agent to **AWS Lambda**, invoked it, and watched its recommendation land
as a **ticket in the live Ops Console** — the complete circle, running from *your*
deployment, not the instructor's laptop. That is real production-deployment
experience, and it is the sentence that belongs on your resume:

> *"I deployed an AI agent into a client-style AWS estate — reading the client's
> API, reasoning on Bedrock, guardrailed — and closed the loop back into their
> product."*

Everything here uses the exact scripts in `demo/deploy/`. Nothing is faked: the
agent really runs on Bedrock and really writes to the live platform.

---

## Prerequisites

- **An AWS account with credentials** exported in your shell (`AWS_ACCESS_KEY_ID`,
  `AWS_SECRET_ACCESS_KEY`) or configured via `aws configure`. You need permission —
  in AWS's permission system, IAM — to create an IAM role and a Lambda function,
  and to invoke Bedrock.
- **Python 3.11+** and the `demo/` folder from this repo.
- **Your issued `MERIDIAN_API_KEY`** (a `mrdn_…` key — the instructor mints one
  per learner). This scopes what your agent can read/write in the platform.
- `awscli` v2 and `openssl` on your PATH (both standard on macOS/Linux).

You do **not** need the platform source, a database, or a paid service. The
agent talks to the hosted API at `https://ik-fde-casestudy-bank.vercel.app/api/v1`.

---

## Step 1 — Clone and configure

```bash
# from the repo root
cd course/week-15/demo
cp .env.example .env
```

Open `.env` and set your key (leave the rest as-is):

```
MERIDIAN_BASE_URL=https://ik-fde-casestudy-bank.vercel.app/api/v1
MERIDIAN_API_KEY=mrdn_<your issued key>
BEDROCK_REGION=us-east-1
MODEL_FAST=bedrock/converse/us.anthropic.claude-haiku-4-5-20251001-v1:0
MODEL_SMART=bedrock/converse/us.anthropic.claude-sonnet-4-5-20250929-v1:0
```

> `.env` is git-ignored. Never commit a key. AWS credentials live in your shell
> or `~/.aws`, **not** in this file.

**Secrets management — the part that outlives this exercise.** The `.env` file and
the Lambda's env var are **rung 1 of the secrets ladder**: acceptable for a pilot
you tear down the same day, and already one leak away from a git commit. Rung 2 is
**AWS Secrets Manager or SSM Parameter Store** — the deployed function fetches the
key at runtime under its IAM role (`secretsmanager:GetSecretValue` on one named
secret; the boto3 one-liner is in `notebook.ipynb` §6 and in the production note
inside `deploy/handler.py`), and rotation becomes a schedule instead of a hope.
Rung 3, on a managed runtime, is the **AgentCore Identity vault** — OAuth tokens,
the agent acting *as* a user, scoped and audited. Whichever rung you're on, the
rules don't change: **never in git, never in a slide, rotate on suspicion.** And
notice the worked example you already hold: your per-learner `mrdn_` key. A key
that is scoped to you and revocable in one call **is** the security model — if it
leaks, the blast radius is one learner's sandbox scope and the fix is one
revocation, with every write it ever made attributed to your `learner_id`.

## Step 2 — Prove it locally in `--mock` first

Always run offline before you touch the cloud. `--mock` uses a deterministic
stand-in brain and the bundled fixture — zero network, zero cost, always green:

```bash
python3 demo1_primitives.py --mock          # should end: "final agent: Evidence"
python3 demo2_pipeline.py --mock             # the full pipeline + the write-back
```

If `--mock` works, your logic is sound and any later failure is *environmental*
(creds, IAM, region) — which is exactly what you want to isolate before deploying.

## Step 3 — Deploy to AWS Lambda

```bash
cd deploy
./deploy.sh
```

What `deploy.sh` creates (all named `meridian-w15-*`, all removed by teardown):

| Resource | Name | Purpose |
|---|---|---|
| IAM role | `meridian-w15-agent-role` | lets the Lambda write logs + call Bedrock (streaming invoke) |
| Lambda function | `meridian-w15-agent` | `python3.12`, runs `handler.py`, 60s timeout, 256 MB |
| Function URL | (printed) | an HTTPS endpoint, gated by an `X-Demo-Token` header |

On success it prints the URL and token and saves them to `.last-url` /
`.last-token` for the next step. Expect it to take ~20–30 seconds (it pauses for
IAM to propagate — see Issues below).

## Step 4 — Invoke it, and watch the circle close

```bash
./invoke.sh 29
```

`invoke.sh` calls your deployed agent for dispute 29. It returns:

```json
{
  "dispute_id": 29,
  "guardrail_tripped": false,
  "ticket_id": "9000000042",
  "recommendation": "Reg E provisional credit ... [chunk 24] ...",
  "see_it_live": "https://ik-fde-casestudy-bank.vercel.app/disputes/29"
}
```

Open the `see_it_live` URL (log in as a seeded analyst, e.g.
`jason.soto@meridianbank.com`, email-only), scroll to **Linked tickets**, and
refresh: **your deployed agent's recommendation is now a ticket in the product.**
That is the complete circle — problem seen in the product (W13) → solution landed
in the product, deployed by you.

## Step 5 — Tear it down

```bash
./teardown.sh
```

This deletes the Lambda, the Function URL, and the IAM role. **Do this every
time.** Idle deployments are silent burn — the W14 cost lesson, made muscle
memory. An FDE who leaves a pilot's cloud budget bleeding does not get the
renewal.

---

## Deployment issues you'll hit — and how an FDE handles them

Every one of these actually happened while building this deployment. None are
exotic; you *will* meet them on real client work. The skill is recognizing the
failure mode and knowing the one-line fix.

### 1. "AssumeRole" / role-not-found on the very first deploy
- **Problem:** the first `deploy.sh` fails creating the Lambda with an error
  that the role can't be assumed or isn't found — even though you just created it.
- **Why:** **IAM is eventually consistent.** A brand-new role takes a few seconds
  to propagate across AWS before Lambda can use it. (Building this, the first
  deploy failed with an AssumeRole error that was simply *gone* on a retry ~8
  seconds later.)
- **Fix:** wait and retry. `deploy.sh` already `sleep`s after creating the role;
  if you script your own, add a short backoff or poll until the role is usable.

### 2. The public Function URL returns `{"Message": "Forbidden"}` (403)
- **Problem:** the URL deploys fine, the resource policy is correct, but every
  `curl` to it returns 403.
- **Why:** **some organizations block public Lambda Function URLs with a company-wide
  AWS rule** (a Service Control Policy — an "SCP" — denying `FunctionUrlAuthType=NONE`).
  Your account-level policy can't override an org-wide SCP.
- **Fix:** don't fight the org — invoke the function directly with a signed call:
  `aws lambda invoke` (IAM-authenticated). **`invoke.sh` already detects the 403
  and auto-falls back** to a signed invoke, so you get the same result. Lesson:
  the client's guardrails are part of the problem statement; design for them.

### 3. `ResourceConflictException: update in progress`
- **Problem:** re-running the deploy (or updating code then config immediately)
  throws "The operation cannot be performed at this time. An update is in
  progress for resource …".
- **Why:** Lambda updates are **asynchronous**; a second update lands while the
  first is still settling.
- **Fix:** `aws lambda wait function-updated --function-name <fn>` between calls.
  `deploy.sh` already waits; if you automate deploys, never fire config right
  after code without waiting.

### 4. The deploy script aborts on a missing value
- **Problem:** the script exits immediately with `MERIDIAN_API_KEY: unbound
  variable` (or similar) and does nothing.
- **Why:** the scripts run under `set -u` (fail on any unset variable) — a safety
  feature, but it means a half-filled `.env` stops you cold.
- **Fix:** the scripts read `.env` defensively and fail with a clear message
  (`: "${MERIDIAN_API_KEY:?set MERIDIAN_API_KEY …}"`). If you hit it, your `.env`
  is missing a value — fill it in. Fail loud and early beats fail weird and late.

### 5. `AccessDeniedException` when the agent calls the model
- **Problem:** local `--mock` is green, but the deployed agent (or a live run)
  gets AccessDenied invoking the model.
- **Why:** **enterprise IAM often restricts which invoke paths you may use** —
  e.g. only the streaming API is permitted, or only certain model IDs.
- **Fix:** **stream by default** (`ConverseStream` / `Runner.run_streamed`) — it's
  robust across restrictive policies and gets first tokens to the user sooner.
  Read the IAM policy before you write the agent; permissions are part of the
  problem statement, not an afterthought.

### 6. The framework "just works" locally but leaks one layer down
- **Problem:** a tool-using agent errors on Bedrock with a message about a missing
  `tools=` parameter, even though it ran elsewhere.
- **Why:** the **LiteLLM → Bedrock bridge** needs `litellm.modify_params = True`
  to carry tool-call history correctly. The abstraction is leaky at exactly the
  spot that matters.
- **Fix:** it's set for you in the demos. The lesson: **know the layer beneath
  your framework** — the last 5% of a bridge is where demos become shipped systems.

### 7. Cold starts and right-sizing
- **Problem:** the first invoke after a deploy (or after idle time) is noticeably
  slower.
- **Why:** Lambda cold-starts the container. Under-provisioned memory also slows
  CPU (memory and CPU scale together on Lambda).
- **Fix:** size `--memory-size` for the work (256 MB is fine here), keep the
  package small (this one is `handler.py` + boto3, no layers), and warm the path
  before a live demo. For steady traffic, consider provisioned concurrency or
  AgentCore Runtime.

### 8. Credentials expire mid-session
- **Problem:** everything worked an hour ago; now every AWS call says the token
  is invalid.
- **Why:** temporary/rotated credentials expire; managed training accounts often
  rotate keys on a schedule.
- **Fix:** re-`aws sts get-caller-identity` before you start; re-export fresh
  creds when it fails. Keep `--mock` as the always-available fallback so a dead
  key never blocks your progress.

---

## The one-command sanity loop

```bash
python3 demo/demo1_primitives.py --mock   # logic is sound
cd demo/deploy && ./deploy.sh             # in the cloud
./invoke.sh 29                            # closes the circle -> ticket in the console
./teardown.sh                             # leave nothing running
```

If step 1 passes and a later step fails, the problem is **environmental** — walk
the Issues list above. That triage instinct (isolate logic from environment, then
name the failure mode) is what the exercise is really teaching.
