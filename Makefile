# `make verify` — the one-command smoke check (toolchain + data + reachability).
# Mock targets (verify/test/golden) are the $0 floor. Cloud targets (deploy,
# agentcore-*) need YOUR OWN AWS credentials exported — never required to pass.
verify:
	@python3 -c "import sys; assert sys.version_info >= (3, 10), 'need Python 3.10+'; print('python', sys.version.split()[0], 'OK')"
	@python3 -c "import boto3; print('boto3 OK')" || (echo 'run: pip install -r requirements.txt' && exit 1)
	@MERIDIAN_AGENT_SRC=agent/src PYTHONPATH=agent/src python3 -m meridian_agent eval --suite golden --cases 10 --mock >/dev/null && echo 'golden gate (10-case smoke) OK'
	@python3 -c "import urllib.request,os; base=os.environ.get('MERIDIAN_BASE_URL','https://ik-fde-casestudy-bank.vercel.app/api/v1'); urllib.request.urlopen(base+'/health', timeout=10); print('Meridian platform reachable OK')" || echo 'platform unreachable (offline is fine — everything runs --mock)'
	@echo 'verify complete — you are ready. Start with week-15/demo (--mock needs no keys).'

test:
	cd agent && PYTHONPATH=src python3 -m pytest tests -q

golden:
	PYTHONPATH=agent/src python3 -m meridian_agent eval --suite golden --mock

# ── Cloud path: AWS Lambda (week-15/DEPLOY_IT_YOURSELF.md walks every step) ──
deploy:
	@echo '[cloud] needs your own AWS creds + week-15/demo/.env; mock floor is `make verify`'
	cd week-15/demo/deploy && ./deploy.sh

invoke:
	cd week-15/demo/deploy && ./invoke.sh 29

teardown:
	cd week-15/demo/deploy && ./teardown.sh

# ── Cloud path: Amazon Bedrock AgentCore Runtime (managed; same agent) ──────
agentcore-deploy:
	@echo '[cloud] needs your own AWS creds; reference log: week-15/demo/logs/deploy_agentcore.txt'
	cd week-15/demo/deploy/agentcore && agentcore configure --entrypoint app.py --name meridian_triage -dt direct_code_deploy && agentcore deploy

agentcore-invoke:
	cd week-15/demo/deploy/agentcore && agentcore invoke '{"dispute_id": 29}'

agentcore-destroy:
	cd week-15/demo/deploy/agentcore && agentcore destroy
