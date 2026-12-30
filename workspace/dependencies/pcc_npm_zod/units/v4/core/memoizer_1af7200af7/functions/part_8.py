# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_24942bd87f = False
def fn____npm_cache_packages_e149b34141797f1bdf_24942bd87f(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2, local_t2p_l318_9016ab678c_3, local_t2p_l319_55f9447d0a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24942bd87f"
    if not _by_value:
        local_t2p_l315_124c45f2b1_0 = local_t2p_l315_124c45f2b1_0._value if not local_t2p_l315_124c45f2b1_0._state else local_t2p_l315_124c45f2b1_0.get()
        local_t2p_l316_152145f1e3_1 = local_t2p_l316_152145f1e3_1._value if not local_t2p_l316_152145f1e3_1._state else local_t2p_l316_152145f1e3_1.get()
        local_t2p_l317_421895d534_2 = local_t2p_l317_421895d534_2._value if not local_t2p_l317_421895d534_2._state else local_t2p_l317_421895d534_2.get()
        local_t2p_l319_55f9447d0a_4 = local_t2p_l319_55f9447d0a_4._value if not local_t2p_l319_55f9447d0a_4._state else local_t2p_l319_55f9447d0a_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24942bd87f, unit_e16f2e2f8f5c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24942bd87f:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_4 as unit_e16f2e2f8f5c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24942bd87f = True
    try:
        value_6 = local_t2p_l315_124c45f2b1_0
        value_7 = local_t2p_l319_55f9447d0a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l316_152145f1e3_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l317_421895d534_2
        value_12 = _Cell(value_11)
        value_13 = unit_e16f2e2f8f5c.fn____npm_cache_packages_e149b34141797f1bdf_57477b7ca9(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09b69759f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_09b69759f4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09b69759f4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b69759f4, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b69759f4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b69759f4 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "memo", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
