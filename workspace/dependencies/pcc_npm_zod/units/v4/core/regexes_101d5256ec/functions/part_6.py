# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c"
    if not _by_value:
        local_t2p_l122_6062ad4e09_0 = local_t2p_l122_6062ad4e09_0._value if not local_t2p_l122_6062ad4e09_0._state else local_t2p_l122_6062ad4e09_0.get()
        local_t2p_l123_b768544202_1 = local_t2p_l123_b768544202_1._value if not local_t2p_l123_b768544202_1._state else local_t2p_l123_b768544202_1.get()
        local_t2p_l125_dfc203f750_3 = local_t2p_l125_dfc203f750_3._value if not local_t2p_l125_dfc203f750_3._state else local_t2p_l125_dfc203f750_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, unit_1f26d5d692bc, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c:
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_2 as unit_1f26d5d692bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c = True
    try:
        value_5 = local_t2p_l123_b768544202_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l125_dfc203f750_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l122_6062ad4e09_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l125_dfc203f750_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l125_dfc203f750_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_90ae9a31d7(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c08b7adabc = False
def fn____npm_cache_packages_e149b34141797f1bdf_c08b7adabc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c08b7adabc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c08b7adabc, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c08b7adabc:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c08b7adabc = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa4f7c4789 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa4f7c4789(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa4f7c4789"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa4f7c4789, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa4f7c4789:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa4f7c4789 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_269b9a3516
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42ca01d542 = False
def fn____npm_cache_packages_e149b34141797f1bdf_42ca01d542(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42ca01d542"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
        local_t2p_l139_5521bc3a57_1 = local_t2p_l139_5521bc3a57_1._value if not local_t2p_l139_5521bc3a57_1._state else local_t2p_l139_5521bc3a57_1.get()
        local_t2p_l141_870182163f_3 = local_t2p_l141_870182163f_3._value if not local_t2p_l141_870182163f_3._state else local_t2p_l141_870182163f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42ca01d542, unit_51fda80c043a, unit_bfa99d506545
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42ca01d542:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_d as unit_bfa99d506545
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42ca01d542 = True
    try:
        value_5 = local_t2p_l139_5521bc3a57_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l141_870182163f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l138_ca7e7b6362_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l141_870182163f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_990679d05b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4c4aee9bba = False
def fn____npm_cache_packages_e149b34141797f1bdf_4c4aee9bba(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4c4aee9bba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c4aee9bba, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c4aee9bba:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c4aee9bba = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_61440c259a
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5b17a1fed4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5b17a1fed4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5b17a1fed4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b17a1fed4, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b17a1fed4:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b17a1fed4 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_eb5589fb9d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e31f105700 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e31f105700(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e31f105700"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e31f105700, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e31f105700:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e31f105700 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sha1_base64url", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
