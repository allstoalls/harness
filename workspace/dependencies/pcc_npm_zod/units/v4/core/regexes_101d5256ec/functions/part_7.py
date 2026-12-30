# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_32e5f79880 = False
def fn____npm_cache_packages_e149b34141797f1bdf_32e5f79880(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_32e5f79880"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_32e5f79880, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_32e5f79880:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_32e5f79880 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l73_0c46b7f83c_3 = _Cell(value_3)
        value_5 = local_t2p_l73_0c46b7f83c_3
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_ef83a9ca1d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef83a9ca1d"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l75_8904cfc5f1_1 = _Cell(value_1)
        value_3 = local_t2p_l75_8904cfc5f1_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2e77897a82 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2e77897a82(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2e77897a82"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e77897a82, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e77897a82:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e77897a82 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b = False
def fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, local_t2p_l83_8862fa430a_2, local_t2p_l84_b80febd6a6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
        local_t2p_l82_620cd159b2_1 = local_t2p_l82_620cd159b2_1._value if not local_t2p_l82_620cd159b2_1._state else local_t2p_l82_620cd159b2_1.get()
        local_t2p_l84_b80febd6a6_3 = local_t2p_l84_b80febd6a6_3._value if not local_t2p_l84_b80febd6a6_3._state else local_t2p_l84_b80febd6a6_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b, unit_51fda80c043a, unit_bfa99d506545
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_d as unit_bfa99d506545
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b = True
    try:
        value_5 = local_t2p_l84_b80febd6a6_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l81_ac80d6242e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l82_620cd159b2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l84_b80febd6a6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_7983624a46(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b0938c7a = False
def fn____npm_cache_packages_e149b34141797f1bdf_b4b0938c7a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b4b0938c7a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b0938c7a, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b0938c7a:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b0938c7a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e19907607d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a09d27ac9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a09d27ac9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a09d27ac9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a09d27ac9, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a09d27ac9:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a09d27ac9 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0e7734d7ff
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5cf9b81d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5cf9b81d3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5cf9b81d3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5cf9b81d3, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5cf9b81d3:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5cf9b81d3 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2b6f4885aa
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6b055ae6b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6b055ae6b9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6b055ae6b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b055ae6b9, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b055ae6b9:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b055ae6b9 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_42216d2507
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_846abedc0b = False
def fn____npm_cache_packages_e149b34141797f1bdf_846abedc0b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_846abedc0b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_846abedc0b, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_846abedc0b:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_846abedc0b = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_751993f028
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4482e7a0c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4482e7a0c2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4482e7a0c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4482e7a0c2, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4482e7a0c2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4482e7a0c2 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "uuid7", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c465ad4811 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c465ad4811(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c465ad4811"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c465ad4811, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c465ad4811:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c465ad4811 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hex", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0ab6dd42be = False
def fn____npm_cache_packages_e149b34141797f1bdf_0ab6dd42be(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0ab6dd42be"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ab6dd42be, unit_b3959dd5d24e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ab6dd42be:
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_1 as unit_b3959dd5d24e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ab6dd42be = True
    try:
        value_1 = unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_a584d2f710(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
