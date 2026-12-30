"""Optional macOS check of a fresh desktop child and the document protocol."""
import json
import os
from pathlib import Path
import struct
import sys
import tempfile
from unittest.mock import patch
import unittest
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from workspace_host import WelcomeBackend, welcome_host, workspace_host


class WelcomeBinding(unittest.TestCase):
    def test_malformed_state_cannot_select_a_window(self):
        for bad in [{}, {'hasApiKey': 'true'}, ['unexpected']]:
            with self.assertRaises(RuntimeError):
                WelcomeBackend(lambda *_: (200, json.dumps(bad))).read()
        with self.assertRaises(RuntimeError):
            WelcomeBackend(lambda *_: (404, '')).read()

    def test_only_a_boolean_success_can_complete_the_form(self):
        for wrong in ({'ok':1}, {'ok':'true'}, {'ok':False}, {'ok':True,'extra':1}):
            self.assertFalse(WelcomeBackend(lambda *_: (200, json.dumps(wrong))).save('test'))
        self.assertTrue(WelcomeBackend(lambda *_: (200, '{"ok":true}')).save('test'))


def request(op, channel=0, path='', text=''):
    route = path.encode('utf-16le')
    content = text.encode('utf-16le')
    packet = struct.pack('<4I', op, channel, len(route)//2, len(content)//2) + route + content
    with open('/dev/fd/' + os.environ['PCC_DOCUMENT_TX'], 'wb', buffering=0) as tx:
        view = memoryview(packet)
        while view:
            view = view[tx.write(view):]
    with open('/dev/fd/' + os.environ['PCC_DOCUMENT_RX'], 'rb') as rx:
        code, size = struct.unpack('<2I',rx.read(8))
        if size > 4*1024*1024:
            raise ValueError('Response too large')
        return code, rx.read(size*2).decode('utf-16le')


def rpc(method,args):
    tag = str(uuid4())
    code, text = request(1, path='/api/'+method, text=json.dumps(
        dict(type='client-request',rpcId=tag,method=method,payload=dict(args=args))))
    envelope = json.loads(text)
    if code != 200 or envelope.get('rpcId') != tag or not envelope.get('result',{}).get('ok'):
        raise ValueError('Desktop RPC did not complete')
    return envelope['result']['value']


class DesktopPackaging(unittest.TestCase):
    def test_match_local_runtime_to_parent_version(self):
        from workspace_host import desktop_resources
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {'HOME':tmp}, clear=True):
            root = Path(tmp)
            record = root / 'upstream.json'
            record.write_text(json.dumps({'hostVersion':'0.4.1-alpha.1'}))
            base = root / '.local/share/pcc-harness'
            old = base / 'desktop-host-0.3.0-rc.2'
            old.mkdir(parents=True)
            (old / 'desktop-host.json').write_text('{}')
            self.assertNotEqual(desktop_resources(root), old)
            target = base / 'desktop-host-0.4.1-alpha.1'
            target.mkdir()
            (target / 'desktop-host.json').write_text('{}')
            self.assertEqual(desktop_resources(root), target)
            record.write_text(json.dumps({'hostVersion':'../old'}))
            with self.assertRaises(ValueError):
                desktop_resources(root)
            os.environ['PCC_DESKTOP_RESOURCES'] = str(root)
            self.assertEqual(desktop_resources(root), root)

    def test_launch_settings_are_local_opt_ins_and_can_be_overridden(self):
        import build_direct_preview as pack
        import subprocess
        from workspace_host import configured_host
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {}, clear=True):
            root = Path(directory).resolve()
            os.environ['HOME'] = str(root)
            os.environ['PATH'] = os.defpath
            python = root/'python'
            python.write_text('#!/bin/sh\nprintf "%s %s\\n" "${PCC_WORKSPACE_HOST-0}" "${PCC_USE_STORED_KEY-0}"\n')
            python.chmod(0o700)
            launch = root/'translated-renderer'
            pack.write_launcher(root,python)
            self.assertEqual(subprocess.check_output([launch]),b'0 0\n')
            pack.write_launcher(root,python,desktop_host=True)
            self.assertEqual(subprocess.check_output([launch]),b'1 0\n')
            pack.write_launcher(root,python,desktop_host=True,use_stored_key=True)
            self.assertEqual(subprocess.check_output([launch]),b'1 1\n')
            self.assertNotIn(str(root),launch.read_text())
            self.assertNotIn('.credentials',launch.read_text())
            self.assertEqual(subprocess.check_output([launch],env=dict(os.environ,PCC_USE_STORED_KEY='0')),b'1 0\n')
            with self.assertRaises(ValueError):
                pack.write_launcher(root,python,use_stored_key=True)
            installed=root/'.local/share/pcc-harness/electron-44.7.0/Electron.app/Contents/MacOS/Electron'
            installed.parent.mkdir(parents=True)
            installed.touch(mode=0o700)
            os.environ.update(PCC_WORKSPACE_HOST='1',PCC_DESKTOP_RESOURCES=str(root))
            with patch('workspace_host.workspace_host') as connect:
                configured_host(root,root)
                connect.assert_called_once_with(installed,root,root,root,credentials=None)
                os.environ['PCC_USE_STORED_KEY']='1'
                configured_host(root,root)
                connect.assert_called_with(installed,root,root,root,credentials=root/'.dsh/.credentials.yaml')
                with patch('workspace_host.welcome_host') as welcome:
                    configured_host(root,root,welcome=True)
                    welcome.assert_called_once_with(installed,root,root,root,
                                                    credentials=root/'.dsh/.credentials.yaml')
                self.assertFalse((root/'.dsh').exists())
            self.assertTrue(pack.WORKSPACE_APP['events'])
            self.assertTrue(pack.WORKSPACE_APP['scroll'])
            self.assertNotIn('status',pack.WORKSPACE_APP)

    def test_staged_execution_is_opt_in(self):
        import build_direct_preview as pack
        from workspace_host import configured_host
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {}, clear=True):
            resources = Path(tmp)
            os.environ['HOME'] = str(resources)
            marker = json.loads((ROOT/'workspace/upstream.json').read_bytes())
            with self.assertRaisesRegex(ValueError, 'different source revisions'):
                pack.stage_desktop(resources, ROOT, {'upstream': 'different'})
            if not (ROOT.parent/'pcc-electron/desktop/document-channel.mjs').is_file():
                self.skipTest('requires pcc-electron checkout')
            manifest = {'upstream':marker['commit']}
            pack.stage_desktop(resources,ROOT,manifest)
            self.assertEqual((resources/'renderer.py').read_bytes(),(ROOT/'tools/workspace_entry.py').read_bytes())
            self.assertTrue(manifest['native_box_readback'])
            self.assertTrue(pack.WORKSPACE_APP['layout'])
            self.assertFalse(list(resources.rglob('.credentials.yaml')))
            with configured_host(None,None):
                self.assertNotIn('PCC_DOCUMENT_RX',os.environ)
            os.environ['PCC_WORKSPACE_HOST']='1'
            with self.assertRaisesRegex(RuntimeError, 'PCC_DESKTOP_ELECTRON'):
                configured_host(None,None)


