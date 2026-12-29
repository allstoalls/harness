"""Run the checked-in web workspace with its matching translated libraries."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / 'workspace'


OWNERS = {
    'pcc_js': 'pcc-js',
    'pcc_node_runtime': 'pcc-node',
    'pcc_web': 'pcc-web',
    'pcc_electron': 'pcc-electron',
}
VENDORS = ('pcc_npm_immer', 'pcc_npm_zod', 'pcc_npm_zustand')


def verify_profile(root, names, abi):
    marker = root / 'profile.json'
    if not marker.is_file():
        raise ValueError(f'Missing workspace profile at {marker}')
    record = json.loads(marker.read_bytes())
    if (record.get('schema') != 'workspace-libraries-v1' or
            record.get('abi_sha256') != abi or record.get('packages') != list(names)):
        raise ValueError(f'Incompatible workspace profile at {marker}')
    actual = {}
    for name in names:
        folder = root / name
        if folder.is_symlink() or not folder.is_dir():
            raise ValueError(f'Missing workspace library {name}')
        for source in folder.rglob('*'):
            if source.is_symlink():
                raise ValueError('Linked files are not part of a generated profile')
            if source.is_file() and '__pycache__' not in source.parts:
                actual[str(source.relative_to(root))] = hashlib.sha256(source.read_bytes()).hexdigest()
    if not actual or actual != record.get('generated'):
        raise ValueError(f'Workspace library files differ at {root}')


def select(workspace=WORKSPACE, packages=None):
    record = json.loads((workspace / 'upstream.json').read_bytes())
    abi = record['abi_sha256']
    if len(abi) != 64 or not all(c in '0123456789abcdef' for c in abi):
        raise ValueError('Invalid workspace ABI')
    names = record['dependencies']
    if sorted(names) != sorted([*OWNERS, *VENDORS]):
        raise ValueError('Unexpected workspace dependency list')
    if packages is None:
        # A pre-profile checkout can still use an explicitly built library set.
        # Never match a partially upgraded checkout to an older generation.
        previous = workspace.parent / 'build/workspace' / abi
        markers = [workspace.parent.parent / n / 'workspace/profile.json' for n in OWNERS.values()]
        if previous.is_dir() and not any(m.exists() for m in markers):
            packages = previous
    if packages is not None:
        paths = {name: packages.resolve() for name in names}
    else:
        paths = {name: workspace.parent.parent / owner / 'workspace'
                 for name, owner in OWNERS.items()}
        for name, root in paths.items():
            verify_profile(root, [name], abi)
        vendor = workspace / 'dependencies'
        verify_profile(vendor, VENDORS, abi)
        paths.update({name: vendor for name in VENDORS})
    for name in ['harness', *names]:
        root = workspace if name == 'harness' else paths[name]
        module = root / name
        if name == 'harness':
            module /= '_translated'
        elif name in OWNERS and (module / 'runtime' / '_link.json').is_file():
            module /= 'runtime'
        link = module / '_link.json'
        if not link.is_file():
            raise ValueError(f'Missing matching workspace library at {link}')
        meta = json.loads(link.read_bytes())
        expected = '.'.join(module.relative_to(root).parts)
        if (meta['package'] != expected or meta['abi_sha256'] != abi
                or meta['runtime_owner'] != 'pcc_js.runtime'):
            raise ValueError(f'Incompatible workspace package {name}')
    return paths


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
    sys.path[:0] = [str(WORKSPACE), *dict.fromkeys(map(str, libraries.values()))]
    entry = importlib.util.find_spec('harness._translated.__main__')
    if not entry or Path(entry.origin).resolve() != WORKSPACE / 'harness/_translated/__main__.py':
        raise RuntimeError('Expected the workspace renderer from this checkout')
    sys.path.insert(0, str(ROOT / 'tools'))
    from workspace_host import configured_host
    with configured_host(ROOT.parent / 'pcc-electron/desktop', WORKSPACE / 'desktop-parent'):
        from harness._translated.__main__ import main as run
        return run()


if __name__ == '__main__':
    raise SystemExit(main())
