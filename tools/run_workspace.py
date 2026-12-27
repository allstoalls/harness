"""Run the checked-in web workspace with its matching translated libraries."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / 'workspace'


def select(workspace=WORKSPACE, packages=None):
    record = json.loads((workspace / 'upstream.json').read_bytes())
    abi = record['abi_sha256']
    if len(abi) != 64 or not all(c in '0123456789abcdef' for c in abi):
        raise ValueError('Invalid workspace ABI')
    packages = (packages or workspace.parent / 'build' / 'workspace' / abi).resolve()
    prefix = workspace / 'harness' / '_translated'
    for name in ['harness', *record['dependencies']]:
        if not name.isidentifier():
            raise ValueError('Invalid package name')
        if name == 'harness':
            module = prefix
        else:
            module = packages / name
            if (module / 'runtime' / '_link.json').is_file():
                module /= 'runtime'
        link = module / '_link.json'
        if not link.is_file():
            raise ValueError(f'Missing matching workspace library at {link}')
        meta = json.loads(link.read_bytes())
        expected = '.'.join(module.relative_to(workspace if name == 'harness' else packages).parts)
        if (meta['package'] != expected or meta['abi_sha256'] != abi
                or meta['runtime_owner'] != 'pcc_js.runtime'):
            raise ValueError(f'Incompatible workspace package {name}')
    return packages


def verify_files(workspace=WORKSPACE):
    record = json.loads((workspace / 'upstream.json').read_bytes())
    for name, expected in record['generated'].items():
        path = (workspace / name).resolve()
        if not path.is_relative_to(workspace) or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f'Changed generated source {name}')
    return record['commit']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packages', type=Path, help='Directory containing the matching seven libraries')
    parser.add_argument('--verify', action='store_true', help='Verify sources and package linkage without startup')
    args = parser.parse_args()
    libraries = select(packages=args.packages)
    if args.verify:
        print('Verified workspace from', verify_files())
        return 0
    sys.dont_write_bytecode = True
    sys.path[:0] = [str(WORKSPACE), str(libraries)]
    entry = importlib.util.find_spec('harness._translated.__main__')
    if not entry or Path(entry.origin).resolve() != WORKSPACE / 'harness/_translated/__main__.py':
        raise RuntimeError('Expected the workspace renderer from this checkout')
    from harness._translated.__main__ import main as run
    return run()


if __name__ == '__main__':
    raise SystemExit(main())
