"""Launch selection through the translated main declaration."""
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT),
                *(str(ROOT.parent / name) for name in ('pcc-js','pcc-web','pcc-node','pcc-electron')),
                *map(str,sorted((ROOT/'dependencies').glob('pcc_npm_*')))]
from pcc_js.linked import linked_calls
from welcome_entry import initial_window, needs_welcome
from workspace_host import welcome_host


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
