"""Build the direct renderer; delegate desktop packaging to PCC-GUI."""
import argparse
import base64
import re
import shlex
import compileall
import hashlib
import json
import py_compile
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


DOCUMENT_APP = {
    'name': 'Harness Direct Python',
    'executable': 'HarnessPreview',
    'identifier': 'org.allstoalls.harness-direct-python',
    'buttons': ['api-key', 'back-to-login', 'save-key', 'skip-key'],
    'password_input': 'key-input',
    'opening_label': 'Opening welcome screen…',
    'status': 'Welcome navigation · credential storage unavailable',
}


WORKSPACE_APP = {
    'name': 'Harness Workspace',
    'executable': 'HarnessWorkspace',
    'layout': True,
    'opening_label': 'Loading the workspace…',
    'width': 1280,
    'height': 820,
    'scroll': True,
    'events': True,
    'identifier': 'org.allstoalls.harness-workspace-preview',
}


def stage_workspace(site, libraries):
    # Keep the two independent renderers in separate import roots.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        import run_workspace
    finally:
        sys.path.pop(0)
    source = run_workspace.WORKSPACE
    packages = run_workspace.select(source, libraries)
    revision = run_workspace.verify_files(source)
    record = json.loads((source / 'upstream.json').read_bytes())
    ignore = shutil.ignore_patterns('__pycache__', '*.pyc')
    shutil.copytree(source / 'harness', site / 'harness', ignore=ignore)
    for name in record['dependencies']:
        shutil.copytree(packages[name] / name, site / name, ignore=ignore)
    return {'schema': 'direct-workspace-preview-v1', 'upstream': revision,
            'abi_sha256': record['abi_sha256'], 'live_frame': True,
            'native_document_events': True, 'interactive_application': True}


def stage_browser_fonts(site, assets):
    # Register exactly the embedded font files used by the author sheet.
    css = (site / 'harness/_translated/assets/web.css').read_bytes()
    fonts = re.findall(rb'url\(data:font/woff2;base64,([A-Za-z0-9+/=]+)\)', css)
    embedded = {base64.b64decode(value, validate=True) for value in fonts}
    paths = sorted(assets.glob('*.woff2'))
    if not embedded or {p.read_bytes() for p in paths} != embedded:
        raise ValueError('Bundled web fonts differ from the licensed assets')
    for font in paths:
        shutil.copy2(font, site.parent / font.name)
    shutil.copytree(assets / 'licenses', site.parent / 'licenses')


def write_launcher(resources, python, *, desktop_host=False, use_stored_key=False, entry=False):
    # Store a home-relative interpreter location for local Python installs.
    # A process launched in an isolated home can also use its Python 3.15 PATH.
    home = Path.home().resolve()
    interpreter = 'python3.15'
    if python.is_relative_to(home):
        interpreter = '"$HOME"/' + shlex.quote(str(python.relative_to(home)))
    elif python.is_relative_to('/usr') or python.is_relative_to('/opt'):
        interpreter = shlex.quote(str(python))
    renderer = resources / 'renderer.py'
    renderer.write_text('import sys\nfrom pathlib import Path\n'
                        'sys.dont_write_bytecode = True\n'
                        'sys.stdout.reconfigure(line_buffering=True)\n'
                        'sys.path.insert(0, str(Path(__file__).resolve().parent / "packages"))\n'
                        'from harness._translated.__main__ import main\n'
                        'raise SystemExit(main())\n')
    # Local launch defaults contain switches only. Explicit environment
    # values (including 0) still override them for one invocation.
    defaults = ''
    if desktop_host:
        defaults += 'export PCC_WORKSPACE_HOST="${PCC_WORKSPACE_HOST-1}"\n'
    if use_stored_key:
        if not desktop_host:
            raise ValueError('Reading a stored credential requires the desktop Host')
        defaults += 'export PCC_USE_STORED_KEY="${PCC_USE_STORED_KEY-1}"\n'
    flags = '-I -S' if entry else '-I'
    launcher = resources / 'translated-renderer'
    launcher.write_text('#!/bin/sh\nset -eu\n' + defaults + f'python={interpreter}\n'
                        'if [ ! -x "$python" ]; then python=python3.15; fi\n'
                        f'exec "$python" {flags} "$(dirname "$0")/renderer.py"\n')
    launcher.chmod(0o755)


