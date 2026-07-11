# `make verify` — the one-command smoke check (toolchain + data + reachability).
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
