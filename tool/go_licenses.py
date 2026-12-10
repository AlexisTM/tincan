#!/usr/bin/env python3
"""Writes assets/licenses/go.txt: the license of every Go module linked into the bridge.

Run after changing gobridge's dependencies. Each module starts with a "=== <module>" line.
"""
import json
import os
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
BRIDGE = ROOT / 'gobridge'
OUT = ROOT / 'assets' / 'licenses' / 'go.txt'
TARGETS = ['linux', 'android', 'windows', 'darwin', 'ios']
NAMES = ('LICENSE', 'LICENCE', 'COPYING', 'PATENTS', 'NOTICE')


def modules():
    found = {}
    for goos in TARGETS:
        env = {**os.environ, 'GOOS': goos, 'CGO_ENABLED': '1'}
        out = subprocess.run(
            ['go', 'list', '-deps', '-json=Module', './...'],
            cwd=BRIDGE, env=env, check=True, capture_output=True, text=True).stdout
        for chunk in _objects(out):
            m = chunk.get('Module')
            if m and not m.get('Main'):
                found[m['Path']] = pathlib.Path(m['Dir'])
    return found


def _objects(text):
    dec, i = json.JSONDecoder(), 0
    while (i := _skip(text, i)) < len(text):
        obj, i = dec.raw_decode(text, i)
        yield obj


def _skip(text, i):
    while i < len(text) and text[i].isspace():
        i += 1
    return i


def texts(path):
    files = sorted(f for f in path.iterdir() if f.is_file() and f.name.upper().startswith(NAMES))
    if not files:
        raise SystemExit(f'no license file in {path}')
    return '\n\n'.join(f.read_text(errors='replace').strip() for f in files)


def main():
    goroot = pathlib.Path(subprocess.run(['go', 'env', 'GOROOT'], cwd=BRIDGE, check=True, capture_output=True, text=True).stdout.strip())
    parts = [('Go standard library', texts(goroot))]
    parts += [(name, texts(path)) for name, path in sorted(modules().items())]
    OUT.write_text(''.join(f'=== {name}\n{text}\n' for name, text in parts))
    print(f'{OUT.relative_to(ROOT)}: {len(parts)} modules')


if __name__ == '__main__':
    main()
