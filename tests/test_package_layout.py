"""Package imports and native-launcher routing; these are host-only checks."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import time


PROJECT = Path(__file__).resolve().parents[1]


def test_app_import_from_outside_checkout_has_no_startup_effect(tmp_path):
    environment = dict(os.environ, PYTHONPATH=str(PROJECT))
    result = subprocess.run(
        [sys.executable, "-c", "import harness.app; print('IMPORT_SAFE')"],
        cwd=tmp_path, env=environment, capture_output=True, text=True, timeout=15,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout == "IMPORT_SAFE\n"
    assert result.stderr == ""


def test_package_uses_one_canonical_runtime_class():
    from harness.harness_runtime import HarnessRuntime
    from harness.gui_model import HarnessRuntime as GuiRuntime

    assert HarnessRuntime is GuiRuntime
    assert HarnessRuntime.__module__ == "harness.harness_runtime"


def test_native_launcher_routes_package_entry_and_rebuilds_sources(tmp_path):
    """A named compiler spy checks routing, not PCC compilation/execution."""
    project = tmp_path / "project with spaces"
    gui = tmp_path / "gui with spaces"
    (project / "bin").mkdir(parents=True)
    (project / "harness").mkdir()
    (project / "build").mkdir()
    (gui / "pcc_gui").mkdir(parents=True)
    shutil.copy2(PROJECT / "bin" / "harness", project / "bin" / "harness")
    shutil.copy2(PROJECT / "build.sh", project / "build.sh")
    (project / "harness" / "__main__.py").write_text("# route fixture\n")
    (gui / "pcc_gui" / "pcc_gui_metal_window.py").write_text("# route fixture\n")
    future = time.time() + 20
    compiler = tmp_path / "compiler-spy"
    compiler.write_text('''#!/bin/sh
set -eu
printf '%s\\n' "$@" > "$PCC_ROUTING_ARGS"
printf '%s\\n' "$PCC_PACKAGE_SITE" > "$PCC_ROUTING_SITE"
printf 'build\\n' >> "$PCC_ROUTING_COUNT"
previous=
output=
for argument do
    if [ "$previous" = -o ]; then output=$argument; fi
    previous=$argument
done
[ -n "$output" ]
printf '%s\\n' '#!/bin/sh' 'printf "ROUTE_SPY %s\\n" "$*"' > "$output"
chmod +x "$output"
''')
    compiler.chmod(0o755)
    arguments = tmp_path / "arguments"
    site = tmp_path / "site"
    count = tmp_path / "count"
    environment = dict(
        os.environ, PCC1=str(compiler), PCC_GUI_ROOT=str(gui),
        PCC_ROUTING_ARGS=str(arguments), PCC_ROUTING_SITE=str(site),
        PCC_ROUTING_COUNT=str(count), PCC_PACKAGE_SITE="existing-source-root",
    )
    def run():
        return subprocess.run(
            [str(project / "bin" / "harness"), "hello world"], cwd=tmp_path,
            env=environment, capture_output=True, text=True, timeout=15,
        )
    first = run()
    assert first.returncode == 0, first.stdout + first.stderr
    assert first.stdout.endswith("ROUTE_SPY hello world\n")
    argv = arguments.read_text().splitlines()
    # pcc1 never links libpython and no longer accepts --python-libpython.
    assert argv[:2] == ["--backend", "self"]
    assert "--python-libpython" not in argv
    assert str(project / "harness" / "__main__.py") in argv
    assert site.read_text().strip() == str(project) + ":" + str(gui) + ":existing-source-root"
    assert count.read_text().splitlines() == ["build"]
    # The window is pcc-Python inside the executable: no library is built.
    assert sorted(entry.name for entry in (project / "build").iterdir()) == ["harness-core"]
    source = project / "harness" / "changed.py"
    source.write_text("# a changed package module\n")
    os.utime(source, (future, future))
    second = run()
    assert second.returncode == 0, second.stdout + second.stderr
    assert count.read_text().splitlines() == ["build", "build"]
    window = gui / "pcc_gui" / "pcc_gui_metal_window.py"
    later = future + 20
    os.utime(window, (later, later))
    third = run()
    assert third.returncode == 0, third.stdout + third.stderr
    assert count.read_text().splitlines() == ["build", "build", "build"]
