# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_07304b708b = False
def fn____npm_cache_packages_e149b34141797f1bdf_07304b708b(state, local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1, local_t2p_l398_6356d2a8f4_2, local_t2p_l399_3667e9a70a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_07304b708b"
    if not _by_value:
        local_t2p_l399_3667e9a70a_3 = local_t2p_l399_3667e9a70a_3._value if not local_t2p_l399_3667e9a70a_3._state else local_t2p_l399_3667e9a70a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_07304b708b, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_07304b708b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_07304b708b = True
    try:
        value_5 = local_t2p_l399_3667e9a70a_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "message", True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27627d26dd = False
def fn____npm_cache_packages_e149b34141797f1bdf_27627d26dd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27627d26dd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27627d26dd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27627d26dd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27627d26dd = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "initializer", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