def stage_desktop(resources, root, manifest):
    """Keep the Host opt-in. No user profile, data or secret is packaged."""
    parent = root / "workspace/desktop-parent"
    upstream = json.loads((parent / "upstream.json").read_bytes())
    if upstream["commit"] != manifest["upstream"]:
        raise ValueError("Desktop parent and web entry use different source revisions")
    for name, digest in upstream["generated"].items():
        source = parent / name
        if source.name != name or source.is_symlink() or hashlib.sha256(source.read_bytes()).hexdigest() != digest:
            raise ValueError("Changed desktop parent module")
    (resources / "desktop-parent").mkdir()
    for name in [*upstream["generated"], "upstream.json"]:
        shutil.copy2(parent / name, resources / "desktop-parent" / name)
    desktop = root.parent / "pcc-electron/desktop"
    (resources / "desktop").mkdir()
    for name in ["owned-session.mjs", "document-channel.mjs", "pcc_desktop_session.py"]:
        shutil.copy2(desktop / name, resources / "desktop" / name)
    for name in ["workspace_host.py", "workspace_host.mjs"]:
        shutil.copy2(root / "tools" / name, resources / name)
    shutil.copy2(root / "tools/workspace_entry.py", resources / "renderer.py")
    manifest["installed_host_optional"] = True
    manifest["native_box_readback"] = True


def stage_welcome_assets(resources, assets):
    catalog = assets / 'image-catalog.json'
    for image in json.loads(catalog.read_bytes()):
        encoded, pixels = (bytes.fromhex(image[key]) for key in ('encoded_hex', 'pixels_hex'))
        if (len(encoded) != image['bytes'] or len(pixels) != image['width'] * image['height'] * 4
                or hashlib.sha256(encoded).hexdigest() != image['sha256']
                or hashlib.sha256(pixels).hexdigest() != image['pixels_sha256']):
            raise ValueError(f"Invalid packaged image {image['request']}")
    shutil.copy2(catalog, resources)
    for font in ('montserrat-light', 'montserrat-regular', 'montserrat-medium'):
        shutil.copy2(assets / (font + '.woff2'), resources)
    shutil.copytree(assets / 'licenses', resources / 'licenses')


def stage_entry(resources, root, manifest, python, *, use_stored_key):
    tools = str(root / 'tools')
    sys.path.insert(0, tools)
    try:
        from stage_welcome import stage_packages
    finally:
        sys.path.pop(0)
    directory = resources / 'entry'
    packages = directory / 'packages'
    details = stage_packages(root, packages, manifest['upstream'])
    stage_welcome_assets(directory, root / 'assets/welcome')
    compile_renderer(packages, include_libraries=True)
    write_launcher(directory, python, desktop_host=True, use_stored_key=use_stored_key, entry=True)
    shutil.copy2(root / 'tools/welcome_entry.py', directory / 'renderer.py')
    manifest['welcome'] = details
    manifest['credential_storage_connected'] = use_stored_key


def compile_renderer(site, *, include_libraries=False):
    # The launcher runs read-only. Finalize the application cache after all
    # generated sources have been installed and before the bundle is signed.
    package = site / 'harness' / '_translated'
    if not (package / '__main__.py').is_file():
        raise ValueError('Missing generated renderer entry')
    target = site if include_libraries else package
    if not compileall.compile_dir(target, quiet=1, force=True, optimize=0,
                                  stripdir=str(site), prependdir='packages',
                                  invalidation_mode=py_compile.PycInvalidationMode.CHECKED_HASH):
        raise ValueError('Could not precompile the generated renderer')


