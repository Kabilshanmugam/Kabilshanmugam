#!/usr/bin/env python3
"""Collect safe Linux metrics, check thresholds, and optionally ask AI for advice."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone

from analyzer import analyze, summarize, ai_advice

SCRIPT = Path(__file__).with_name('health.sh')

def collect(host=None, user=None, timeout=15):
    if host:
        if not user:
            raise ValueError('--user is required with --host')
        # No shell=True: arguments remain separate; known SSH fingerprints are required.
        cmd = ['ssh','-o','BatchMode=yes','-o','ConnectTimeout=8',
               '-o','StrictHostKeyChecking=yes',f'{user}@{host}','bash -s']
        payload = SCRIPT.read_text(encoding='utf-8')
        run = subprocess.run(cmd,input=payload,capture_output=True,text=True,timeout=timeout,check=True)
    else:
        run = subprocess.run(['bash',str(SCRIPT)],capture_output=True,text=True,timeout=timeout,check=True)
    return json.loads(run.stdout)

def main():
    parser = argparse.ArgumentParser(description='AI-assisted Linux health monitor (read-only)')
    parser.add_argument('--host', help='Authorized remote Linux hostname or IP')
    parser.add_argument('--user', help='SSH username for remote mode')
    parser.add_argument('--sample', action='store_true', help='Use safe example metrics; no server required')
    parser.add_argument('--ai', action='store_true', help='Ask OpenAI for additional suggestions (opt-in, paid API)')
    parser.add_argument('--output', help='Optional path for a local JSON report')
    args = parser.parse_args()
    if args.user and not args.host:
        parser.error('--user requires --host')
    try:
        if args.sample:
            metrics = json.loads(Path(__file__).with_name('examples').joinpath('sample-health.json').read_text())
        else:
            metrics = collect(args.host,args.user)
        warnings = analyze(metrics)
        report = {'generated_utc':datetime.now(timezone.utc).isoformat(),
                  'metrics':metrics,'alerts':warnings,
                  'summary':summarize(metrics,warnings)}
        if args.ai:
            report['ai_recommendation'] = ai_advice(metrics,warnings)
        print(report['summary'])
        if args.ai:
            print('\nAI recommendation:\n'+report['ai_recommendation'])
        if args.output:
            dest=Path(args.output)
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
            print(f'Wrote report to {dest}')
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired, ValueError, json.JSONDecodeError) as exc:
        print(f'Monitoring failed: {exc}',file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
