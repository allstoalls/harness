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
        self.assertEqual(len(set(batch['entries'])), 31)
        self.assertIn('@deepseek-ai/dsh-api-session-controller', batch['entries'])
        for entry in ('ui-react', 'ui-slots', 'ui-renderer', 'ui-layout', 'ui-session',
                      'ui-primitives', 'ui-theme', 'locale', 'shortcuts', 'connection',
                      'ui-workspace', 'ui-settings-models', 'ui-chat', 'ui-conversation',
                      'ui-session-status', 'ui-file-drag', 'ui-sidebar-right'):
            self.assertIn('@deepseek-ai/dsh-client-' + entry, batch['entries'])
        self.assertIn('@deepseek-ai/dsh-api-workspace-controller', batch['entries'])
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

    def test_session_and_service_sources_belong_to_the_same_workspace(self):
        record = json.loads((runner.WORKSPACE / 'upstream.json').read_bytes())
        sources = record['sources']
        for path in ('client/ui-session/src/client/session-provider.tsx',
                     'api/session-controller/src/client/transport.ts',
                     'api/session-controller/src/client/sessions/assistant-stream.ts',
                     'host/webserver/src/injections.ts', 'client/ui-theme/src/client/index.ts',
                     'client/locale/src/client/index.ts', 'client/shortcuts/src/client/index.ts',
                     'client/ui-primitives/src/client/index.ts'):
            self.assertRegex(sources['packages/' + path], '^[0-9a-f]{64}$')

    def test_workspace_includes_original_key_editor_and_conversation_sources(self):
        record = json.loads((runner.WORKSPACE / 'upstream.json').read_bytes())
        for path in ('ui-settings-models/src/client/ApiKeyInput.tsx',
                     'ui-settings-models/src/client/DeepSeekOnboardingDialog.tsx',
                     'ui-settings-models/src/client/operations.ts',
                     'ui-conversation/src/client/apply.ts',
                     'ui-conversation/src/client/input/editor/DraftEditor.tsx',
                     'ui-conversation/src/client/input/editor/ComposerContentEditable.tsx',
                     'ui-chat/src/client/apply.ts', 'ui-chat/src/client/chat/ChatView.tsx',
                     'ui-workspace/src/client/index.ts'):
            self.assertRegex(record['sources']['packages/client/' + path], '^[0-9a-f]{64}$')

    def test_browser_provider_notices_match_the_source_inventory(self):
        workspace = runner.WORKSPACE
        record = json.loads((workspace / 'upstream.json').read_bytes())
        providers = record['browser_boot']['providers']
        expected = {name.lstrip('@').split('@', 1)[0].replace('/', '-') for name in providers}
        self.assertEqual(len(expected), 89)
        self.assertTrue({'react', 'react-dom', 'scheduler', 'tanstack-virtual-core', 'katex',
                         'tanstack-react-virtual', 'use-sync-external-store', 'oniguruma-to-es',
                         'simple-icons', 'diff', 'lexical', 'lexical-history', 'picomatch',
                         'mdast-util-to-markdown', 'markdown-table'} <= expected)
        self.assertEqual(sum(len(item['files']) for item in providers.values()), 238)
        for name in expected:
            notice = 'harness/_translated/licenses/browser/' + name + '/LICENSE'
            self.assertIn(notice, record['generated'])
            content = (workspace / notice).read_bytes()
            self.assertTrue(content.strip())
            if name == 'simple-icons':
                self.assertIn(b'CC0 1.0 Universal', content)
            elif name == 'diff':
                self.assertIn(b'Redistribution and use', content)
            elif name in {'react', 'react-dom', 'scheduler', 'katex', 'tanstack-virtual-core',
                          'tanstack-react-virtual', 'use-sync-external-store'}:
                self.assertIn(b'Permission is hereby granted', content)

    def test_index_scripts_and_author_sheet_are_tracked(self):
        record = json.loads((runner.WORKSPACE / 'upstream.json').read_bytes())
        package = runner.WORKSPACE / 'harness/_translated'
        rows = record['browser_boot']['scripts']
        self.assertEqual([row['kind'] for row in rows], ['script', 'script-src', 'global', 'theme', 'ready'])
        self.assertRegex(record['browser_boot']['document_sha256'], '^[0-9a-f]{64}$')
        mapping = json.loads((package / '_source_map.json').read_bytes())
        sources = {row['source_file'] for row in mapping['symbols']}
        for row in rows:
            self.assertIn('/sources/browser/' + row['file'], sources)
        self.assertIn('native-index-asset:theme.css', sources)
        theme = record['browser_boot']['theme']
        content = (package / 'assets' / theme['file']).read_bytes()
        self.assertEqual(len(content), theme['bytes'])
        self.assertEqual(hashlib.sha256(content).hexdigest(), theme['sha256'])
        self.assertIn(b'prefers-color-scheme:dark', content)
        self.assertTrue((package / 'units/apps/web/assets/index_theme.py').is_file())
        self.assertTrue((package / 'units/apps/web/bootstrap').is_dir())
        sheet = record['stylesheet']
        css = (package / 'assets' / sheet['file']).read_bytes()
        self.assertEqual(len(css), sheet['bytes'])
        self.assertEqual(hashlib.sha256(css).hexdigest(), sheet['sha256'])
        self.assertTrue((package / 'units/apps/web/assets/author_sheet.py').is_file())
        self.assertIn(b'@font-face', css)
        self.assertIn(b'--dsh-boot-label-primary', css)

    def test_library_profile_rejects_untracked_modules_and_changed_files(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp) / 'demo'
            folder.mkdir()
            file = folder / '__init__.py'
            file.write_text('value = 1')
            marker = dict(schema='workspace-libraries-v1', abi_sha256='profile',
                          packages=['demo'], generated={'demo/__init__.py':
                          hashlib.sha256(file.read_bytes()).hexdigest()})
            (folder.parent/'profile.json').write_text(json.dumps(marker))
            runner.verify_profile(folder.parent, ['demo'], 'profile')
            with self.assertRaisesRegex(ValueError, 'Incompatible workspace profile'):
                runner.verify_profile(folder.parent, ['demo'], 'other')
            (folder/'extra.py').write_text('')
            with self.assertRaisesRegex(ValueError, 'files differ'):
                runner.verify_profile(folder.parent, ['demo'], 'profile')
            (folder/'extra.py').unlink()
            file.write_text('changed')
            with self.assertRaisesRegex(ValueError, 'files differ'):
                runner.verify_profile(folder.parent, ['demo'], 'profile')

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
