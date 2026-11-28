"""Run an owner-installed read-only provider adapter using a bounded JSON contract."""
import json
import os
from pathlib import Path
import subprocess
import tempfile


def collect(config, job, source, today, timezone):
    adapters = config.get("adapters", {})
    if not isinstance(adapters, dict):
        raise RuntimeError("Local adapters must be configured by role.")
    entry = adapters.get(job, {})
    if not isinstance(entry, dict) or entry.get("provider") != source["provider"]:
        raise RuntimeError("Install and authorize an adapter for the selected provider in agent-runtime.json.")
    argv = entry.get("command")
    if not isinstance(argv, list) or not argv or not all(isinstance(arg, str) and arg for arg in argv):
        raise RuntimeError("The local adapter requires a command argument list.")
    exe = Path(argv[0])
    if not exe.is_absolute() or not exe.is_file() or not os.access(exe, os.X_OK):
        raise RuntimeError("Configure an absolute path to the authorized adapter executable.")
    request = {"version": 1, "job": job, "provider": source["provider"], "account": source["account_hint"],
               "scope": source["scope"], "date": today, "timezone": timezone,
               "previous_run": source.get("last")}
    limit = 60 * 1024
    with tempfile.TemporaryDirectory(prefix="today-connector-") as folder:
        # Output stays in an owner-only temporary directory. Never log connector stdout.
        with tempfile.TemporaryFile(dir=folder) as output:
            try:
                result = subprocess.run(argv, input=json.dumps(request).encode(), cwd=folder,
                                        stdout=output, stderr=subprocess.DEVNULL, timeout=120)
            except subprocess.TimeoutExpired:
                raise RuntimeError("The local source adapter timed out.")
            if result.returncode:
                raise RuntimeError("The local adapter failed. Check authorization and source scope.")
            output.seek(0)
            raw = output.read(limit + 1)
    if len(raw) > limit:
        raise RuntimeError("Adapter output exceeded the request limit. Use smaller pages.")
    try:
        return json.loads(raw)
    except (ValueError, UnicodeError):
        raise RuntimeError("The local adapter returned invalid JSON.")
