#!/usr/bin/env bash
set -euo pipefail
# Runs on the machine being monitored. No elevated privileges needed.
python3 - <<'PYMON'
import json, os, platform, shutil, socket, time

def read_mem():
    result = {}
    try:
        for line in open('/proc/meminfo', encoding='utf-8'):
            key, value = line.split(':',1)
            result[key] = int(value.strip().split()[0]) * 1024
    except OSError:
        pass
    return result

mem = read_mem()
total = mem.get('MemTotal', 0)
available = mem.get('MemAvailable', 0)
output = {
  'hostname': socket.gethostname(),
  'timestamp_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
  'platform': platform.system(),
  'load_1m': round(os.getloadavg()[0],2),
  'cpu_count': os.cpu_count() or 1,
  'memory_total_bytes': total,
  'memory_available_bytes': available,
  'memory_used_percent': round((total-available)*100/total,1) if total else None,
  'filesystems': [],
}
# Only the root filesystem by default. Avoid WSL read-only mounts and duplicate device mounts.
for mount in ['/']:
    disk = shutil.disk_usage(mount)
    output['filesystems'].append({
      'mount': mount, 'total_bytes': disk.total,
      'free_bytes': disk.free,
      'used_percent': round(disk.used*100/disk.total,1) if disk.total else None
    })
print(json.dumps(output))
PYMON