def build(args):
    root = Path(__file__).resolve().parents[1]
    output = args.out.absolute()
    if output.exists():
        raise FileExistsError(output)
    python = Path(sys.executable).resolve()
    if sys.version_info[:2] != (3, 15) or not python.is_file():
        raise ValueError('Build with the Python 3.15 installation used to run the app')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as work:
        resources = Path(work) / 'resources'
        resources.mkdir()
        site = resources / 'packages'
        if args.workspace:
            manifest = stage_workspace(site, args.packages)
            stage_browser_fonts(site, root / 'assets/welcome')
        else:
            wheelhouse = args.wheels
            if wheelhouse is None:
                wheelhouse = Path(work) / 'wheels'
                projects = [root, *(root.parent / name for name in
                                    ('pcc-js', 'pcc-node', 'pcc-web', 'pcc-electron')),
                            *sorted((root / 'dependencies').glob('pcc_npm_*'))]
                subprocess.run([str(python), '-m', 'pip', 'wheel', '--no-deps', '--wheel-dir',
                                str(wheelhouse), *map(str, projects)], check=True)
            wheels = sorted(wheelhouse.glob('*.whl'))
            if not wheels:
                raise ValueError('No renderer wheels found')
            stage_welcome_assets(resources, root / 'assets/welcome')
            subprocess.run([str(python), '-m', 'pip', 'install', '--isolated', '--no-index',
                            '--target', str(site), '--find-links', str(wheelhouse),
                            'pcc-harness==0.1.0'], check=True)
            manifest = {'schema': 'direct-welcome-preview-v1', 'interpreter': 'python3.15',
                        'live_frame': True, 'button_protocol': 1, 'input_protocol': 2, 'welcome_navigation': True,
                        'form_submission': True, 'credential_storage_connected': False, 'interactive_application': False,
                        'wheels': {w.name: hashlib.sha256(w.read_bytes()).hexdigest() for w in wheels}}
        compile_renderer(site, include_libraries=args.workspace)
        manifest['interpreter'] = 'python3.15'
        write_launcher(resources, python, desktop_host=args.desktop_host, use_stored_key=args.use_stored_key)
        if args.workspace:
            stage_desktop(resources, root, manifest)
            manifest['desktop_host_default'] = args.desktop_host
            manifest['use_stored_key_default'] = args.use_stored_key
            if args.with_welcome:
                stage_entry(resources, root, manifest, python, use_stored_key=args.use_stored_key)
        (resources / 'direct-preview.json').write_text(json.dumps(manifest, indent=2) + '\n')
        if args.renderer_only:
            resources.rename(output)
        else:
            config = Path(work) / 'document-app.json'
            settings = dict(WORKSPACE_APP if args.workspace else DOCUMENT_APP)
            if args.with_welcome:
                windows = manifest['welcome']['windows']
                settings.update(windows['workspace'])
                settings['entry'] = windows['welcome'] | manifest['welcome']['controls']
            config.write_text(json.dumps(settings))
            command = [str(python), str(args.pcc_gui/'tools/package_document_app.py'),
                       '--resources', str(resources), '--config', str(config), '--out', str(output)]
            if args.host_app:
                command += ['--reuse-host',str(args.host_app)]
            subprocess.run(command,check=True)
    print(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    checkout_parent = Path(__file__).resolve().parents[2]
    parser.add_argument('--host-app', type=Path, help='Optionally reuse a built PCC-GUI host')
    parser.add_argument('--pcc-gui', type=Path, default=checkout_parent / 'pcc-gui')
    parser.add_argument('--tag', type=Path, help=argparse.SUPPRESS)  # Compatibility with earlier build commands.
    parser.add_argument('--workspace', action='store_true', help='Package the original web workspace instead of welcome')
    parser.add_argument('--with-welcome', action='store_true',
                        help='Run the original desktop welcome decision before the workspace')
    parser.add_argument('--desktop-host', action='store_true', help='Use the installed desktop Host on launch')
    parser.add_argument('--use-stored-key', action='store_true',
                        help='Allow the desktop Host to use its existing managed key on launch')
    parser.add_argument('--packages', type=Path, help='Directory of matched workspace libraries')
    parser.add_argument('--wheels', type=Path, help='Use an existing matching wheelhouse')
    parser.add_argument('--renderer-only', action='store_true', help='Build a runnable renderer directory without a desktop host')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if args.with_welcome and not (args.workspace and args.desktop_host):
        parser.error('--with-welcome requires --workspace and --desktop-host')
    if args.use_stored_key and not args.desktop_host:
        parser.error('--use-stored-key requires --desktop-host')
    if args.desktop_host and not args.workspace:
        parser.error('--desktop-host requires --workspace')
    if args.workspace and args.wheels:
        parser.error('--wheels is only for the welcome renderer')
    if args.packages and not args.workspace:
        parser.error('--packages requires --workspace')
    build(args)
