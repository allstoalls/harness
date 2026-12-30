# PCC Harness

The macOS app runs Python generated from the original
[DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness)
desktop welcome page and web workspace. Each document keeps its original
components, scripts and styles. The [welcome record](welcome/upstream.json)
and [workspace record](workspace/upstream.json) identify the upstream revision
and the files that belong to each document.

For API key setup and chat, prepare the [desktop Host](#optional-desktop-host)
and build the [two-window app](#welcome-and-workspace). The separate
[offline welcome check](#try-the-welcome-renderer) uses sample values.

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

The original Lexical editor receives committed AppKit text and mouse
events. The renderer reads layout, scroll positions and text ranges from
the same window that paints the document. The upstream loading screen
appears before input is ready. Initializing the workspace and processing
a turn can still take several minutes on a busy machine. This path runs
on CPython 3.15.3. It has not been qualified with the native compiler.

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

The native parent can call the original welcome backend through
`tools/workspace_host.py`. The welcome service exposes the startup state
and a write-only save operation. The workspace document has a separate
channel with read-only credential metadata. The focused
`tests/test_workspace_host.py` restart check writes a sample value in a
temporary directory, then opens a new workspace child on that directory.

### Welcome and workspace

Build a new local app with the prepared Host. The default Electron location is
`~/.local/share/pcc-harness/electron-44.7.0/Electron.app/Contents/MacOS/Electron`.
For another location set `PCC_DESKTOP_ELECTRON` when launching from a shell.
Use the matching prepared Host directory described above.

```sh
python3.15 -I tools/build_direct_preview.py --workspace --desktop-host \
  --with-welcome --use-stored-key --out "build/Harness Chat.app"
open "build/Harness Chat.app"
```

The original desktop startup check runs before the first window appears.
With an existing login or a configured API key, the app opens the workspace.
Otherwise choose **Add API Key**. **Save and continue** checks the input
format and asks the original desktop service to save the supplied key
at `~/.dsh/.credentials.yaml`. **Set up later** opens the workspace without
setting an API key. With the managed store enabled, the original Host can
create this file on first launch for its own browser session record.
Sending a message can incur provider charges.

The bundle stores launch options only. To disable access to the managed
credential for a single launch, set `PCC_USE_STORED_KEY=0` when running
the executable. Use `PCC_WORKSPACE_HOST=0` for the offline path. External
browser sign-in and account monitoring still require additional services.
The original desktop parent and Host run in Node mode. The translated
entry includes selected original window callbacks and the preload script.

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

Build the local welcome wheels with a Python 3.15 installation that includes
pip. This checks the sources in the current sibling checkouts, including the
four compatibility libraries. The output directory must be new.

```sh
python3.15 -I tools/build_direct_preview.py --renderer-only --out build/welcome-offline
python3.15 -I tools/check_welcome_flow.py --save-flow \
  --renderer build/welcome-offline/translated-renderer
```

The check starts the installed renderer in a temporary home, exercises
eight original states and checks focus across window activation. It covers
masked sample input, invalid input, a failed offline save and navigation.
No model connection or managed credential is needed. The offline launcher
uses `harness.desktop_welcome` to bind the original window callbacks to
the generated program. The signed welcome entry uses the same bindings and
can supply a desktop service.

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
