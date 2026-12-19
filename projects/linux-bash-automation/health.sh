#!/usr/bin/env bash
set -euo pipefail
printf 'Host: %s\n' "$(hostname)"
uptime
df -h
free -h
