# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772 = False
def fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772(state, local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1, local_t2p_l191_cb775d94fb_2, local_t2p_l192_b4c235048b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772"
    if not _by_value:
        local_t2p_l189_8a5c294126_0 = local_t2p_l189_8a5c294126_0._value if not local_t2p_l189_8a5c294126_0._state else local_t2p_l189_8a5c294126_0.get()
        local_t2p_l190_f685e4f0ec_1 = local_t2p_l190_f685e4f0ec_1._value if not local_t2p_l190_f685e4f0ec_1._state else local_t2p_l190_f685e4f0ec_1.get()
        local_t2p_l191_cb775d94fb_2 = local_t2p_l191_cb775d94fb_2._value if not local_t2p_l191_cb775d94fb_2._state else local_t2p_l191_cb775d94fb_2.get()
        local_t2p_l192_b4c235048b_3 = local_t2p_l192_b4c235048b_3._value if not local_t2p_l192_b4c235048b_3._state else local_t2p_l192_b4c235048b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772, unit_dee645e4c6e9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_3 as unit_dee645e4c6e9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772 = True
    try:
        value_5 = local_t2p_l191_cb775d94fb_2
        value_6 = local_t2p_l190_f685e4f0ec_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l192_b4c235048b_3
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l189_8a5c294126_0
        value_11 = _Cell(value_10)
        value_12 = unit_dee645e4c6e9.fn____npm_cache_packages_e149b34141797f1bdf_a2b07b6e24(state, value_5, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1"
    if not _by_value:
        local_t2p_l193_447a231ebb_0 = local_t2p_l193_447a231ebb_0._value if not local_t2p_l193_447a231ebb_0._state else local_t2p_l193_447a231ebb_0.get()
        local_t2p_l194_cfeac37c04_1 = local_t2p_l194_cfeac37c04_1._value if not local_t2p_l194_cfeac37c04_1._state else local_t2p_l194_cfeac37c04_1.get()
        local_t2p_l195_c327a541d6_2 = local_t2p_l195_c327a541d6_2._value if not local_t2p_l195_c327a541d6_2._state else local_t2p_l195_c327a541d6_2.get()
        local_t2p_l196_c7afb23433_3 = local_t2p_l196_c7afb23433_3._value if not local_t2p_l196_c7afb23433_3._state else local_t2p_l196_c7afb23433_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1, unit_51fda80c043a, unit_53c53f76f3c5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_c as unit_53c53f76f3c5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1 = True
    try:
        value_5 = local_t2p_l195_c327a541d6_2
        value_6 = local_t2p_l194_cfeac37c04_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l196_c7afb23433_3
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l193_447a231ebb_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l196_c7afb23433_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        value_14 = unit_53c53f76f3c5.fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7(state, value_5, value_7, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af = False
def fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af(state, local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af"
    if not _by_value:
        local_t2p_l281_864fd093f5_3 = local_t2p_l281_864fd093f5_3._value if not local_t2p_l281_864fd093f5_3._state else local_t2p_l281_864fd093f5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af = True
    try:
        value_5 = local_t2p_l281_864fd093f5_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "message", True)
        return value_6
        return None
    except _Return as returned:
        return returned.value
