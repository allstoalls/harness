# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_browser_replay_driver__startup__initiali_f6543048ca = False
def fn_browser_replay_driver__startup__initiali_f6543048ca(state) -> None:
    "Generated function: fn_browser_replay_driver__startup__initiali_f6543048ca"
    global _linked_fn_browser_replay_driver__startup__initiali_f6543048ca, unit_b1b1f59cbf3f
    if not _linked_fn_browser_replay_driver__startup__initiali_f6543048ca:
        from harness._translated.units.apps.web.src import main_517e1afd1c as unit_b1b1f59cbf3f
        _linked_fn_browser_replay_driver__startup__initiali_f6543048ca = True
    try:
        value_1 = unit_b1b1f59cbf3f.fn_browser_replay_driver_main____18883fe984(state)
        return None
    except _Return as returned:
        return returned.value

def fn_browser_replay_driver__startup__initiali_395ddb9abb(state) -> None:
    "Generated function: fn_browser_replay_driver__startup__initiali_395ddb9abb"
    try:
        value_1 = fn_browser_replay_driver__startup__initiali_f6543048ca(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