@unittest.skipUnless(sys.platform=='darwin' and os.environ.get('PCC_DESKTOP_ELECTRON') and
                     os.environ.get('PCC_DESKTOP_RESOURCES'), 'Requires the local desktop installation')
class DesktopSession(unittest.TestCase):
    def test_skip_before_first_save(self):
        args = (os.environ['PCC_DESKTOP_ELECTRON'], os.environ['PCC_DESKTOP_RESOURCES'],
                ROOT.parent/'pcc-electron/desktop', ROOT/'workspace/desktop-parent')
        with tempfile.TemporaryDirectory() as directory:
            document = Path(directory)/'.dsh/.credentials.yaml'
            with welcome_host(*args, credentials=document) as backend:
                self.assertFalse(backend.read()['hasApiKey'])
            # The original Host initializes its browser session record at
            # startup, before the user decides whether to save a model key.
            initial = document.stat()
            self.assertEqual(initial.st_mode & 0o777, 0o600)
            self.assertGreater(initial.st_size, 0)
            with workspace_host(*args, credentials=document):
                state = rpc('credentials/describe', {'refs':['DEEPSEEK_API_KEY']})
                self.assertFalse(state['DEEPSEEK_API_KEY']['configured'])
            with welcome_host(*args, credentials=document) as restarted:
                self.assertFalse(restarted.read()['hasApiKey'])
            final = document.stat()
            self.assertEqual(final.st_mode & 0o777, 0o600)
            self.assertEqual((initial.st_ino, initial.st_size, initial.st_mtime_ns),
                             (final.st_ino, final.st_size, final.st_mtime_ns))

    def test_welcome_save_and_restart_in_a_new_profile(self):
        args = (os.environ['PCC_DESKTOP_ELECTRON'], os.environ['PCC_DESKTOP_RESOURCES'],
                ROOT.parent/'pcc-electron/desktop', ROOT/'workspace/desktop-parent')
        with tempfile.TemporaryDirectory() as directory:
            document = Path(directory)/'.credentials.yaml'
            with welcome_host(*args, credentials=document) as backend:
                self.assertNotIn('PCC_DOCUMENT_RX', os.environ)
                self.assertNotIn('PCC_DOCUMENT_TX', os.environ)
                state = backend.read()
                self.assertFalse(state['loggedIn'] or state['hasApiKey'])
                self.assertTrue(state['writable'])
                self.assertFalse(backend.save('sample with spaces'))
                self.assertFalse(backend.read()['hasApiKey'])
                self.assertTrue(backend.save('fixture-value-only'))
            with self.assertRaisesRegex(RuntimeError,'closed'):
                backend.read()
            self.assertEqual(document.stat().st_mode & 0o777, 0o600)
            with welcome_host(*args, credentials=document) as restarted:
                state = restarted.read()
                self.assertFalse(state['loggedIn'])
                self.assertTrue(state['hasApiKey'])
            with workspace_host(*args, credentials=document):
                state = rpc('credentials/describe', {'refs':['DEEPSEEK_API_KEY']})
                self.assertTrue(state['DEEPSEEK_API_KEY']['configured'])

    def test_fresh_profile(self):
        with workspace_host(os.environ['PCC_DESKTOP_ELECTRON'], os.environ['PCC_DESKTOP_RESOURCES'],
                            ROOT.parent/'pcc-electron/desktop', ROOT/'workspace/desktop-parent'):
            self.assertTrue(rpc('settings/describe',{})['namespaces'])
            status = rpc('credentials/describe',{'refs':['DEEPSEEK_API_KEY']})
            self.assertFalse(status['DEEPSEEK_API_KEY']['configured'])
            self.assertEqual(request(2,1,'/api/remote.mux'), (1,''))
            sid = str(uuid4())
            message = dict(type='open',streamId=sid,endpoint='$events',payload=dict(args={}))
            self.assertEqual(request(3,1,text=json.dumps(message)), (1,''))
            for _ in range(100):
                code,message = request(4,1)
                if code:
                    break
            self.assertEqual(code,1)
            item = json.loads(message)
            self.assertTrue(item['streamId']==sid and item['value']['type']=='ready')
            self.assertEqual(request(5,1), (1,''))
        self.assertNotIn('PCC_DOCUMENT_RX',os.environ)


if __name__=='__main__':
    unittest.main()
