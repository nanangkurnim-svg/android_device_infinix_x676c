#!/usr/bin/env python3
"""Validate the early boot dependency closure against an unpacked release."""
from pathlib import Path
import subprocess
import sys

root = Path(sys.argv[1])
files = {p.stem.replace('-', '_'): p for p in (root / 'modules').glob('*.ko')}
load = (root / 'modules.load').read_text().split()
early = Path(__file__).with_name('modules.load')
seen = set()


def visit(name):
    path = files[name.removesuffix('.ko').replace('-', '_')]
    if path.name in seen:
        return
    seen.add(path.name)
    deps = subprocess.check_output(['modinfo', '-F', 'depends', path], text=True)
    for dep in filter(None, deps.strip().split(',')):
        visit(dep)


for entry in early.read_text().split():
    visit(entry)
if 'ft3519' in files:
    visit('ft3519')
    seen.remove('ft3519.ko')
else:
    print('Pending: ft3519.ko')
missing = seen.difference(early.read_text().split())
if missing:
    sys.exit(f'Add to recovery/modules.load: {sorted(missing)}')
assert set(load) <= {p.name for p in files.values()}
print(len(files), 'available,', len(load), 'autoload,', len(seen), 'early (excluding touch)')
