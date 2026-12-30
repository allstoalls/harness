"""Stage only the recorded desktop application, linked modules and their notices."""

import hashlib
import importlib.util
import json
from pathlib import Path, PurePosixPath
import re
import shutil


LIBRARIES = {'pcc_js': 'pcc-js', 'pcc_node_runtime': 'pcc-node',
             'pcc_web': 'pcc-web', 'pcc_electron': 'pcc-electron'}
VENDORS = {'pcc_npm_clsx', 'pcc_npm_react', 'pcc_npm_react_dom', 'pcc_npm_scheduler'}
SERVICES = {'pcc_js': 'linked.py', 'pcc_electron': 'services.py'}


def native_options(root, windows):
    spec = importlib.util.spec_from_file_location(
        'document_window', root.parent / 'pcc-electron/desktop/document_window.py')
    bindings = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bindings)
    if set(windows) != {'workspace', 'welcome'}:
        raise ValueError('Expected original workspace and welcome window options')
    return {key:bindings.darwin_document(value) for key, value in windows.items()}


def copy_member(source, site, name, prefix, digest=None):
    path = PurePosixPath(name)
    if (path.is_absolute() or '..' in path.parts or str(path) != name
            or not path.is_relative_to(prefix)):
        raise ValueError('Unexpected desktop package path')
    item = source / name
    if item.resolve(strict=True) != item or not item.is_file():
        raise ValueError('Linked desktop source')
    data = item.read_bytes()
    if digest is not None and hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('Changed desktop source ' + name)
    target = site / name
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as dest:
        dest.write(data)


def stage_packages(root, site, revision):
    record = json.loads((root / 'welcome/upstream.json').read_bytes())
    if (record.get('schema') != 'desktop-welcome-v1' or record.get('commit') != revision
            or not re.fullmatch('[0-9a-f]{40}', revision)
            or not re.fullmatch('[0-9a-f]{64}', record['abi_sha256'])
            or set(record['packages']) != {'harness', *LIBRARIES, *VENDORS}
            or set(record['dependencies']) != VENDORS):
        raise ValueError('Desktop entry and workspace require matching source revisions')

    # Parent namespaces for the libraries are isolated by the -I -S launcher.
    # Their independent public scalar APIs have a different execution context.
    copy_member(root, site, 'harness/__init__.py', 'harness')
    copy_member(root, site, 'harness/desktop_welcome.py', 'harness')
    for name, project in record['packages'].items():
        if name == 'harness':
            source, prefix = root, 'harness/_translated'
        elif name in LIBRARIES:
            source, prefix = root.parent / LIBRARIES[name], name + '/runtime'
        else:
            source, prefix = root / 'dependencies' / name, name
        for file, digest in project['files'].items():
            if (not isinstance(digest, str) or not re.fullmatch('[0-9a-f]{64}', digest)
                    or Path(file).suffix not in ('.py', '.json', '.typed')):
                raise ValueError('Unexpected desktop member')
            copy_member(source, site, file, prefix, digest)
        link = json.loads((site / prefix / '_link.json').read_bytes())
        if (link.get('package') != prefix.replace('/', '.') or link.get('abi_sha256') != record['abi_sha256']
                or link.get('runtime_owner') != 'pcc_js.runtime' or link.get('stack_roots')
                or link.get('boxed_parameters') is not True):
            raise ValueError('Mismatched desktop package ' + name)
        if name in SERVICES:
            copy_member(source, site, name + '/' + SERVICES[name], name)
        if name in VENDORS:
            copy_member(source, site, prefix + '/LICENSE', prefix)
        else:
            notices = source / prefix / 'licenses'
            if not list(notices.glob('LICENSE*')):
                raise ValueError('Missing desktop notices')
            for path in notices.iterdir():
                if path.name.startswith(('LICENSE', 'THIRD_PARTY_NOTICES')):
                    copy_member(source, site, path.relative_to(source).as_posix(), prefix)
    shutil.copy2(root / 'welcome/upstream.json', site.parent / 'upstream.json')
    return dict(upstream=revision, abi_sha256=record['abi_sha256'],
                packages=len(record['packages']), entry=record['entry'], controls=record['controls'],
                windows=native_options(root, record['windows']))
