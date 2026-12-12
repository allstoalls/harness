# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_browser_replay_driver__startup__initiali_f6543048ca = False
def fn_browser_replay_driver__startup__initiali_f6543048ca(state) -> None:
    "Generated function: fn_browser_replay_driver__startup__initiali_f6543048ca"
    global _linked_fn_browser_replay_driver__startup__initiali_f6543048ca, unit_f09360b452b5
    if not _linked_fn_browser_replay_driver__startup__initiali_f6543048ca:
        from harness._translated.units.apps.desktop.src.client import welcome_517e1afd1c as unit_f09360b452b5
        _linked_fn_browser_replay_driver__startup__initiali_f6543048ca = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_f09360b452b5.fn_browser_replay_driver_main____18883fe984(state)
            return None
        except _Return as returned:
            return returned.value

def fn_browser_replay_driver__startup__initiali_395ddb9abb(state) -> None:
    "Generated function: fn_browser_replay_driver__startup__initiali_395ddb9abb"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_browser_replay_driver__startup__initiali_f6543048ca(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_browser_replay_driver__startup_t2p_init__2859343d45(state) -> None:
    "Generated function: fn_browser_replay_driver__startup_t2p_init__2859343d45"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_browser_replay_driver__startup__initiali_395ddb9abb(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
