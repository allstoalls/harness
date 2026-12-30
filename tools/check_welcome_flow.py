"""Exercise the installed translated welcome renderer over its native document protocol."""
import argparse
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import threading


def first_difference(actual, expected, path='root'):
    """Identify a divergent node without logging text or attribute values."""
    if actual == expected:
        return None
    if isinstance(actual, str) or isinstance(expected, str):
        return path + ('.text' if type(actual) is type(expected) else '.kind')
    if actual['tag'] != expected['tag']:
        return path + '.tag'
    a, b = actual['attributes'], expected['attributes']
    for name in sorted(a.keys() | b.keys()):
        if name not in a or name not in b or a[name] != b[name]:
            return path + '.attributes.' + name
    for i, (left, right) in enumerate(zip(actual['children'], expected['children'])):
        if difference := first_difference(left, right, f'{path}.children[{i}]'):
            return difference
    return path + '.children.length'


def check(output, reference=None, renderer=None, save_flow=False):
    expected = json.loads(reference.read_bytes()) if reference else None
    pages = ('entry','key','edited','invalid','edited','failed','entry','key') if save_flow else ('entry','key','edited','entry','key')
    actions = [('api-key',None),('key-input','fixture-value-only'),('back-to-login',None),('api-key',None)]
    if save_flow:
        actions[1:2] = [('key-input','SAMPLE=invalid'),('save-key',None),('key-input','fixture-value-only'),('save-key',None)]
    if expected is not None and len(expected) != len(pages):
        raise ValueError('Reference frame count differs from the selected exercise')
    command = [str(renderer.resolve())] if renderer else [sys.executable, '-B', '-u', '-m', 'harness._translated']
    states = []
    with tempfile.TemporaryDirectory(prefix='harness-welcome-check-') as home:
        env = dict(os.environ, HOME=home, DSH_HOME=home, TAGC_PRESENTATION='1',
                   TAGC_DOCUMENT_CLICKS='1', TAGC_FRAME_IMAGE_REFS='1', PYTHONUNBUFFERED='1')
        with tempfile.TemporaryFile() as errors, subprocess.Popen(
            command, cwd=home, env=env,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors,
        ) as child:
            timer = threading.Timer(180, child.kill)
            timer.start()
            try:
                for generation, page in enumerate(pages, 1):
                    while True:
                        line = child.stdout.readline(16 * 1024 * 1024 + 1)
                        if not line:
                            errors.seek(0)
                            raise RuntimeError('Renderer stopped: ' + errors.read(2000).decode(errors='replace'))
                        if len(line) > 16 * 1024 * 1024:
                            raise ValueError('Oversize document frame')
                        if line.startswith(b'T2_BROWSER_FRAME '):
                            break
                    if b'fixture-value-only' in line or b'SAMPLE=invalid' in line:
                        raise ValueError('Unmasked credential in frame')
                    frame = json.loads(line.partition(b' ')[2])
                    nodes = frame['nodes']
                    ids = {n['attributes']['id']: n for n in nodes if 'id' in n['attributes']}
                    if ('hidden' in ids['key-form']['attributes']) != (page=='entry'):
                        raise ValueError(f'Unexpected form visibility in frame {generation}')
                    if ('disabled' not in ids['save-key']['attributes']) != (page in ('edited','invalid','failed')):
                        raise ValueError(f'Unexpected submit availability in frame {generation}')
                    if (ids['key-input']['attributes'].get('aria-invalid') == 'true') != (page in ('invalid','failed')):
                        raise ValueError(f'Unexpected original validation state in frame {generation}')
                    if ids['key-form']['attributes'].get('aria-busy') != 'false':
                        raise ValueError('Original form stayed busy after the checkpoint')
                    if ids['key-input']['attributes'].get('value'):
                        raise ValueError('Password must remain redacted')
                    if expected is not None:
                        def visit(i):
                            n = nodes[i]
                            if n['name'] == '#text':
                                return n['text']
                            return {'tag':n['tag'], 'attributes':n['attributes'],
                                    'children':[visit(k) for k in n['children'] if nodes[k]['tag'] or nodes[k]['name']=='#text']}
                        difference = first_difference(visit(ids['root']['index']), expected[generation-1])
                        if difference:
                            raise ValueError(f'Original Electron DOM differs in frame {generation} at {difference}')
                    states.append({'frame':generation,'page':page,'nodes':len(nodes)})
                    if generation==len(pages):
                        break
                    action, replacement = actions[generation-1]
                    tag = ids[action]['index']
                    data = b''
                    if replacement is not None:
                        value = replacement.encode('utf-16le')
                        tag |= 0x80000000
                        data = struct.pack('<I',len(value)) + value
                    child.stdin.write(struct.pack('<II',generation,tag)+data)
                    child.stdin.flush()
                child.stdin.close()
                child.stdout.read()
                if child.wait() != 0:
                    raise RuntimeError('Renderer failed during shutdown')
            finally:
                timer.cancel()
                if child.poll() is None:
                    child.kill()
                child.wait()
                timer.join()
    report={'platform':sys.platform,'python':sys.version.split()[0],'states':states,
            'original_dom_compared':expected is not None,'desktop_window_exercised':False,
            'credentials_persisted':False}
    if output:
        with output.open('x') as dest:
            json.dump(report,dest,indent=2)
            dest.write('\n')
    print(json.dumps(report))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', type=Path)
    parser.add_argument('--electron-dom', type=Path)
    parser.add_argument('--renderer', type=Path, help='Exercise an existing renderer executable')
    parser.add_argument('--save-flow', action='store_true', help='Exercise original validation and offline save failure')
    args=parser.parse_args()
    check(args.receipt,args.electron_dom,args.renderer,args.save_flow)
