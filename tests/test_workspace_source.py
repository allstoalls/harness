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

    def test_application_batch_is_tracked_separately_from_index_scripts(self):
        workspace = runner.WORKSPACE
        record = json.loads((workspace / 'upstream.json').read_bytes())
        boot = record['browser_boot']
        self.assertFalse(boot['full_profile'])
        resources = boot['resources']
        batch, = [item for item in resources if 'chunk' not in item]
        for entry in ('ui-react', 'ui-slots', 'ui-renderer', 'ui-layout'):
            self.assertIn('@deepseek-ai/dsh-client-' + entry, batch['entries'])
        chunks = [item for item in resources if 'chunk' in item]
        self.assertCountEqual(
            [item['chunk'] for item in chunks],
            ['client.react-dom-client.js', 'client.react-dom.js', 'client.react-jsx-runtime.js',
             'client.react-virtual.js', 'client.react.js', 'client.rolldown-runtime.js'])
        for item in chunks:
            self.assertEqual(item['owner'], '@deepseek-ai/dsh-client-ui-react')
            self.assertIn('/' + item['owner'] + '/' + item['chunk'] + '?rev=', item['url'])
        mapping = json.loads((workspace / 'harness/_translated/_source_map.json').read_bytes())
        sources = {row['source_file'] for row in mapping['symbols']}
        for item in resources:
            self.assertIn('/sources/browser/' + item['file'], sources)
            self.assertIn('?rev=' if 'chunk' in item else '&rev=', item['url'])
            self.assertGreater(item['bytes'], 0)
            self.assertEqual(len(item['sha256']), 64)

    def test_original_layout_includes_the_frame_and_registration_sources(self):
        record = json.loads((runner.WORKSPACE / 'upstream.json').read_bytes())
        layout = 'packages/client/ui-layout/src/client/'
        for source in ('index.ts', 'AppFrame.tsx', 'AppFrame.module.css', 'service.ts',
                       'stores.ts', 'theme-presenter.ts'):
            self.assertEqual(len(record['sources'][layout + source]), 64)

    def test_browser_provider_notices_match_the_source_inventory(self):
        workspace = runner.WORKSPACE
        record = json.loads((workspace / 'upstream.json').read_bytes())
        providers = record['browser_boot']['providers']
        expected = {name.lstrip('@').split('@', 1)[0].replace('/', '-') for name in providers}
        self.assertEqual(expected, {'react', 'react-dom', 'scheduler', 'tanstack-virtual-core',
                                    'tanstack-react-virtual', 'use-sync-external-store'})
        for name in expected:
            notice = 'harness/_translated/licenses/browser/' + name + '/LICENSE'
            self.assertIn(notice, record['generated'])
            self.assertIn(b'Permission is hereby granted', (workspace / notice).read_bytes())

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
