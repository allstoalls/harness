# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c = False
def fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c(state, local_t2p_l378_4cbf8bf8ea_0, local_t2p_l379_bc5cb47596_1, local_t2p_l380_2a14d53fa9_2, local_t2p_l381_1f63369ed3_3, local_t2p_l382_eec980ca0d_4, local_t2p_l383_c3ad26a57c_5, local_t2p_l384_0b8bfe78f7_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c"
    if not _by_value:
        local_t2p_l378_4cbf8bf8ea_0 = local_t2p_l378_4cbf8bf8ea_0._value if not local_t2p_l378_4cbf8bf8ea_0._state else local_t2p_l378_4cbf8bf8ea_0.get()
        local_t2p_l379_bc5cb47596_1 = local_t2p_l379_bc5cb47596_1._value if not local_t2p_l379_bc5cb47596_1._state else local_t2p_l379_bc5cb47596_1.get()
        local_t2p_l380_2a14d53fa9_2 = local_t2p_l380_2a14d53fa9_2._value if not local_t2p_l380_2a14d53fa9_2._state else local_t2p_l380_2a14d53fa9_2.get()
        local_t2p_l381_1f63369ed3_3 = local_t2p_l381_1f63369ed3_3._value if not local_t2p_l381_1f63369ed3_3._state else local_t2p_l381_1f63369ed3_3.get()
        local_t2p_l382_eec980ca0d_4 = local_t2p_l382_eec980ca0d_4._value if not local_t2p_l382_eec980ca0d_4._state else local_t2p_l382_eec980ca0d_4.get()
        local_t2p_l384_0b8bfe78f7_6 = local_t2p_l384_0b8bfe78f7_6._value if not local_t2p_l384_0b8bfe78f7_6._state else local_t2p_l384_0b8bfe78f7_6.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c, unit_8280125bd534
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_0 as unit_8280125bd534
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c = True
    try:
        value_8 = local_t2p_l378_4cbf8bf8ea_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l379_bc5cb47596_1
        value_11 = local_t2p_l380_2a14d53fa9_2
        value_12 = local_t2p_l384_0b8bfe78f7_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l381_1f63369ed3_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l382_eec980ca0d_4
        value_17 = _Cell(value_16)
        value_18 = unit_8280125bd534.fn_vendor_cordis_src_utils_ts_t2p_fn_525____9ef0497bac(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5 = False
def fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5(state, local_t2p_l463_04970c883d_0, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5"
    if not _by_value:
        local_t2p_l463_04970c883d_0 = local_t2p_l463_04970c883d_0._value if not local_t2p_l463_04970c883d_0._state else local_t2p_l463_04970c883d_0.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5, unit_6411b0b63bec, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5 = True
    try:
        value_2 = local_t2p_l463_04970c883d_0
        def value_3():
            def invoke(argument0):
                return unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7, invoke, clone, state._function_code(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de = False
def fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de(state, local_t2p_l736_ceda6febf0_0, local_t2p_l737_ae3796d40f_1, local_t2p_l738_fd51c84d26_2, local_t2p_l739_4aee615c49_3, local_t2p_l740_230f100a43_4, local_t2p_l741_e8080ec6eb_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de"
    if not _by_value:
        local_t2p_l736_ceda6febf0_0 = local_t2p_l736_ceda6febf0_0._value if not local_t2p_l736_ceda6febf0_0._state else local_t2p_l736_ceda6febf0_0.get()
        local_t2p_l737_ae3796d40f_1 = local_t2p_l737_ae3796d40f_1._value if not local_t2p_l737_ae3796d40f_1._state else local_t2p_l737_ae3796d40f_1.get()
        local_t2p_l738_fd51c84d26_2 = local_t2p_l738_fd51c84d26_2._value if not local_t2p_l738_fd51c84d26_2._state else local_t2p_l738_fd51c84d26_2.get()
        local_t2p_l739_4aee615c49_3 = local_t2p_l739_4aee615c49_3._value if not local_t2p_l739_4aee615c49_3._state else local_t2p_l739_4aee615c49_3.get()
        local_t2p_l741_e8080ec6eb_5 = local_t2p_l741_e8080ec6eb_5._value if not local_t2p_l741_e8080ec6eb_5._state else local_t2p_l741_e8080ec6eb_5.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de, unit_309c3ac679f3
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de = True
    try:
        value_7 = local_t2p_l736_ceda6febf0_0
        value_8 = local_t2p_l737_ae3796d40f_1
        value_9 = local_t2p_l741_e8080ec6eb_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l738_fd51c84d26_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l739_4aee615c49_3
        value_14 = _Cell(value_13)
        value_15 = unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_fn_11166__9b7cb7bad9(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd(state, local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd"
    if not _by_value:
        local_t2p_l750_a99328a5cb_0 = local_t2p_l750_a99328a5cb_0._value if not local_t2p_l750_a99328a5cb_0._state else local_t2p_l750_a99328a5cb_0.get()
        local_t2p_l751_0ff01b33b6_1 = local_t2p_l751_0ff01b33b6_1._value if not local_t2p_l751_0ff01b33b6_1._state else local_t2p_l751_0ff01b33b6_1.get()
        local_t2p_l753_373fe7cb50_3 = local_t2p_l753_373fe7cb50_3._value if not local_t2p_l753_373fe7cb50_3._state else local_t2p_l753_373fe7cb50_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd, unit_51fda80c043a, unit_e747652a7159
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd = True
    try:
        value_5 = local_t2p_l751_0ff01b33b6_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l753_373fe7cb50_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l750_a99328a5cb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l753_373fe7cb50_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l753_373fe7cb50_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_e747652a7159.fn_vendor_cordis_src_utils_ts_composeError__cdb0d5eba0(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
