#!/usr/bin/env python3
"""Compile exactly the local Landau closure and the conditional closing step.

Requires the pinned Lean/Lake executables on PATH and the pinned Mathlib
checkout under .lake/packages/mathlib with its complete cache. Provision that
cache from the Mathlib checkout with `lake exe cache get Mathlib.lean`.
This script does not build the project's main ERH target or Hecke dependencies.
"""
from pathlib import Path
import argparse
import json
import os
import re
import subprocess
import time

repo = Path(__file__).resolve().parents[1]
mathlib = repo / '.lake/packages/mathlib'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--audit-only', action='store_true',
                    help='Use an already completed local build; do not recompile its sources.')
parser.add_argument('--build-dir', type=Path, default=Path('.lake/conditional-landau/lib/lean'),
                    help='Local olean output root, relative to the repository unless absolute.')
args = parser.parse_args()
# By default, isolate this check from the project's existing oleans.
out = args.build_dir if args.build_dir.is_absolute() else repo / args.build_dir
modules = (
    'Lib.Speed',
    'Lib.Base',
    'Lib.Adelic.Adeles.Basic',
    'Lib.General.Measure.IdempotentKernel',
    'Lib.Adelic.QuotientMeasure.Basic',
    'Lib.General.Groups.CongruenceSubgroups',
    'Lib.Adelic.Adeles.AdditiveCharacter',
    'Lib.General.NumberTheory.EmbeddingsAndDifferent',
    'Lib.General.NumberTheory.ImaginaryQuadraticField',
    'Lib.Analytic.EntireLFunction',
    'Lib.Analytic.Landau',
    'New.GeneralNumberFields.ConditionalLandau',
)

manifest = json.loads((repo / 'lake-manifest.json').read_text())
expected = next(p['rev'] for p in manifest['packages'] if p['name'] == 'mathlib')
actual = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=mathlib, text=True).strip()
if actual != expected:
    raise SystemExit(f'Wrong Mathlib revision: expected {expected}, got {actual}')
required_lean = (repo / 'lean-toolchain').read_text().strip().rsplit(':v', 1)[1]
actual_lean = subprocess.check_output(['lean', '--short-version'], text=True).strip()
if actual_lean != required_lean:
    raise SystemExit(f'Wrong Lean version: expected {required_lean}, got {actual_lean}')
print(subprocess.check_output(['lean', '--version'], text=True).strip(), flush=True)
print(f'Mathlib revision: {actual}', flush=True)
print('Audit-only: using previously compiled local modules' if args.audit_only else
      'Fresh local build: 11 original modules and ConditionalLandau', flush=True)

lean_path = subprocess.check_output(['lake', 'env', 'printenv', 'LEAN_PATH'],
                                   cwd=mathlib, text=True).strip()
entries = [str((mathlib / p).resolve()) if not Path(p).is_absolute() else p
           for p in lean_path.split(os.pathsep) if p]
env = dict(os.environ, LEAN_PATH=os.pathsep.join([str(out), *entries]))
flags = ['--tstack=400000', '-DautoImplicit=false', '-DrelaxedAutoImplicit=false',
         '-DmaxSynthPendingDepth=3', '-DmaxHeartbeats=4000000']
for module in (() if args.audit_only else modules):
    relative = module.replace('.', '/')
    src = repo / f'lean/{relative}.lean'
    dst = out / f'{relative}.olean'
    dst.parent.mkdir(parents=True, exist_ok=True)
    print(f'Checking {module}', flush=True)
    started = time.monotonic()
    subprocess.run(['lean', *flags, '--root=' + str(repo / 'lean'),
                    '-o', str(dst), str(src)], cwd=repo, env=env, check=True)
    print(f'Passed {module} ({time.monotonic() - started:.1f}s)', flush=True)

print('Checking Landau and conditional theorem axiom reports', flush=True)
audit_file = repo / 'conditional_landau.lean'
audit = subprocess.check_output(['lean', *flags, '--root=' + str(repo), str(audit_file)],
                                cwd=repo, env=env, text=True)
print(audit, end='', flush=True)
used_axioms = {name.strip()
               for report in re.findall(r'depends on axioms:\s*\[([^]]*)\]', audit)
               for name in report.split(',') if name.strip()}
unexpected = used_axioms - {'propext', 'Classical.choice', 'Quot.sound'}
if unexpected:
    raise SystemExit(f'Unexpected axioms: {sorted(unexpected)}')
expected_reports = len(re.findall(r'^#print axioms ', audit_file.read_text(), re.MULTILINE))
actual_reports = len(re.findall(r"^'[^']+' (?:depends on axioms:|does not depend on any axioms)",
                               audit, re.MULTILINE))
if actual_reports != expected_reports:
    raise SystemExit(f'Missing axiom reports: expected {expected_reports}, got {actual_reports}')
print(f'Verified {actual_reports} audited declarations; unexpected axioms: none.', flush=True)
