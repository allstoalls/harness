# PCC Harness

The standalone welcome preview renders the sign-in screen of
[DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness).
It handles navigation, masked sample input, validation and the failure shown
when the credential service is offline. The preview does not save credentials
or connect to a model. Use sample values only.

## Original web workspace

The original web entry and its dependencies have a separate source tree
under [workspace/harness/_translated](workspace/harness/_translated). Its
[upstream record](workspace/upstream.json) identifies the original commit,
page, source digests and generated file hashes. The welcome renderer below
keeps its own package and library versions.

Run the workspace from this checkout with Python 3.15.3. The seven translated
libraries must match the recorded ABI. Check out `pcc-js`, `pcc-node`,
`pcc-web` and `pcc-electron` beside this repository. Each checkout supplies
its own `workspace/` profile, separate from the welcome renderer. The other
three packages are under `workspace/dependencies/`. The launcher checks
file digests and package identities before import. Use `--packages DIR`
for an explicit staging directory with all seven matching libraries.

```sh
python3.15 -I tools/run_workspace.py --verify
TAGC_PRESENTATION=1 python3.15 -I tools/run_workspace.py
```

This executes the upstream workspace entry and writes document frames to
standard output. On macOS, use the existing PCC-GUI document host to open
the same generated page. Choose an output path that does not exist.

```sh
python3.15 -I tools/build_direct_preview.py --workspace --out "build/Harness Workspace.app"
open "build/Harness Workspace.app"
```

The workspace includes the original module loader and 31 application
plugins from the upstream web profile. It loads the served theme, browser
readiness script, Vite stylesheet and six React chunks. The session
provider, session controller, layout, locale and shortcuts are in the
generated source tree. The upstream record also identifies the browser
dependencies and the corresponding license files.

The original workspace controller, model settings, credential editor,
conversation composer, chat renderer, sidebar and workspace picker are
included in the same application graph. The checked-in source is pinned
to the revision in the upstream record.

The workspace uses the original components and reads geometry back from
the live macOS document host. It is a read-only preview. The presence of
the composer and send button does not establish interactive typing or
message delivery. The native window runs the generated Python on CPython
3.15.3. Its first frame can take several minutes even with precompiled
modules.

### Optional desktop Host

The workspace defaults to offline mode. To exercise the original desktop
service, use a matching upstream checkout with TypeScript 6.0.3 installed
and an Electron 44.7.0 executable supporting Node mode. The helper reads
the pinned Git objects even if the checkout is on a different revision.
It installs locked npm dependencies without lifecycle scripts into a new
directory. Set `PCC_DESKTOP_RESOURCES` to use another prepared directory.
The installed application is only compatible if its Host version matches
the [parent record](workspace/desktop-parent/upstream.json).

```sh
export PCC_DESKTOP_ELECTRON="/path/to/Electron.app/Contents/MacOS/Electron"
host="$HOME/.local/share/pcc-harness/desktop-host-0.4.1-alpha.1"
mkdir -p "$(dirname "$host")"
ELECTRON_RUN_AS_NODE=1 "$PCC_DESKTOP_ELECTRON" tools/prepare_workspace_host.mjs \
  /path/to/deepseek-harness "$host"
PCC_WORKSPACE_HOST=1 "build/Harness Workspace.app/Contents/MacOS/HarnessWorkspace"
```

The parent creates a temporary profile and workspace. The Host and its
parent run upstream JavaScript in Node mode. The page runs the generated
Python in `workspace/harness/_translated`. The session uses private pipes.
Only the owner handles the desktop authentication handshake. To let the
Host use its existing managed credential document, also set
`PCC_USE_STORED_KEY=1` when starting the process. Keep keys out of the
command line, the preview and the repository. Temporary session data is
discarded when the renderer exits.

## Agent model routing

The agent has a separate provider registry. Register a caller-owned
`pcc_llm` engine through `harness.direct_engine.InProcessEngineProvider`
and select its provider and model with `HarnessRuntime.select_model`
between turns. Local inference calls the engine in process. The engine
owner manages its lifetime. An unavailable model or a context overflow
ends the request without sending it to a cloud provider.

Remote routes use `DeepSeekSseProvider` with the supplied transport.
The desktop preview has no connection to this registry yet.

## Try the welcome renderer

Use a clean Python 3.15 virtual environment. The distribution name is
`pcc-harness` and the Python import is `harness`. Keep it in a separate
environment from any other distribution that provides that import.

```sh
python3.15 -m venv .venv
.venv/bin/python -m pip install pcc-harness==0.1.0
.venv/bin/python -I tools/check_welcome_flow.py --save-flow
```

Run the last command from a checkout of this repository. The check starts
the installed renderer in a temporary home and exercises eight document frames.
To inspect the first frame directly, run
`TAGC_PRESENTATION=1 .venv/bin/python -u -m harness._translated`.

## Components

The generated renderer lives in `harness/_translated/`. Its Python dependencies
include pcc-js, pcc-node-runtime, pcc-web and pcc-electron. The four translated
libraries in `dependencies/` build and publish independently. Installing
pcc-harness brings in the matching releases, including Scheduler via React DOM.
These packages run without the translation toolchain.

The separate native window host belongs to [PCC-GUI](https://github.com/allstoalls/pcc-gui).
The handwritten agent modules and the native build scripts in this repository
are experimental. The translated renderer has its own entry point and checks.
A complete offline coding agent and a native PCC1 build remain future work.

## Attribution

See the upstream license and third-party notices under `harness/_translated/licenses/`,
the asset notices under `assets/welcome/licenses/` and the licenses in each
dependency directory.

The project's own code is available under the MIT license. Upstream components
retain their respective licenses.
