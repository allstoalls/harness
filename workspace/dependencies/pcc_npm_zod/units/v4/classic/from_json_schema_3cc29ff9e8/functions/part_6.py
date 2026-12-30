# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
def fn____npm_cache_packages_e149b34141797f1bdf_f145597fde(state, local_t2p_l1184_b10d0301a2_0, local_t2p_l1185_7b73861719_1, local_t2p_l1186_950a6d2e5f_2, local_t2p_l1187_2a81d63ded_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f145597fde"
    if not _by_value:
        local_t2p_l1187_2a81d63ded_3 = local_t2p_l1187_2a81d63ded_3._value if not local_t2p_l1187_2a81d63ded_3._state else local_t2p_l1187_2a81d63ded_3.get()
    _leaf_result = None
    value_5 = local_t2p_l1187_2a81d63ded_3
    _leaf_result = value_5
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5390be65db = False
def fn____npm_cache_packages_e149b34141797f1bdf_5390be65db(state, local_t2p_l1395_1bd7a035ca_0, local_t2p_l1396_0bf571c5f2_1, local_t2p_l1397_5bbd5d7212_2, local_t2p_l1398_3ea74f2555_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5390be65db"
    if not _by_value:
        local_t2p_l1398_3ea74f2555_3 = local_t2p_l1398_3ea74f2555_3._value if not local_t2p_l1398_3ea74f2555_3._state else local_t2p_l1398_3ea74f2555_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5390be65db, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5390be65db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5390be65db = True
    try:
        value_5 = local_t2p_l1398_3ea74f2555_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "string"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fd772de7bc = False
def fn____npm_cache_packages_e149b34141797f1bdf_fd772de7bc(state, local_t2p_l1399_366d1f1bdd_0, local_t2p_l1400_13202c67ed_1, local_t2p_l1401_297f19986d_2, local_t2p_l1402_bacab908d2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd772de7bc"
    if not _by_value:
        local_t2p_l1399_366d1f1bdd_0 = local_t2p_l1399_366d1f1bdd_0._value if not local_t2p_l1399_366d1f1bdd_0._state else local_t2p_l1399_366d1f1bdd_0.get()
        local_t2p_l1400_13202c67ed_1 = local_t2p_l1400_13202c67ed_1._value if not local_t2p_l1400_13202c67ed_1._state else local_t2p_l1400_13202c67ed_1.get()
        local_t2p_l1402_bacab908d2_3 = local_t2p_l1402_bacab908d2_3._value if not local_t2p_l1402_bacab908d2_3._state else local_t2p_l1402_bacab908d2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd772de7bc, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd772de7bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd772de7bc = True
    try:
        value_5 = local_t2p_l1402_bacab908d2_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1399_366d1f1bdd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1400_13202c67ed_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1402_bacab908d2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_5390be65db(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_039d3ccd66 = False
def fn____npm_cache_packages_e149b34141797f1bdf_039d3ccd66(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_039d3ccd66"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_039d3ccd66, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_039d3ccd66:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_039d3ccd66 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fullTime", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
