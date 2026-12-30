"""Exercise the installed translated welcome renderer over its native document protocol."""
import argparse
import json
import os
from pathlib import Path
import re
import stat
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


PHASE = re.compile(r'(?:^|; )--dsh-state-dot-phase: (-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?)ms;')


def clock_sample(root):
    """Isolate only the numeric delay of the running 1500 ms state dot."""
    phases = []

    def visit(node):
        if isinstance(node, str):
            return node
        props = node['attributes']
        if (node['tag'] == 'span' and props.get('data-state') == 'ongoing'
                and 'welcome-loading' in props.get('class', '').split()):
            style = props.get('style', '')
            matches = list(PHASE.finditer(style))
            if len(matches) != 1 or style.count('--dsh-state-dot-phase') != 1:
                raise ValueError('Unexpected loader clock declaration')
            match = matches[0]
            delay = float(match.group(1))
            if not -1500 < delay <= 0:
                raise ValueError('Invalid loader animation phase')
            phases.append(delay)
            props = dict(props, style=style[:match.start(1)] + '0' + style[match.end(1):])
        return dict(node, attributes=props, children=[visit(child) for child in node['children']])

    tree = visit(root)
    if len(phases) != 1:
        raise ValueError('Expected one running welcome loader')
    return tree, phases[0]


def compare_frame(actual, expected, generation):
    left, phase = clock_sample(actual)
    right, reference_phase = clock_sample(expected)
    difference = first_difference(left, right)
    if difference:
        raise ValueError(f'Original Electron DOM differs in frame {generation} at {difference}')
    return dict(exact_dom=actual == expected, phase_ms=phase, reference_phase_ms=reference_phase)


def read_frame(stream, generation, allow_transition=False):
    transitions = 0
    while True:
        line = stream.readline(16 * 1024 * 1024 + 1)
        if not line:
            raise RuntimeError(f'Renderer stopped before frame {generation}')
        if len(line) > 16 * 1024 * 1024:
            raise ValueError('Oversize document frame')
        if line == b'PCC_DOCUMENT_NEXT\n':
            if not allow_transition or transitions:
                raise ValueError('Unexpected window transition')
            transitions += 1
        if line.startswith(b'T2_BROWSER_FRAME '):
            if b'fixture-value-only' in line or b'SAMPLE=invalid' in line:
                raise ValueError('Unmasked credential in frame')
            return json.loads(line.partition(b' ')[2]), transitions


def exercise_activation(child, generation, field):
    """Deliver a stale message, activate and deactivate without changing the selection."""
    child.stdin.write(struct.pack('<II', generation - 1, 0x7ffffffe))
    borders = []
    for active in (True, False):
        child.stdin.write(struct.pack('<II', generation, 0x7fffffff if active else 0x7ffffffe))
        child.stdin.flush()
        generation += 1
        frame, _ = read_frame(child.stdout, generation)
        if frame.get('focus') != dict(node=field, active=active):
            raise ValueError('Logical input focus changed with window activation')
        node = frame['nodes'][field]
        if node['attributes'].get('value') or node['attributes'].get('id') != 'key-input':
            raise ValueError('Unexpected secure control after window activation')
        borders.append([s for s in node['styles'] if not s.get('pseudo') and s['name']=='border-color'])
    if not borders[0] or borders[0]==borders[1]:
        raise ValueError('Missing original active border declaration')
    return generation


