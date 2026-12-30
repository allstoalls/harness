"""Start a new isolated desktop profile using the original application parent."""

from contextlib import contextmanager
import importlib.util
import json
from pathlib import Path
import re
import tempfile
import os
from contextlib import nullcontext


def workspace_host(electron, resources, library, parent, *, credentials=None):
    """Use the installed backend, with optional access to its own managed store."""
    return _owned_host(electron, resources, library, parent, credentials, welcome=False)


class WelcomeBackend:
    """Narrow interface to the original desktop client's read and save methods."""

    def __init__(self, post):
        self._post = post

    def _request(self, path, body):
        status, response = self._post(path, body)
        if status != 200:
            raise RuntimeError("Welcome service unavailable")
        result = json.loads(response)
        if not isinstance(result, dict):
            raise RuntimeError("Unexpected welcome response")
        return result

    def read(self):
        value = self._request('/read', '')
        flags = {'loggedIn', 'hasApiKey', 'writable'}
        if (set(value) != flags | {'themePreference', 'localePreference'}
                or not all(type(value[key]) is bool for key in flags)
                or value['themePreference'] not in ('system', 'light', 'dark')
                or not (value['localePreference'] is None or isinstance(value['localePreference'], str))):
            raise RuntimeError("Unexpected welcome state")
        return value

    def save(self, value):
        result = self._request('/save', value)
        return set(result) == {'ok'} and result['ok'] is True


def welcome_host(electron, resources, library, parent, *, credentials=None):
    """Open an isolated pre-renderer service with an optional managed file."""
    return _owned_host(electron, resources, library, parent, credentials, welcome=True)


@contextmanager
def _owned_host(electron, resources, library, parent, credentials, *, welcome):
    library = Path(library).resolve(strict=True)
    resources = Path(resources).resolve(strict=True)
    parent = Path(parent).resolve(strict=True)
    spec = importlib.util.spec_from_file_location("pcc_desktop_session", library / "pcc_desktop_session.py")
    session = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(session)
    command = [str(Path(electron).resolve(strict=True)), str(Path(__file__).with_suffix(".mjs")),
               str(parent), str(library), str(resources)]
    with tempfile.TemporaryDirectory(prefix="workspace-session-") as root:
        env = dict(HOME=root, TMPDIR=root, DSH_HOME=str(Path(root) / "home"),
                   ELECTRON_RUN_AS_NODE="1", PATH="/usr/bin:/bin")
        if credentials is not None:
            # The original store admits a missing document. A user who chose
            # Skip may reach the workspace before the first successful save.
            env["PCC_CREDENTIAL_DOCUMENT"] = str(Path(credentials).resolve(strict=False))
        if welcome:
            env['PCC_PARENT_SERVICE'] = 'welcome'
            with session.parent_session(command, env=env, cwd=root) as post:
                yield WelcomeBackend(post)
        else:
            with session.document_session(command, env=env, cwd=root):
                yield


def desktop_resources(parent):
    explicit = os.environ.get("PCC_DESKTOP_RESOURCES")
    if explicit:
        return Path(explicit)
    version = json.loads((Path(parent) / "upstream.json").read_bytes())["hostVersion"]
    if not re.fullmatch(r"[0-9]+[.][0-9]+[.][0-9]+(?:-[a-z]+[.][0-9]+)?", version):
        raise ValueError("Unexpected desktop release identifier")
    prepared = Path.home() / ".local/share/pcc-harness" / ("desktop-host-" + version)
    if (prepared / "desktop-host.json").is_file():
        return prepared
    return Path("/Applications/DeepSeek Harness.app/Contents/Resources")


def configured_host(library, parent, *, welcome=False):
    """Without the explicit desktop switch the document keeps its offline policy."""
    if os.environ.get("PCC_WORKSPACE_HOST") != "1":
        return nullcontext()
    executable = os.environ.get("PCC_DESKTOP_ELECTRON")
    if not executable:
        installed = Path.home() / ".local/share/pcc-harness/electron-44.7.0/Electron.app/Contents/MacOS/Electron"
        if not installed.is_file() or not os.access(installed, os.X_OK):
            raise RuntimeError("Set PCC_DESKTOP_ELECTRON to an Electron executable with Node mode")
        executable = installed
    resources = desktop_resources(parent)
    credential = None
    if os.environ.get("PCC_USE_STORED_KEY") == "1":
        credential = Path.home() / ".dsh/.credentials.yaml"
    connect = welcome_host if welcome else workspace_host
    return connect(executable, resources, library, parent, credentials=credential)
