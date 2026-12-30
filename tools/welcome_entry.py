"""Bindings between the original translated desktop entry and its native owner."""

import os
from pathlib import Path
import sys


def main():
    sys.dont_write_bytecode = True
    sys.stdout.reconfigure(line_buffering=True)
    directory = Path(__file__).resolve().parent
    resources = directory.parent
    sys.path[:0] = [str(directory / 'packages'), str(resources)]
    from harness.desktop_welcome import dispatch
    from workspace_host import configured_host
    try:
        with configured_host(resources / 'desktop', resources / 'desktop-parent', welcome=True) as backend:
            return dispatch(backend, sys.argv, writable=os.environ.get('PCC_USE_STORED_KEY') == '1')
    except Exception:
        # Original service failures can include the user's input.
        print('Desktop entry failed before completing the window transition.', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