def check(output, reference=None, renderer=None, save_flow=False, saved_flow=False):
    expected = json.loads(reference.read_bytes()) if reference else None
    pages = ('entry','key','edited','invalid','edited','failed','entry','key') if save_flow else ('entry','key','edited','entry','key')
    actions = [('api-key',None),('key-input','fixture-value-only'),('back-to-login',None),('api-key',None)]
    if save_flow:
        actions[1:2] = [('key-input','SAMPLE=invalid'),('save-key',None),('key-input','fixture-value-only'),('save-key',None)]
    if saved_flow:
        if save_flow or not renderer or not reference:
            raise ValueError('Saving requires the packaged entry and its own reference frames')
        pages = ('entry', 'key', 'edited', 'saved')
        actions = actions[:2] + [('save-key', None)]
    if expected is not None and len(expected) != len(pages):
        raise ValueError('Reference frame count differs from the selected exercise')
    command = [str(renderer.resolve())] if renderer else [sys.executable, '-B', '-u', '-m', 'harness.desktop_welcome']
    states = []
    with tempfile.TemporaryDirectory(prefix='harness-welcome-check-') as home:
        env = dict(os.environ, HOME=home, DSH_HOME=home, TMPDIR=home, TAGC_PRESENTATION='1',
                   PCC_WORKSPACE_HOST=str(int(saved_flow)), PCC_USE_STORED_KEY=str(int(saved_flow)),
                   TAGC_DOCUMENT_CLICKS='1', TAGC_FRAME_IMAGE_REFS='1', PYTHONUNBUFFERED='1')
        store = Path(home) / '.dsh/.credentials.yaml'
        transitions = 0
        with tempfile.TemporaryFile() as errors, subprocess.Popen(
            command, cwd=home, env=env,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors,
        ) as child:
            timer = threading.Timer(180, child.kill)
            timer.start()
            try:
                sequence = 0
                for generation, page in enumerate(pages, 1):
                    sequence += 1
                    frame, requested = read_frame(child.stdout, sequence, page=='saved')
                    transitions += requested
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
                    selected = None
                    if page in ('key','edited','invalid'):
                        selected = 'key-input'
                    if page=='entry' and generation>1:
                        selected = 'api-key'
                    if page!='saved' and frame.get('focus') != dict(
                            node=ids[selected]['index'] if selected else -1, active=False):
                        raise ValueError(f'Unexpected logical focus in frame {generation}')
                    state = {'frame':generation,'page':page,'nodes':len(nodes),'selected':selected}
                    if save_flow and generation==2:
                        sequence = exercise_activation(child,sequence,ids['key-input']['index'])
                        state['activation_checked'] = True
                    if expected is not None:
                        def visit(i):
                            n = nodes[i]
                            if n['name'] == '#text':
                                return n['text']
                            return {'tag':n['tag'], 'attributes':n['attributes'],
                                    'children':[visit(k) for k in n['children'] if nodes[k]['tag'] or nodes[k]['name']=='#text']}
                        state.update(compare_frame(visit(ids['root']['index']), expected[generation-1], generation))
                    states.append(state)
                    if generation==len(pages):
                        break
                    action, replacement = actions[generation-1]
                    tag = ids[action]['index']
                    data = b''
                    if replacement is not None:
                        value = replacement.encode('utf-16le')
                        tag |= 0x80000000
                        data = struct.pack('<I',len(value)) + value
                    child.stdin.write(struct.pack('<II',sequence,tag)+data)
                    child.stdin.flush()
                child.stdin.close()
                for line in child.stdout:
                    if line == b'PCC_DOCUMENT_NEXT\n' or line.startswith(b'T2_BROWSER_FRAME '):
                        raise ValueError('Unexpected output after the final checkpoint')
                if child.wait() != (42 if saved_flow else 0) or transitions != int(saved_flow):
                    raise RuntimeError('Renderer failed during shutdown')
                if store.exists() != saved_flow or (saved_flow and (
                        not store.is_file() or store.is_symlink() or stat.S_IMODE(store.stat().st_mode) != 0o600)):
                    raise RuntimeError('Unexpected isolated credential store state')
            finally:
                timer.cancel()
                if child.poll() is None:
                    child.kill()
                child.wait()
                timer.join()
    report={'platform':sys.platform,'python':sys.version.split()[0],'states':states,
            'original_dom_compared':expected is not None,'desktop_window_exercised':False,
            'credentials_persisted':saved_flow, 'window_transitions_requested':transitions}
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
    flow = parser.add_mutually_exclusive_group()
    flow.add_argument('--save-flow', action='store_true', help='Exercise original validation and offline save failure')
    flow.add_argument('--saved-flow', action='store_true', help='Exercise saving a fixture in a fresh temporary home')
    args=parser.parse_args()
    check(args.receipt,args.electron_dom,args.renderer,args.save_flow,args.saved_flow)
