# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_t2p_call_4901_e6ca7b2bbf = False
def fn_vendor_cordis_src_utils_ts_t2p_call_4901_e6ca7b2bbf(state, local_t2p_l517_0d317d136f_0, local_t2p_l518_0660c091ee_1, local_t2p_l519_8cffd8b1b1_2, local_t2p_l520_24a0ed1c81_3, local_t2p_l521_fb7dbd9e24_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_4901_e6ca7b2bbf"
    if not _by_value:
        local_t2p_l517_0d317d136f_0 = local_t2p_l517_0d317d136f_0._value if not local_t2p_l517_0d317d136f_0._state else local_t2p_l517_0d317d136f_0.get()
        local_t2p_l518_0660c091ee_1 = local_t2p_l518_0660c091ee_1._value if not local_t2p_l518_0660c091ee_1._state else local_t2p_l518_0660c091ee_1.get()
        local_t2p_l519_8cffd8b1b1_2 = local_t2p_l519_8cffd8b1b1_2._value if not local_t2p_l519_8cffd8b1b1_2._state else local_t2p_l519_8cffd8b1b1_2.get()
        local_t2p_l521_fb7dbd9e24_4 = local_t2p_l521_fb7dbd9e24_4._value if not local_t2p_l521_fb7dbd9e24_4._state else local_t2p_l521_fb7dbd9e24_4.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_4901_e6ca7b2bbf, unit_51fda80c043a, unit_c3c968ffd7f3
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_4901_e6ca7b2bbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_1 as unit_c3c968ffd7f3
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_4901_e6ca7b2bbf = True
    try:
        value_6 = local_t2p_l517_0d317d136f_0
        value_7 = local_t2p_l521_fb7dbd9e24_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l518_0660c091ee_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l519_8cffd8b1b1_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l521_fb7dbd9e24_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l521_fb7dbd9e24_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = local_t2p_l521_fb7dbd9e24_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = local_t2p_l521_fb7dbd9e24_4
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 3.0, True)
        value_21 = unit_c3c968ffd7f3.fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0(state, local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0"
    if not _by_value:
        local_t2p_l526_573d1a5220_0 = local_t2p_l526_573d1a5220_0._value if not local_t2p_l526_573d1a5220_0._state else local_t2p_l526_573d1a5220_0.get()
        local_t2p_l527_e0c5459c24_1 = local_t2p_l527_e0c5459c24_1._value if not local_t2p_l527_e0c5459c24_1._state else local_t2p_l527_e0c5459c24_1.get()
        local_t2p_l529_e1ecbfe862_3 = local_t2p_l529_e1ecbfe862_3._value if not local_t2p_l529_e1ecbfe862_3._state else local_t2p_l529_e1ecbfe862_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0, unit_0173f15dd311, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_3 as unit_0173f15dd311
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0 = True
    try:
        value_5 = local_t2p_l527_e0c5459c24_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l529_e1ecbfe862_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l526_573d1a5220_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l529_e1ecbfe862_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l529_e1ecbfe862_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_getPropertyDe_2a925cc559(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_5803_4d9c7121a2 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_5803_4d9c7121a2(state, local_t2p_l553_2a47907632_0, local_t2p_l554_0f472eb6b2_1, local_t2p_l555_dfdcbc3755_2, local_t2p_l556_15b400df29_3, local_t2p_l557_e2803761bd_4, local_t2p_l558_a50ee4c0e6_5, local_t2p_l559_2c535902bc_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_5803_4d9c7121a2"
    if not _by_value:
        local_t2p_l553_2a47907632_0 = local_t2p_l553_2a47907632_0._value if not local_t2p_l553_2a47907632_0._state else local_t2p_l553_2a47907632_0.get()
        local_t2p_l554_0f472eb6b2_1 = local_t2p_l554_0f472eb6b2_1._value if not local_t2p_l554_0f472eb6b2_1._state else local_t2p_l554_0f472eb6b2_1.get()
        local_t2p_l555_dfdcbc3755_2 = local_t2p_l555_dfdcbc3755_2._value if not local_t2p_l555_dfdcbc3755_2._state else local_t2p_l555_dfdcbc3755_2.get()
        local_t2p_l556_15b400df29_3 = local_t2p_l556_15b400df29_3._value if not local_t2p_l556_15b400df29_3._state else local_t2p_l556_15b400df29_3.get()
        local_t2p_l557_e2803761bd_4 = local_t2p_l557_e2803761bd_4._value if not local_t2p_l557_e2803761bd_4._state else local_t2p_l557_e2803761bd_4.get()
        local_t2p_l559_2c535902bc_6 = local_t2p_l559_2c535902bc_6._value if not local_t2p_l559_2c535902bc_6._state else local_t2p_l559_2c535902bc_6.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_5803_4d9c7121a2, unit_51fda80c043a, unit_b350aa6fa179
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_5803_4d9c7121a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_5 as unit_b350aa6fa179
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_5803_4d9c7121a2 = True
    try:
        value_8 = local_t2p_l553_2a47907632_0
        value_9 = local_t2p_l554_0f472eb6b2_1
        value_10 = local_t2p_l555_dfdcbc3755_2
        value_11 = local_t2p_l559_2c535902bc_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l556_15b400df29_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l557_e2803761bd_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l559_2c535902bc_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l559_2c535902bc_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l559_2c535902bc_6
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 2.0, True)
        value_24 = unit_b350aa6fa179.fn_vendor_cordis_src_utils_ts_t2p_fn_5803___9c8ad48c7f(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_DisposableLis_47a7efba0b = False
def fn_vendor_cordis_src_utils_ts_DisposableLis_47a7efba0b(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_DisposableLis_47a7efba0b"
    global _linked_fn_vendor_cordis_src_utils_ts_DisposableLis_47a7efba0b, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_DisposableLis_47a7efba0b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_DisposableLis_47a7efba0b = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "DisposableList", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
