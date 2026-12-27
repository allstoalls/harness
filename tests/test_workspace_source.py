"""Check the tracked workspace without loading or compiling the renderer."""
import hashlib
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('workspace_runner', ROOT / 'tools/run_workspace.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class WorkspaceSource(unittest.TestCase):
    def test_web_renderer_is_distinct_from_the_welcome_package(self):
        record = json.loads((runner.WORKSPACE / 'upstream.json').read_bytes())
        self.assertEqual(runner.verify_files(), record['commit'])
        self.assertEqual(record['entry'], 'apps/web/src/main.ts')
        self.assertIn(record['document'], record['sources'])
        self.assertIn('packages/client/web/src/boot-page.ts', record['sources'])
        self.assertIn('vendor/loader/src/config/utils.ts', record['sources'])
        for folder in (ROOT, runner.WORKSPACE):
            self.assertTrue((folder / 'harness/_translated/__main__.py').is_file())

    def test_index_scripts_and_author_sheet_are_tracked(self):
        record = json.loads((runner.WORKSPACE / 'upstream.json').read_bytes())
        package = runner.WORKSPACE / 'harness/_translated'
        rows = record['browser_boot']['scripts']
        self.assertEqual([row['kind'] for row in rows], ['script', 'script-src', 'global'])
        self.assertTrue((package / 'units/apps/web/bootstrap').is_dir())
        sheet = record['stylesheet']
        css = (package / 'assets' / sheet['file']).read_bytes()
        self.assertEqual(len(css), sheet['bytes'])
        self.assertEqual(hashlib.sha256(css).hexdigest(), sheet['sha256'])
        self.assertTrue((package / 'units/apps/web/assets/author_sheet.py').is_file())
        self.assertIn(b'@font-face', css)
        self.assertIn(b'--dsh-boot-label-primary', css)

    def test_missing_or_foreign_dependencies_never_fall_back_to_welcome(self):
        with TemporaryDirectory() as raw:
            packages = Path(raw)
            with self.assertRaisesRegex(ValueError, 'Missing matching workspace library'):
                runner.select(packages=packages)
            record = json.loads((runner.WORKSPACE / 'upstream.json').read_bytes())
            name = record['dependencies'][0]
            package = packages / name
            package.mkdir()
            (package / '_link.json').write_text(json.dumps(
                dict(package=name, abi_sha256='0' * 64, runtime_owner='pcc_js.runtime')))
            with self.assertRaisesRegex(ValueError, 'Incompatible workspace package'):
                runner.select(packages=packages)


if __name__ == '__main__':
    unittest.main()
