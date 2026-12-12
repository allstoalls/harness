from ._program import Program
from pcc_js.runtime._support import _Context, PortableFault, _Exit, _Thrown
import sys

def main():
    context = _Context(entry_mode=True)
    try:
        result = Program(context).run()
        return 0 if result is None else int(result)
    except _Exit as error:
        return error.code
    except PortableFault as error:
        if error.diagnostic is not None:
            print(error.diagnostic, file=sys.stderr)
        return error.code
    except _Thrown:
        diagnostic = None
        if diagnostic is not None:
            print(diagnostic, file=sys.stderr)
        return 1
    finally:
        context.close()

if __name__ == '__main__':
    sys.exit(main())
