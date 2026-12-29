"""Entry point staged as renderer.py in the signed workspace application."""
from pathlib import Path
import sys


def main():
    sys.dont_write_bytecode = True
    sys.stdout.reconfigure(line_buffering=True)
    resources = Path(__file__).resolve().parent
    sys.path[:0] = [str(resources / 'packages'), str(resources)]
    from workspace_host import configured_host
    with configured_host(resources / 'desktop', resources / 'desktop-parent'):
        from harness._translated.__main__ import main as render
        return render()


if __name__ == '__main__':
    raise SystemExit(main())
