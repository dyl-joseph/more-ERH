#!/usr/bin/env python3
"""Sequentially rerun every exact certificate for the larger-field revision.

Run from any working directory with:
    python scripts/check_larger_fields.py

The eight certificate programs write their full JSON witnesses beside
their sources. The two existing arithmetic checkers retain their existing
JSON locations. Concise per-program logs and a hashed run summary are
written to certificates/logs. All assertions must be enabled; no external
Python package or network access is required.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parent.parent
CERTIFICATES = ROOT / "certificates"
LOGS = CERTIFICATES / "logs"
CHECKS = [
    ("certificates/arithmetic.py", "certificates/arithmetic.json"),
    ("certificates/intervals.py", "certificates/intervals.json"),
    ("certificates/real_axis.py", "certificates/real_axis.json"),
    ("certificates/rectangle.py", "certificates/rectangle.json"),
    ("certificates/quadratic.py", "certificates/quadratic.json"),
    ("certificates/finite_height.py", "certificates/finite_height.json"),
    ("certificates/quadratic_half.py", "certificates/quadratic_half.json"),
    ("certificates/zero_brackets.py", "certificates/zero_brackets.json"),
    ("scripts/check_large_kummer.py", "large-kummer-checks.json"),
    ("scripts/check_cubic_cyclotomic.py", "cubic-cyclotomic-checks.json"),
]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if not __debug__:
        raise SystemExit("Run without -O or PYTHONOPTIMIZE: certificate assertions must be enabled.")
    LOGS.mkdir(parents=True, exist_ok=True)
    child_env = os.environ.copy()
    child_env.pop("PYTHONOPTIMIZE", None)
    child_env["PYTHONDONTWRITEBYTECODE"] = "1"
    started = time.monotonic()
    report = {
        "status": "running",
        "all_passed": False,
        "python_version": sys.version.split()[0],
        "mathematical_arithmetic": "Python integers with outward interval rounding; elapsed times are metadata only.",
        "theory_boundary": "Finite checks and analytic certificates use the classical arithmetic/theta identifications and error proofs in the manuscript; these computations are not a complete Lean formalization or a global ERH proof.",
        "checks": [],
    }
    report_path = LOGS / "summary.json"
    report_path.write_text(json.dumps(report, indent=2)+"\n")
    for index, (script_name, artifact_name) in enumerate(CHECKS, 1):
        script, artifact = ROOT / script_name, ROOT / artifact_name
        log_path = LOGS / (script.stem+".log")
        print(f"[{index}/{len(CHECKS)}] Running {script_name}", flush=True)
        check_started = time.monotonic()
        result = subprocess.run(
            [sys.executable, "-B", str(script)],
            cwd=ROOT,
            env=child_env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            check=False,
        )
        elapsed = round(time.monotonic()-check_started, 3)
        passed = result.returncode == 0 and artifact.is_file()
        log_path.write_text(
            f"Script: {script_name}\n"
            f"Exit code: {result.returncode}\n"
            f"Elapsed seconds: {elapsed}\n"
            f"Result: {'PASS' if passed else 'FAIL'}\n\n"
            + result.stdout
        )
        record = {
            "script": script_name,
            "script_sha256": sha256(script),
            "returncode": result.returncode,
            "passed": passed,
            "elapsed_seconds": elapsed,
            "log": str(log_path.relative_to(ROOT)),
            "artifact": artifact_name,
            "artifact_sha256": sha256(artifact) if artifact.is_file() else None,
        }
        report["checks"].append(record)
        report["elapsed_seconds"] = round(time.monotonic()-started, 3)
        report["status"] = "running" if passed else "failed"
        report_path.write_text(json.dumps(report, indent=2)+"\n")
        print(f"    {'PASS' if passed else 'FAIL'} ({elapsed:.3f}s); log: {record['log']}", flush=True)
        if not passed:
            print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
            raise SystemExit(result.returncode or 1)
    report["status"] = "passed"
    report["all_passed"] = True
    report["elapsed_seconds"] = round(time.monotonic()-started, 3)
    report_path.write_text(json.dumps(report, indent=2)+"\n")
    print(f"All {len(CHECKS)} exact checks passed in {report['elapsed_seconds']:.3f}s.", flush=True)
    print(f"Run summary: {report_path.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    main()
