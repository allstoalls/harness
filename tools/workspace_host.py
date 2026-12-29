"""Start a new isolated desktop profile using the original application parent."""

from contextlib import contextmanager
import importlib.util
from pathlib import Path
import tempfile


@contextmanager
def workspace_host(electron, resources, library, parent, *, credentials=None):
    """Use the installed backend, with optional access to its own managed store."""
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
            env["PCC_CREDENTIAL_DOCUMENT"] = str(Path(credentials).resolve(strict=True))
        with session.document_session(command, env=env, cwd=root):
            yield
