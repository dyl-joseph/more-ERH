#!/usr/bin/env python3
"""Check the new core with pinned mathlib, without building the ERH imports.

Requires the project's pinned mathlib checkout under .lake/packages/mathlib,
its cached dependencies, and the pinned Lean/Lake executables on PATH.
"""
from pathlib import Path
import os
import json
import re
import subprocess

repo = Path(__file__).resolve().parents[1]
mathlib = repo / '.lake/packages/mathlib'
out = repo / '.lake/build/lib/lean'
modules = ('Criticality', 'Transfer', 'ErrorBudget', 'NormBound',
           'S3Obstruction', 'EtaPositivity')

manifest = json.loads((repo / 'lake-manifest.json').read_text())
expected = next(p['rev'] for p in manifest['packages'] if p['name'] == 'mathlib')
actual = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=mathlib, text=True).strip()
if actual != expected:
    raise SystemExit(f'Wrong mathlib revision: expected {expected}, got {actual}')

required_lean = (repo / 'lean-toolchain').read_text().strip().rsplit(':v', 1)[1]
actual_lean = subprocess.check_output(['lean', '--short-version'], text=True).strip()
if actual_lean != required_lean:
    raise SystemExit(f'Wrong Lean version: expected {required_lean}, got {actual_lean}')
print(subprocess.check_output(['lean', '--version'], text=True).strip(), flush=True)
print(f'Mathlib revision: {actual}', flush=True)
lean_path = subprocess.check_output(['lake', 'env', 'printenv', 'LEAN_PATH'],
                                   cwd=mathlib, text=True).strip()
entries = [str((mathlib / p).resolve()) if not Path(p).is_absolute() else p
           for p in lean_path.split(os.pathsep) if p]
env = dict(os.environ, LEAN_PATH=os.pathsep.join([str(out), *entries]))
for name in modules:
    src = repo / f'lean/New/GeneralNumberFields/{name}.lean'
    dst = out / f'New/GeneralNumberFields/{name}.olean'
    dst.parent.mkdir(parents=True, exist_ok=True)
    print(f'Checking {src.relative_to(repo)}', flush=True)
    subprocess.run(['lean', '--root=' + str(repo / 'lean'), '-o', str(dst), str(src)],
                   cwd=repo, env=env, check=True)
print('Checking independent axiom audit', flush=True)
audit_file = repo / 'general_number_fields_core.lean'
audit = subprocess.check_output(['lean', '--root=' + str(repo), str(audit_file)],
                                cwd=repo, env=env, text=True)
print(audit, end='', flush=True)
used_axioms = {name.strip()
               for report in re.findall(r'depends on axioms:\s*\[([^]]*)\]', audit)
               for name in report.split(',') if name.strip()}
unexpected = used_axioms - {'propext', 'Classical.choice', 'Quot.sound'}
if unexpected:
    raise SystemExit(f'Unexpected axioms in core audit: {sorted(unexpected)}')
expected_reports = len(re.findall(r'^#print axioms ', audit_file.read_text(), re.MULTILINE))
actual_reports = len(re.findall(r"^'[^']+' (?:depends on axioms:|does not depend on any axioms)",
                               audit, re.MULTILINE))
if actual_reports != expected_reports:
    raise SystemExit(f'Missing axiom reports: expected {expected_reports}, got {actual_reports}')
print(f'Verified {actual_reports} audited declarations; unexpected axioms: none.', flush=True)
