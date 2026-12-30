# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_2679492155 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2679492155(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2679492155"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2679492155, unit_0111cc627ba1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2679492155:
        from pcc_npm_zod.units.v4.locales import kh_fe63a61787 as unit_0111cc627ba1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2679492155 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_801064d563.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
