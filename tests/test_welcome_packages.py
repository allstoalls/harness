"""A workspace with a welcome window must carry its own matching application."""

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from stage_welcome import LIBRARIES, SERVICES, VENDORS, copy_member, stage_packages


class PackageTests(unittest.TestCase):
    def test_only_recorded_regular_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            file = root / 'app/__init__.py'
            file.parent.mkdir()
            file.write_bytes(b'')
            digest = hashlib.sha256(b'').hexdigest()
            (file.parent / 'link.py').symlink_to(file)
            for name in ('app/link.py', 'app/../__init__.py', str(file), 'elsewhere.py'):
                with self.assertRaises(ValueError):
                    copy_member(root, root / 'out', name, 'app', digest)
            file.write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError, 'Changed desktop source'):
                copy_member(root, root / 'out', 'app/__init__.py', 'app', digest)
            self.assertFalse((root / 'out').exists())

    def test_distinct_desktop_packages(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            root, site = base/'app', base/'entry/packages'
            record = dict(schema='desktop-welcome-v1', commit='c'*40, abi_sha256='a'*64,
                          packages={}, dependencies=dict.fromkeys(VENDORS), entry='renderer',
                          windows=dict(workspace={'width': 900}, welcome={'width': 500}),
                          controls=dict(buttons=['first'], password_input='second'))
            adapter = base / 'pcc-electron/desktop/document_window.py'
            adapter.parent.mkdir(parents=True)
            adapter.write_text('def darwin_document(options): return options\n')
            for name in ['harness', *LIBRARIES, *VENDORS]:
                if name == 'harness':
                    parent, module = root, 'harness/_translated'
                elif name in LIBRARIES:
                    parent, module = base / LIBRARIES[name], name + '/runtime'
                else:
                    parent, module = root / 'dependencies' / name, name
                directory = parent / module
                directory.mkdir(parents=True)
                notice = directory / ('LICENSE' if name in VENDORS else 'licenses/LICENSE')
                notice.parent.mkdir(exist_ok=True)
                notice.write_bytes(b'notice')
                if name in SERVICES:
                    (parent / name / SERVICES[name]).write_bytes(b'')
                link = dict(package=module.replace('/', '.'), runtime_owner='pcc_js.runtime',
                            abi_sha256=record['abi_sha256'], boxed_parameters=True, stack_roots=False)
                data = json.dumps(link).encode()
                (directory/'_link.json').write_bytes(data)
                files = {module+'/_link.json':hashlib.sha256(data).hexdigest()}
                record['packages'][name] = dict(files=files)
            (root / 'harness/__init__.py').write_bytes(b'')
            (root / 'harness/desktop_welcome.py').write_bytes(b'# desktop service bindings\n')
            (root / 'harness/other.py').write_text('other')
            (root / 'welcome').mkdir()
            (root / 'welcome/upstream.json').write_text(json.dumps(record))
            with self.assertRaisesRegex(ValueError, 'matching source'):
                stage_packages(root, site, 'd'*40)
            result = stage_packages(root, site, record['commit'])
            self.assertEqual(result['packages'], 9)
            self.assertEqual(result['windows'], record['windows'])
            self.assertTrue((site/'pcc_js/linked.py').is_file())
            self.assertTrue((site/'pcc_electron/services.py').is_file())
            self.assertEqual((site/'harness/desktop_welcome.py').read_bytes(),
                             (root/'harness/desktop_welcome.py').read_bytes())
            self.assertFalse((site/'harness/other.py').exists())
            self.assertEqual(len(list(site.rglob('LICENSE'))), 9)


if __name__ == '__main__':
    unittest.main()
