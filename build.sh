#!/bin/sh
set -eu

PROJECT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GUI_ROOT=$(CDPATH= cd -- "${PCC_GUI_ROOT:-$PROJECT_DIR/../pcc-gui}" && pwd)
export PCC_PACKAGE_SITE="$PROJECT_DIR:$GUI_ROOT${PCC_PACKAGE_SITE:+:$PCC_PACKAGE_SITE}"
OUTPUT_DIR=$PROJECT_DIR/build
OUTPUT=$OUTPUT_DIR/harness-core

PCC1_BIN=$(command -v "${PCC1:-pcc1}") || {
    echo "pcc1 not found; install the core compiler on PATH or set PCC1" >&2
    exit 1
}
case "$PCC1_BIN" in
    /*) ;;
    *) PCC1_BIN=$PWD/$PCC1_BIN ;;
esac

mkdir -p "$OUTPUT_DIR"

# The window, event pump, Metal renderer and window text are pcc_gui modules
# that pcc1 compiles into the executable; nothing else is built or loaded.
cd "$GUI_ROOT"
"$PCC1_BIN" --backend self --ir-scaffold on \
    "$PROJECT_DIR/harness/__main__.py" -o "$OUTPUT"

echo "built: $OUTPUT"
echo "compiler: $PCC1_BIN"
