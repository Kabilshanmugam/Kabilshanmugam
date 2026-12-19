# AI-DevOps-Monitor

A lightweight, **AI-assisted Linux server monitoring learning project**, made for Ubuntu/WSL and remote Linux hosts. Uses Bash, Python, optional SSH, deterministic alerts, and an **opt-in** OpenAI API integration. No AI key or cloud account is needed to run the basic checks.

> **Portfolio learning sample:** AI-generated starter implementation. Not a production monitoring service. It has not been deployed to your servers. Review and test before use.

## Architecture

~~~text
Local Ubuntu / Authorized Remote Linux via SSH
                 |
          health.sh (JSON)
                 |
           monitor.py
                 |
      analyzer.py (threshold rules)
          /               \
    terminal + JSON       optional --ai
        report              OpenAI API
~~~

## Features

- Safe read-only monitoring: hostname, one-minute load, CPU count, memory and **Linux root filesystem** utilization.
- Local system checks or key-based SSH to a remote **Linux** host you control.
- Clear threshold alerts (disk >= 85%, memory >= 90%, load / CPU >= 1.5).
- JSON reports for future integration into scheduled jobs/dashboards.
- Sample metrics for testing without needing another computer.
- Optional OpenAI recommendations; disabled by default, costs may apply.
- Python standard library only for default mode.
- Tests using Python unittest.

## Requirements

Ubuntu / WSL 2 with bash and python3 (3.9+). SSH client is needed only for remote mode.

## Quick start

~~~bash
cd ~/kabilshanmugam
git pull
cd projects/AI-DevOps-Monitor
python3 monitor.py --sample
python3 monitor.py
python3 -m unittest discover -s tests -v
~~~

If your local clone has a different name, adjust the path.

### Expected sample result

~~~text
Linux health report: sample-linux-server
UTC time: 2026-01-01T00:00:00Z
Disk /: 95% used
Memory: 50% used
Load (1 min): 0.18
Alerts: 1
 - / disk 95% used
~~~

### Save a JSON report

~~~bash
python3 monitor.py --output reports/my-health.json
~~~

The reports/ directory is git-ignored. Review output before sharing reports, which may contain sensitive server details.

### Remote Linux via SSH

On an **authorized** remote Linux host, install Python 3, configure OpenSSH Server, and use SSH keys. Verify and trust the correct SSH host fingerprint interactively before enabling automation:

~~~bash
ssh user@192.168.1.20
~~~

Then from your own Ubuntu computer:

~~~bash
python3 monitor.py --host 192.168.1.20 --user user
~~~

Remote mode uses BatchMode=yes and StrictHostKeyChecking=yes. Password-only SSH won't work here; configure SSH keys. SSH access must be explicitly authorized. A native Windows target is not supported without a suitable Linux environment.

### Optional AI recommendations

AI is not needed for metric collection. Only enable it if you accept provider charges and the privacy implications of transmitting summary metrics.

~~~bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-ai.txt
# Securely set OPENAI_API_KEY in your environment (never commit it).
python3 monitor.py --ai
unset OPENAI_API_KEY
~~~

Only numerical metrics and alert messages are sent to the AI provider, not full logs or secrets. AI guidance is advisory and never executed automatically. OPENAI_MODEL may override the default model.

## Tests

~~~bash
bash -n health.sh
python3 -m unittest discover -s tests -v
python3 monitor.py --sample
~~~

Expected test result: OK (8 tests), with a single sample disk warning.

## Security and safety

- No root access or destructive commands required.
- Never commit API keys, .env, reports, credentials or SSH private keys.
- Validate SSH host fingerprints; use least-privilege access.
- Only monitor systems you own or have permission to administer.
- Threshold alerts are **not** learned anomaly detection or predictive AI.
- No dashboard, cron scheduling or automatic notifications are included yet.

## Suggested roadmap

1. Add cron scheduling with log rotation.
2. Build a Streamlit dashboard.
3. Add rate-limited notifications.
4. Add historical anomaly detection.
5. Add CloudWatch integration.

## License

MIT; see LICENSE.
