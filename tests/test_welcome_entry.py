"""Launch selection through the translated main declaration."""
import os
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT),
                *(str(ROOT.parent / name) for name in ('pcc-js','pcc-web','pcc-node','pcc-electron')),
                *map(str,sorted((ROOT/'dependencies').glob('pcc_npm_*')))]
from pcc_js.linked import linked_calls
from harness.desktop_welcome import dispatch, initial_window, needs_welcome
from workspace_host import welcome_host


class DocumentRoute(unittest.TestCase):
    def test_offline_entry_binds_callbacks_without_a_host(self):
        from harness.desktop_welcome import main
        with patch.dict(os.environ, {'PCC_WORKSPACE_HOST':'1', 'PCC_USE_STORED_KEY':'1'}), \
                patch('harness.desktop_welcome.dispatch', return_value=0) as run:
            self.assertEqual(main(), 0)
        run.assert_called_once_with(None, sys.argv, writable=False)

    def test_preconfigured_workspace_skips_form(self):
        backend = Mock()
        with patch('harness.desktop_welcome.initial_window', return_value='workspace') as select, \
                patch('harness.desktop_welcome.render') as render, redirect_stdout(StringIO()) as output:
            self.assertEqual(dispatch(backend, [], writable=True), 42)
        self.assertEqual(output.getvalue(), 'PCC_DOCUMENT_NEXT\n')
        select.assert_called_once_with(backend)
        render.assert_not_called()

    def test_service_owns_navigation(self):
        for write, requests, status, expected in [(False, 0, None, 0), (False, 1, 0, 42),
                                                   (True, 0, 0, 0), (True, 2, None, 42),
                                                   (True, 1, 42, 1)]:
            backend = Mock()

            def render(service, enter, argv):
                self.assertIs(service, backend if write else None)
                self.assertEqual(argv, ['--credentials-reset'])
                for _ in range(requests):
                    enter()
                return status

            with patch('harness.desktop_welcome.initial_window', return_value='welcome'), \
                    patch('harness.desktop_welcome.render', render), redirect_stdout(StringIO()) as output:
                self.assertEqual(dispatch(backend, ['--credentials-reset'], writable=write), expected)
            self.assertEqual(output.getvalue(), 'PCC_DOCUMENT_NEXT\n' if requests else '')

    def test_closed_store_never_selects_a_route(self):
        backend = Mock()
        backend.read.side_effect = RuntimeError('unavailable')
        with patch('harness.desktop_welcome.render') as render, redirect_stdout(StringIO()) as output:
            with self.assertRaises(RuntimeError):
                dispatch(backend, [], writable=True)
        self.assertEqual(output.getvalue(), '')
        render.assert_not_called()


class WelcomeEntry(unittest.TestCase):
    def test_all_four_original_entry_routes(self):
        with linked_calls() as calls:
            with self.assertRaises(LookupError):
                calls.function('harness._translated', 'apps/desktop/src/welcome-api.ts','needsWelcome')
            for login, key, expected in [(False,False,True), (True,False,False),
                                         (False,True,False), (True,True,False)]:
                self.assertIs(needs_welcome(calls, {'loggedIn':login, 'hasApiKey':key}), expected)
            for malformed in [{}, {'loggedIn':False}, {'loggedIn':False,'hasApiKey':1}]:
                with self.assertRaises(ValueError):
                    needs_welcome(calls, malformed)

    def test_read_failure_does_not_select_a_fallback(self):
        backend = Mock()
        backend.read.side_effect = RuntimeError('no desktop session')
        with self.assertRaisesRegex(RuntimeError,'no desktop session'):
            initial_window(backend)
        backend.save.assert_not_called()

    @unittest.skipUnless(os.environ.get('PCC_DESKTOP_ELECTRON') and os.environ.get('PCC_DESKTOP_RESOURCES'),
                         'requires the original desktop host')
    def test_empty_and_restarted_host(self):
        args = (os.environ['PCC_DESKTOP_ELECTRON'], os.environ['PCC_DESKTOP_RESOURCES'],
                ROOT.parent/'pcc-electron/desktop', ROOT/'workspace/desktop-parent')
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'.credentials.yaml'
            with welcome_host(*args,credentials=path) as backend:
                self.assertEqual(initial_window(backend),'welcome')
                self.assertTrue(backend.save('fixture-value-only'))
            with welcome_host(*args,credentials=path) as backend:
                self.assertEqual(initial_window(backend),'workspace')


if __name__ == '__main__':
    unittest.main()
