# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_63e8303f53 = False
def fn____npm_cache_packages_e149b34141797f1bdf_63e8303f53(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_63e8303f53"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_63e8303f53, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_63e8303f53:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_63e8303f53 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l160_dba3228c45_3 = _Cell(value_3)
        value_5 = local_t2p_l160_dba3228c45_3
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_846be35229(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_846be35229"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l162_8080691cd2_1 = _Cell(value_1)
        value_3 = local_t2p_l162_8080691cd2_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2d7fec08ab = False
def fn____npm_cache_packages_e149b34141797f1bdf_2d7fec08ab(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2d7fec08ab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d7fec08ab, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d7fec08ab:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d7fec08ab = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_0 = local_t2p_l190_f685e4f0ec_0._value if not local_t2p_l190_f685e4f0ec_0._state else local_t2p_l190_f685e4f0ec_0.get()
        local_t2p_l191_cb775d94fb_1 = local_t2p_l191_cb775d94fb_1._value if not local_t2p_l191_cb775d94fb_1._state else local_t2p_l191_cb775d94fb_1.get()
        local_t2p_l193_447a231ebb_3 = local_t2p_l193_447a231ebb_3._value if not local_t2p_l193_447a231ebb_3._state else local_t2p_l193_447a231ebb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7, unit_51fda80c043a, unit_7f73d511dcbf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_9 as unit_7f73d511dcbf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7 = True
    try:
        value_5 = local_t2p_l191_cb775d94fb_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l193_447a231ebb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l190_f685e4f0ec_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l193_447a231ebb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l193_447a231ebb_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l193_447a231ebb_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_7f73d511dcbf.fn____npm_cache_packages_e149b34141797f1bdf_d14d7ed0b8(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c874b4c9d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c874b4c9d6(state, local_t2p_l206_5d7f623191_0, local_t2p_l207_f203ca8f52_1, local_t2p_l208_22c452a454_2, local_t2p_l209_724b6680cc_3, local_t2p_l210_0f00f135c2_4, local_t2p_l211_804722c2e7_5, local_t2p_l212_c44a312e45_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c874b4c9d6"
    if not _by_value:
        local_t2p_l206_5d7f623191_0 = local_t2p_l206_5d7f623191_0._value if not local_t2p_l206_5d7f623191_0._state else local_t2p_l206_5d7f623191_0.get()
        local_t2p_l207_f203ca8f52_1 = local_t2p_l207_f203ca8f52_1._value if not local_t2p_l207_f203ca8f52_1._state else local_t2p_l207_f203ca8f52_1.get()
        local_t2p_l208_22c452a454_2 = local_t2p_l208_22c452a454_2._value if not local_t2p_l208_22c452a454_2._state else local_t2p_l208_22c452a454_2.get()
        local_t2p_l209_724b6680cc_3 = local_t2p_l209_724b6680cc_3._value if not local_t2p_l209_724b6680cc_3._state else local_t2p_l209_724b6680cc_3.get()
        local_t2p_l210_0f00f135c2_4 = local_t2p_l210_0f00f135c2_4._value if not local_t2p_l210_0f00f135c2_4._state else local_t2p_l210_0f00f135c2_4.get()
        local_t2p_l212_c44a312e45_6 = local_t2p_l212_c44a312e45_6._value if not local_t2p_l212_c44a312e45_6._state else local_t2p_l212_c44a312e45_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c874b4c9d6, unit_30358faf9bf1, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c874b4c9d6:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_0 as unit_30358faf9bf1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c874b4c9d6 = True
    try:
        value_8 = local_t2p_l206_5d7f623191_0
        value_9 = local_t2p_l207_f203ca8f52_1
        value_10 = local_t2p_l208_22c452a454_2
        value_11 = local_t2p_l212_c44a312e45_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l209_724b6680cc_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l210_0f00f135c2_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l212_c44a312e45_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_6013d1d609(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fdcfbeca75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fdcfbeca75(state, local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2, local_t2p_l283_a60f7df81f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fdcfbeca75"
    if not _by_value:
        local_t2p_l280_ccb2842d97_0 = local_t2p_l280_ccb2842d97_0._value if not local_t2p_l280_ccb2842d97_0._state else local_t2p_l280_ccb2842d97_0.get()
        local_t2p_l281_864fd093f5_1 = local_t2p_l281_864fd093f5_1._value if not local_t2p_l281_864fd093f5_1._state else local_t2p_l281_864fd093f5_1.get()
        local_t2p_l282_eccd916f33_2 = local_t2p_l282_eccd916f33_2._value if not local_t2p_l282_eccd916f33_2._state else local_t2p_l282_eccd916f33_2.get()
        local_t2p_l283_a60f7df81f_3 = local_t2p_l283_a60f7df81f_3._value if not local_t2p_l283_a60f7df81f_3._state else local_t2p_l283_a60f7df81f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fdcfbeca75, unit_30358faf9bf1, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fdcfbeca75:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_0 as unit_30358faf9bf1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fdcfbeca75 = True
    try:
        value_5 = local_t2p_l283_a60f7df81f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l280_ccb2842d97_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l281_864fd093f5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l282_eccd916f33_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l283_a60f7df81f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l283_a60f7df81f_3
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = local_t2p_l283_a60f7df81f_3
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 2.0, True)
        value_20 = unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_e0baaf0571(state, value_6, value_8, value_10, value_12, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2"
    if not _by_value:
        local_t2p_l284_dfa7d30a39_0 = local_t2p_l284_dfa7d30a39_0._value if not local_t2p_l284_dfa7d30a39_0._state else local_t2p_l284_dfa7d30a39_0.get()
        local_t2p_l285_2425caa580_1 = local_t2p_l285_2425caa580_1._value if not local_t2p_l285_2425caa580_1._state else local_t2p_l285_2425caa580_1.get()
        local_t2p_l287_01dde00aec_3 = local_t2p_l287_01dde00aec_3._value if not local_t2p_l287_01dde00aec_3._state else local_t2p_l287_01dde00aec_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2, unit_51fda80c043a, unit_dc97b9edc751
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_3 as unit_dc97b9edc751
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2 = True
    try:
        value_5 = local_t2p_l285_2425caa580_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l287_01dde00aec_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l284_dfa7d30a39_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l287_01dde00aec_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l287_01dde00aec_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_dc97b9edc751.fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c29a5d9c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c29a5d9c3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c29a5d9c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c29a5d9c3, unit_8b34cb6ffd73
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c29a5d9c3:
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c29a5d9c3 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_478fbcc906 = False
def fn____npm_cache_packages_e149b34141797f1bdf_478fbcc906(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_478fbcc906"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_478fbcc906, unit_5ab74dba4ee6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_478fbcc906:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_1 as unit_5ab74dba4ee6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_478fbcc906 = True
    try:
        value_1 = unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_082ee1653b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
