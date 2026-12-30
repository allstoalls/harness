# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0(state, local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0"
    if not _by_value:
        local_t2p_l249_fdaedc4341_0 = local_t2p_l249_fdaedc4341_0._value if not local_t2p_l249_fdaedc4341_0._state else local_t2p_l249_fdaedc4341_0.get()
        local_t2p_l250_56655f14ae_1 = local_t2p_l250_56655f14ae_1._value if not local_t2p_l250_56655f14ae_1._state else local_t2p_l250_56655f14ae_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0 = True
    try:
        value_4 = local_t2p_l249_fdaedc4341_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l250_56655f14ae_1
        value_7 = unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_method_12_4d77ccf905(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc"
    if not _by_value:
        local_t2p_l264_f5e4a8caf5_1 = local_t2p_l264_f5e4a8caf5_1._value if not local_t2p_l264_f5e4a8caf5_1._state else local_t2p_l264_f5e4a8caf5_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc = True
    try:
        value_3 = local_t2p_l264_f5e4a8caf5_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "_disposed", True)
        return value_4
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965(state, local_t2p_l285_2425caa580_0, local_t2p_l286_8dc26dbca8_1, local_t2p_l287_01dde00aec_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965"
    if not _by_value:
        local_t2p_l285_2425caa580_0 = local_t2p_l285_2425caa580_0._value if not local_t2p_l285_2425caa580_0._state else local_t2p_l285_2425caa580_0.get()
        local_t2p_l286_8dc26dbca8_1 = local_t2p_l286_8dc26dbca8_1._value if not local_t2p_l286_8dc26dbca8_1._state else local_t2p_l286_8dc26dbca8_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965 = True
    try:
        value_4 = local_t2p_l285_2425caa580_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l286_8dc26dbca8_1
        value_7 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03(state, local_t2p_l600_fe6a3b0fe8_0, local_t2p_l601_17bd24895f_1, local_t2p_l602_35ad8f350d_2, local_t2p_l603_659002e41b_3, local_t2p_l604_5c73495b6a_4, local_t2p_l605_f3210bc4db_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03"
    if not _by_value:
        local_t2p_l600_fe6a3b0fe8_0 = local_t2p_l600_fe6a3b0fe8_0._value if not local_t2p_l600_fe6a3b0fe8_0._state else local_t2p_l600_fe6a3b0fe8_0.get()
        local_t2p_l601_17bd24895f_1 = local_t2p_l601_17bd24895f_1._value if not local_t2p_l601_17bd24895f_1._state else local_t2p_l601_17bd24895f_1.get()
        local_t2p_l602_35ad8f350d_2 = local_t2p_l602_35ad8f350d_2._value if not local_t2p_l602_35ad8f350d_2._state else local_t2p_l602_35ad8f350d_2.get()
        local_t2p_l603_659002e41b_3 = local_t2p_l603_659002e41b_3._value if not local_t2p_l603_659002e41b_3._state else local_t2p_l603_659002e41b_3.get()
        local_t2p_l605_f3210bc4db_5 = local_t2p_l605_f3210bc4db_5._value if not local_t2p_l605_f3210bc4db_5._state else local_t2p_l605_f3210bc4db_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03, unit_5bbac5f8a3a6
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03 = True
    try:
        value_7 = local_t2p_l600_fe6a3b0fe8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l601_17bd24895f_1
        value_10 = local_t2p_l605_f3210bc4db_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l602_35ad8f350d_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l603_659002e41b_3
        value_15 = _Cell(value_14)
        value_16 = unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be(state, local_t2p_l1298_908198bfe8_0, local_t2p_l1299_edf5fcfe9a_1, local_t2p_l1300_e1827f414e_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be"
    if not _by_value:
        local_t2p_l1298_908198bfe8_0 = local_t2p_l1298_908198bfe8_0._value if not local_t2p_l1298_908198bfe8_0._state else local_t2p_l1298_908198bfe8_0.get()
        local_t2p_l1299_edf5fcfe9a_1 = local_t2p_l1299_edf5fcfe9a_1._value if not local_t2p_l1299_edf5fcfe9a_1._state else local_t2p_l1299_edf5fcfe9a_1.get()
        local_t2p_l1300_e1827f414e_2 = local_t2p_l1300_e1827f414e_2._value if not local_t2p_l1300_e1827f414e_2._state else local_t2p_l1300_e1827f414e_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be, unit_11ed6c08da3e, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be = True
    try:
        value_4 = local_t2p_l1298_908198bfe8_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1299_edf5fcfe9a_1
        value_7 = local_t2p_l1300_e1827f414e_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c(state, local_t2p_l1325_1b71715160_0, local_t2p_l1326_d8536add1b_1, local_t2p_l1327_535037eea0_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c"
    if not _by_value:
        local_t2p_l1325_1b71715160_0 = local_t2p_l1325_1b71715160_0._value if not local_t2p_l1325_1b71715160_0._state else local_t2p_l1325_1b71715160_0.get()
        local_t2p_l1326_d8536add1b_1 = local_t2p_l1326_d8536add1b_1._value if not local_t2p_l1326_d8536add1b_1._state else local_t2p_l1326_d8536add1b_1.get()
        local_t2p_l1327_535037eea0_2 = local_t2p_l1327_535037eea0_2._value if not local_t2p_l1327_535037eea0_2._state else local_t2p_l1327_535037eea0_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c, unit_2f3b6f3333d2, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c = True
    try:
        value_4 = local_t2p_l1325_1b71715160_0
        value_5 = local_t2p_l1326_d8536add1b_1
        value_6 = local_t2p_l1327_535037eea0_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385(state, local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1, local_t2p_l1348_742556e8e3_2, local_t2p_l1349_ff749b0420_3, local_t2p_l1350_ddfdc68450_4, local_t2p_l1351_23c3010850_5, local_t2p_l1352_e7558644dc_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385"
    if not _by_value:
        local_t2p_l1346_ad29a86e6d_0 = local_t2p_l1346_ad29a86e6d_0._value if not local_t2p_l1346_ad29a86e6d_0._state else local_t2p_l1346_ad29a86e6d_0.get()
        local_t2p_l1347_9a48aa4f2f_1 = local_t2p_l1347_9a48aa4f2f_1._value if not local_t2p_l1347_9a48aa4f2f_1._state else local_t2p_l1347_9a48aa4f2f_1.get()
        local_t2p_l1348_742556e8e3_2 = local_t2p_l1348_742556e8e3_2._value if not local_t2p_l1348_742556e8e3_2._state else local_t2p_l1348_742556e8e3_2.get()
        local_t2p_l1349_ff749b0420_3 = local_t2p_l1349_ff749b0420_3._value if not local_t2p_l1349_ff749b0420_3._state else local_t2p_l1349_ff749b0420_3.get()
        local_t2p_l1350_ddfdc68450_4 = local_t2p_l1350_ddfdc68450_4._value if not local_t2p_l1350_ddfdc68450_4._state else local_t2p_l1350_ddfdc68450_4.get()
        local_t2p_l1352_e7558644dc_6 = local_t2p_l1352_e7558644dc_6._value if not local_t2p_l1352_e7558644dc_6._state else local_t2p_l1352_e7558644dc_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385 = True
    try:
        value_8 = local_t2p_l1346_ad29a86e6d_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1347_9a48aa4f2f_1
        value_11 = local_t2p_l1348_742556e8e3_2
        value_12 = local_t2p_l1352_e7558644dc_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1349_ff749b0420_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1350_ddfdc68450_4
        value_17 = _Cell(value_16)
        value_18 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5(state, local_t2p_l1401_297f19986d_0, local_t2p_l1402_bacab908d2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5"
    if not _by_value:
        local_t2p_l1401_297f19986d_0 = local_t2p_l1401_297f19986d_0._value if not local_t2p_l1401_297f19986d_0._state else local_t2p_l1401_297f19986d_0.get()
        local_t2p_l1402_bacab908d2_1 = local_t2p_l1402_bacab908d2_1._value if not local_t2p_l1402_bacab908d2_1._state else local_t2p_l1402_bacab908d2_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5, unit_4d00454b338b, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5 = True
    try:
        value_3 = local_t2p_l1402_bacab908d2_1
        value_4 = local_t2p_l1402_bacab908d2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_runner", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "epoch", True)
        value_8 = local_t2p_l1402_bacab908d2_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "oldEpoch_25798", True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_12, True)
        value_14 = local_t2p_l1402_bacab908d2_1
        value_15 = local_t2p_l1401_297f19986d_0
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1(state, local_t2p_l1519_3a6d5b8c39_0, local_t2p_l1520_c39725d8eb_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1"
    if not _by_value:
        local_t2p_l1519_3a6d5b8c39_0 = local_t2p_l1519_3a6d5b8c39_0._value if not local_t2p_l1519_3a6d5b8c39_0._state else local_t2p_l1519_3a6d5b8c39_0.get()
        local_t2p_l1520_c39725d8eb_1 = local_t2p_l1520_c39725d8eb_1._value if not local_t2p_l1520_c39725d8eb_1._state else local_t2p_l1520_c39725d8eb_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1 = True
    try:
        value_3 = local_t2p_l1520_c39725d8eb_1
        value_4 = local_t2p_l1519_3a6d5b8c39_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2(state, local_t2p_l1554_cf2f9aaa97_0, local_t2p_l1555_c640b6518d_1, local_t2p_l1556_7a531d00b9_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2"
    if not _by_value:
        local_t2p_l1554_cf2f9aaa97_0 = local_t2p_l1554_cf2f9aaa97_0._value if not local_t2p_l1554_cf2f9aaa97_0._state else local_t2p_l1554_cf2f9aaa97_0.get()
        local_t2p_l1555_c640b6518d_1 = local_t2p_l1555_c640b6518d_1._value if not local_t2p_l1555_c640b6518d_1._state else local_t2p_l1555_c640b6518d_1.get()
        local_t2p_l1556_7a531d00b9_2 = local_t2p_l1556_7a531d00b9_2._value if not local_t2p_l1556_7a531d00b9_2._state else local_t2p_l1556_7a531d00b9_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2 = True
    try:
        value_4 = local_t2p_l1556_7a531d00b9_2
        value_5 = local_t2p_l1554_cf2f9aaa97_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1555_c640b6518d_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _Cell(value_13)
                return value_9(value_12, value_14)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e), (state, capture0, capture1,))
        value_15 = value_9(value_6, value_8)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff(state, local_t2p_l1560_43509ccb20_0, local_t2p_l1561_edcb7472f4_1, local_t2p_l1562_371ed14b4b_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff"
    if not _by_value:
        local_t2p_l1560_43509ccb20_0 = local_t2p_l1560_43509ccb20_0._value if not local_t2p_l1560_43509ccb20_0._state else local_t2p_l1560_43509ccb20_0.get()
        local_t2p_l1561_edcb7472f4_1 = local_t2p_l1561_edcb7472f4_1._value if not local_t2p_l1561_edcb7472f4_1._state else local_t2p_l1561_edcb7472f4_1.get()
        local_t2p_l1562_371ed14b4b_2 = local_t2p_l1562_371ed14b4b_2._value if not local_t2p_l1562_371ed14b4b_2._state else local_t2p_l1562_371ed14b4b_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff, unit_a28d0c353178, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff = True
    try:
        value_4 = local_t2p_l1562_371ed14b4b_2
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, "reason_27713", "reason", True, True)
        value_6 = local_t2p_l1562_371ed14b4b_2
        value_7 = local_t2p_l1560_43509ccb20_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1561_edcb7472f4_1
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2):
                return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                return value_11(value_14, value_16)
            return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df), (state, capture0, capture1,))
        value_17 = value_11(value_8, value_10)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c(state, local_t2p_l1681_d4ba3146b3_0, local_t2p_l1682_9317f877b3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c"
    if not _by_value:
        local_t2p_l1681_d4ba3146b3_0 = local_t2p_l1681_d4ba3146b3_0._value if not local_t2p_l1681_d4ba3146b3_0._state else local_t2p_l1681_d4ba3146b3_0.get()
        local_t2p_l1682_9317f877b3_1 = local_t2p_l1682_9317f877b3_1._value if not local_t2p_l1682_9317f877b3_1._state else local_t2p_l1682_9317f877b3_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c = True
    try:
        value_3 = local_t2p_l1682_9317f877b3_1
        value_4 = local_t2p_l1682_9317f877b3_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l1681_d4ba3146b3_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9(state, local_t2p_l1714_0656b8ade9_0, local_t2p_l1715_87f095d5a5_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9"
    if not _by_value:
        local_t2p_l1714_0656b8ade9_0 = local_t2p_l1714_0656b8ade9_0._value if not local_t2p_l1714_0656b8ade9_0._state else local_t2p_l1714_0656b8ade9_0.get()
        local_t2p_l1715_87f095d5a5_1 = local_t2p_l1715_87f095d5a5_1._value if not local_t2p_l1715_87f095d5a5_1._state else local_t2p_l1715_87f095d5a5_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9 = True
    try:
        value_3 = local_t2p_l1715_87f095d5a5_1
        value_4 = local_t2p_l1715_87f095d5a5_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l1714_0656b8ade9_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca(state, local_t2p_l1733_9f592727ef_0, local_t2p_l1734_7752b93034_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca"
    if not _by_value:
        local_t2p_l1734_7752b93034_1 = local_t2p_l1734_7752b93034_1._value if not local_t2p_l1734_7752b93034_1._state else local_t2p_l1734_7752b93034_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca = True
    try:
        value_3 = local_t2p_l1734_7752b93034_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729(state, local_t2p_l1755_fd2098fd46_0, local_t2p_l1756_25fbec2ec3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729"
    if not _by_value:
        local_t2p_l1755_fd2098fd46_0 = local_t2p_l1755_fd2098fd46_0._value if not local_t2p_l1755_fd2098fd46_0._state else local_t2p_l1755_fd2098fd46_0.get()
        local_t2p_l1756_25fbec2ec3_1 = local_t2p_l1756_25fbec2ec3_1._value if not local_t2p_l1756_25fbec2ec3_1._state else local_t2p_l1756_25fbec2ec3_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729, unit_514c3ba0a3be, unit_a28d0c353178, unit_a3f5c78ce292, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729 = True
    try:
        value_3 = local_t2p_l1756_25fbec2ec3_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l1756_25fbec2ec3_1
            value_7 = local_t2p_l1755_fd2098fd46_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l1756_25fbec2ec3_1
            value_15 = local_t2p_l1755_fd2098fd46_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5(state, local_t2p_l1786_18075c2c29_0, local_t2p_l1787_4c4167fdca_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5"
    if not _by_value:
        local_t2p_l1787_4c4167fdca_1 = local_t2p_l1787_4c4167fdca_1._value if not local_t2p_l1787_4c4167fdca_1._state else local_t2p_l1787_4c4167fdca_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5 = True
    try:
        value_3 = local_t2p_l1787_4c4167fdca_1
        value_4 = local_t2p_l1787_4c4167fdca_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe(state, local_t2p_l1799_9a9d270da1_0, local_t2p_l1800_9f6d11f8b0_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe"
    if not _by_value:
        local_t2p_l1799_9a9d270da1_0 = local_t2p_l1799_9a9d270da1_0._value if not local_t2p_l1799_9a9d270da1_0._state else local_t2p_l1799_9a9d270da1_0.get()
        local_t2p_l1800_9f6d11f8b0_1 = local_t2p_l1800_9f6d11f8b0_1._value if not local_t2p_l1800_9f6d11f8b0_1._state else local_t2p_l1800_9f6d11f8b0_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe = True
    try:
        value_3 = local_t2p_l1800_9f6d11f8b0_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "fiber_28889", "fiber", False, True)
        value_5 = local_t2p_l1800_9f6d11f8b0_1
        value_6 = local_t2p_l1799_9a9d270da1_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17(state, local_t2p_l1925_6dd74d721f_0, local_t2p_l1926_14e96e0839_1, local_t2p_l1927_99582d3672_2, local_t2p_l1928_f233828936_3, local_t2p_l1929_4085aa7148_4, local_t2p_l1930_d101fcf8e2_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17"
    if not _by_value:
        local_t2p_l1925_6dd74d721f_0 = local_t2p_l1925_6dd74d721f_0._value if not local_t2p_l1925_6dd74d721f_0._state else local_t2p_l1925_6dd74d721f_0.get()
        local_t2p_l1926_14e96e0839_1 = local_t2p_l1926_14e96e0839_1._value if not local_t2p_l1926_14e96e0839_1._state else local_t2p_l1926_14e96e0839_1.get()
        local_t2p_l1927_99582d3672_2 = local_t2p_l1927_99582d3672_2._value if not local_t2p_l1927_99582d3672_2._state else local_t2p_l1927_99582d3672_2.get()
        local_t2p_l1928_f233828936_3 = local_t2p_l1928_f233828936_3._value if not local_t2p_l1928_f233828936_3._state else local_t2p_l1928_f233828936_3.get()
        local_t2p_l1930_d101fcf8e2_5 = local_t2p_l1930_d101fcf8e2_5._value if not local_t2p_l1930_d101fcf8e2_5._state else local_t2p_l1930_d101fcf8e2_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17, unit_51fda80c043a, unit_5af20307eeeb
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17 = True
    try:
        value_7 = local_t2p_l1925_6dd74d721f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1926_14e96e0839_1
        value_10 = local_t2p_l1930_d101fcf8e2_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1927_99582d3672_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1928_f233828936_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1930_d101fcf8e2_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_fn_9445___e004b76ca5(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02(state, local_t2p_l1931_a8be34675c_0, local_t2p_l1932_807f741944_1, local_t2p_l1933_0e7d03d5a6_2, local_t2p_l1934_a5aa7af499_3, local_t2p_l1935_873eb7d470_4, local_t2p_l1936_768769824c_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02"
    if not _by_value:
        local_t2p_l1932_807f741944_1 = local_t2p_l1932_807f741944_1._value if not local_t2p_l1932_807f741944_1._state else local_t2p_l1932_807f741944_1.get()
        local_t2p_l1936_768769824c_5 = local_t2p_l1936_768769824c_5._value if not local_t2p_l1936_768769824c_5._state else local_t2p_l1936_768769824c_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "config", False, True)
        local_t2p_l1937_6f7a999de9_7 = value_7
        value_9 = local_t2p_l1937_6f7a999de9_7
        value_10 = local_t2p_l1936_768769824c_5
        local_t2p_l1938_52ba017917_10 = value_10
        value_12 = local_t2p_l1938_52ba017917_10
        value_13 = "resolveConfig"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l1939_9246affe1b_15 = value_15
        value_17 = local_t2p_l1938_52ba017917_10
        value_18 = local_t2p_l1939_9246affe1b_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l1940_2435d75da1_19 = value_19
        value_21 = local_t2p_l1940_2435d75da1_19
        value_22 = local_t2p_l1938_52ba017917_10
        value_23 = local_t2p_l1939_9246affe1b_15
        value_24 = local_t2p_l1936_768769824c_5
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "config", True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l1941_e81d1b1fb1_27 = _Cell(value_27)
        value_29 = local_t2p_l1941_e81d1b1fb1_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_30, True)
        value_32 = value_31
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_32, True)
        value_34 = local_t2p_l1936_768769824c_5
        local_t2p_l1942_30afcc0432_34 = value_34
        value_36 = "_effectiveConfig"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        local_t2p_l1943_6e28042bce_37 = value_37
        value_39 = local_t2p_l1937_6f7a999de9_7
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
        local_t2p_l1944_e286f8afbd_40 = value_40
        value_42 = local_t2p_l1942_30afcc0432_34
        value_43 = local_t2p_l1943_6e28042bce_37
        value_44 = local_t2p_l1944_e286f8afbd_40
        value_45 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_42, value_43, value_44, True, True)
        value_46 = local_t2p_l1944_e286f8afbd_40
        value_47 = value_46
        value_48 = value_47
        value_49 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_49, "isConstructor", "isConstructor", True)
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = local_t2p_l1932_807f741944_1
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "callback", True)
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l1945_c177fcdab3_55 = _Cell(value_55)
        value_57 = local_t2p_l1945_c177fcdab3_55
        value_58 = value_57
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_58, "isConstructor", True, True)
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        if value_60:
            value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "instance", False, True)
            local_t2p_l1946_3867da3718_61 = value_61
            value_63 = local_t2p_l1946_3867da3718_61
            value_64 = local_t2p_l1932_807f741944_1
            value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "callback", True)
            value_66 = local_t2p_l1936_768769824c_5
            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "ctx", True)
            value_68 = _Cell(value_67)
            value_69 = local_t2p_l1937_6f7a999de9_7
            value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
            value_71 = _Cell(value_70)
            value_72 = _Vector([value_68, value_71], 2)
            local_t2p_l1947_7d23d56ec0_72 = _Cell(value_72)
            value_74 = local_t2p_l1947_7d23d56ec0_72
            value_75 = value_74
            value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_65, value_75, True)
            value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_76, True)
            def value_78():
                nonlocal local_t2p_l1932_807f741944_1, local_t2p_l1936_768769824c_5
                value_79 = local_t2p_l1946_3867da3718_61
                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
                local_t2p_l1948_3a6e1f72a0_80 = value_80
                value_82 = local_t2p_l1948_3a6e1f72a0_80
                value_83 = value_82.tag
                value_84 = value_83 == 0
                value_85 = value_84
                if not value_84:
                    value_86 = local_t2p_l1948_3a6e1f72a0_80
                    value_87 = value_86.tag
                    value_88 = value_87 == 1
                    value_85 = value_88
                if value_85:
                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_89 = value_90
                else:
                    value_91 = local_t2p_l1948_3a6e1f72a0_80
                    value_92 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                    value_92 = value_92._value if not value_92._state else value_92.get()
                    value_93 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_92, "symbols", "symbols", True)
                    value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "initHooks", True)
                    value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_91, value_94, True)
                    value_89 = value_95
                value_96 = value_89
                return value_96
            value_97 = value_78()
            local_t2p_l1949_63bca7a4ee_97 = value_97
            value_99 = local_t2p_l1949_63bca7a4ee_97
            value_100 = value_99.tag
            value_101 = value_100 == 0
            value_102 = value_101
            if not value_101:
                value_103 = local_t2p_l1949_63bca7a4ee_97
                value_104 = value_103.tag
                value_105 = value_104 == 1
                value_102 = value_105
            if value_102:
                def value_107():
                    nonlocal local_t2p_l1932_807f741944_1, local_t2p_l1936_768769824c_5
                    value_108 = _Vector([], 0)
                    local_t2p_l1950_d33c759ad1_108 = _Cell(value_108)
                    value_110 = local_t2p_l1950_d33c759ad1_108
                    value_111 = value_110
                    return value_111
                value_112 = value_107()
                value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_112, True)
                value_106 = value_113
            else:
                value_114 = local_t2p_l1949_63bca7a4ee_97
                value_106 = value_114
            value_115 = value_106
            value_116 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_115, True)
            local_t2p_l1951_7cd0ef6037_116 = value_116
            value_118 = local_t2p_l1951_7cd0ef6037_116
            value_119 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_118, 0.0, True)
            local_t2p_l1952_f207d3ada9_119 = value_119
            value_121 = None
            try:
                try:
                    def value_123():
                        nonlocal local_t2p_l1932_807f741944_1, local_t2p_l1936_768769824c_5, local_t2p_l1952_f207d3ada9_119
                        while True:
                            value_124 = local_t2p_l1952_f207d3ada9_119
                            value_125 = value_124 >= 0.0
                            value_126 = value_125
                            if not value_126:
                                break
                            try:
                                value_127 = local_t2p_l1951_7cd0ef6037_116
                                value_128 = local_t2p_l1952_f207d3ada9_119
                                value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_127, value_128, True)
                                local_t2p_l1953_75368baa4c_129 = value_129
                                value_131 = local_t2p_l1953_75368baa4c_129
                                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_133 = _Vector([], 0)
                                local_t2p_l1954_9e156839e7_133 = _Cell(value_133)
                                value_135 = local_t2p_l1954_9e156839e7_133
                                value_136 = value_135
                                value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_131, value_132, value_136, "hook", True, True)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_138 = local_t2p_l1951_7cd0ef6037_116
                                value_139 = local_t2p_l1952_f207d3ada9_119
                                value_140 = value_139 + 1.0
                                value_141 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_138, value_140, True)
                                local_t2p_l1952_f207d3ada9_119 = value_141
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_123()
                except _Thrown as value_122:
                    if value_122.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1955_a305959a88_141 = _Cell(value_122.value)
                        value_143 = None
                        try:
                            try:
                                def value_145():
                                    nonlocal local_t2p_l1932_807f741944_1, local_t2p_l1936_768769824c_5, local_t2p_l1952_f207d3ada9_119
                                    value_146 = local_t2p_l1951_7cd0ef6037_116
                                    value_147 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_146, True)
                                value_145()
                            except _Thrown as value_144:
                                if value_144.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1956_42b7cc1990_147 = _Cell(value_144.value)
                                else:
                                    raise
                        except BaseException as value_144:
                            value_143 = value_144
                        if not isinstance(value_143, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_143):
                                    pass
                            except BaseException as value_144:
                                value_143 = value_144
                        if value_143 is not None:
                            raise value_143
                        value_149 = local_t2p_l1955_a305959a88_141._value if not local_t2p_l1955_a305959a88_141._state else local_t2p_l1955_a305959a88_141.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_149, True)
                    else:
                        raise
            except BaseException as value_122:
                value_121 = value_122
            if not isinstance(value_121, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_121):
                        def value_150():
                            nonlocal local_t2p_l1932_807f741944_1, local_t2p_l1936_768769824c_5, local_t2p_l1952_f207d3ada9_119
                            value_151 = local_t2p_l1951_7cd0ef6037_116
                            value_152 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_151, True)
                        value_150()
                except BaseException as value_122:
                    value_121 = value_122
            if value_121 is not None:
                raise value_121
            value_153 = local_t2p_l1946_3867da3718_61
            value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
            local_t2p_l1957_1d4b5b89c9_154 = value_154
            value_156 = local_t2p_l1957_1d4b5b89c9_154
            value_157 = value_156.tag
            value_158 = value_157 == 0
            value_159 = value_158
            if not value_158:
                value_160 = local_t2p_l1957_1d4b5b89c9_154
                value_161 = value_160.tag
                value_162 = value_161 == 1
                value_159 = value_162
            if value_159:
                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_163 = value_164
            else:
                value_165 = local_t2p_l1957_1d4b5b89c9_154
                local_t2p_l1958_64a041347a_165 = value_165
                value_167 = local_t2p_l1958_64a041347a_165
                value_168 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                value_168 = value_168._value if not value_168._state else value_168.get()
                value_169 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_168, "symbols", "symbols", True)
                value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_169, "init", True)
                value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_167, value_170, True)
                local_t2p_l1959_956617fd9c_171 = value_171
                value_173 = local_t2p_l1958_64a041347a_165
                value_174 = local_t2p_l1959_956617fd9c_171
                value_175 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_173, value_174, True)
                local_t2p_l1960_1baf76544d_175 = value_175
                value_177 = local_t2p_l1960_1baf76544d_175
                value_178 = value_177.tag
                value_179 = value_178 == 0
                value_180 = value_179
                if not value_179:
                    value_181 = local_t2p_l1960_1baf76544d_175
                    value_182 = value_181.tag
                    value_183 = value_182 == 1
                    value_180 = value_183
                if value_180:
                    value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_184 = value_185
                else:
                    value_186 = local_t2p_l1960_1baf76544d_175
                    value_187 = local_t2p_l1958_64a041347a_165
                    value_188 = local_t2p_l1959_956617fd9c_171
                    def value_189():
                        nonlocal local_t2p_l1932_807f741944_1, local_t2p_l1936_768769824c_5
                        value_190 = _Vector([], 0)
                        local_t2p_l1961_2b72974e14_190 = _Cell(value_190)
                        value_192 = local_t2p_l1961_2b72974e14_190
                        value_193 = value_192
                        return value_193
                    value_194 = value_189()
                    value_195 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_186, value_187, value_188, value_194, True)
                    value_184 = value_195
                value_196 = value_184
                value_163 = value_196
            value_197 = value_163
            raise _Return(value_197)
        else:
            value_198 = local_t2p_l1932_807f741944_1
            local_t2p_l1962_a090753d35_198 = value_198
            value_200 = local_t2p_l1962_a090753d35_198
            value_201 = "callback"
            value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
            value_203 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_200, value_202, True)
            local_t2p_l1963_76f0b6ca26_203 = value_203
            value_205 = local_t2p_l1962_a090753d35_198
            value_206 = local_t2p_l1963_76f0b6ca26_203
            value_207 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_205, value_206, True)
            local_t2p_l1964_7d83f17a53_207 = value_207
            value_209 = local_t2p_l1964_7d83f17a53_207
            value_210 = local_t2p_l1962_a090753d35_198
            value_211 = local_t2p_l1963_76f0b6ca26_203
            value_212 = local_t2p_l1936_768769824c_5
            value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_212, "ctx", True)
            value_214 = _Cell(value_213)
            value_215 = local_t2p_l1937_6f7a999de9_7
            value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215, True)
            value_217 = _Cell(value_216)
            value_218 = _Vector([value_214, value_217], 2)
            local_t2p_l1965_cec1d26e1f_218 = _Cell(value_218)
            value_220 = local_t2p_l1965_cec1d26e1f_218
            value_221 = value_220
            value_222 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_209, value_210, value_211, value_221, True)
            value_223 = value_222
            raise _Return(value_223)
        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_224)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386(state, local_t2p_l2005_5e6587bdf0_0, local_t2p_l2006_4eeafad773_1, local_t2p_l2007_8fcd3faea7_2, local_t2p_l2008_5f870fe065_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386"
    if not _by_value:
        local_t2p_l2005_5e6587bdf0_0 = local_t2p_l2005_5e6587bdf0_0._value if not local_t2p_l2005_5e6587bdf0_0._state else local_t2p_l2005_5e6587bdf0_0.get()
        local_t2p_l2006_4eeafad773_1 = local_t2p_l2006_4eeafad773_1._value if not local_t2p_l2006_4eeafad773_1._state else local_t2p_l2006_4eeafad773_1.get()
        local_t2p_l2007_8fcd3faea7_2 = local_t2p_l2007_8fcd3faea7_2._value if not local_t2p_l2007_8fcd3faea7_2._state else local_t2p_l2007_8fcd3faea7_2.get()
        local_t2p_l2008_5f870fe065_3 = local_t2p_l2008_5f870fe065_3._value if not local_t2p_l2008_5f870fe065_3._state else local_t2p_l2008_5f870fe065_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386 = True
    try:
        value_5 = local_t2p_l2008_5f870fe065_3
        value_6 = local_t2p_l2005_5e6587bdf0_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l2006_4eeafad773_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2007_8fcd3faea7_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                value_18 = _Cell(value_17)
                value_19 = capture2._value if not capture2._state else capture2.get()
                value_20 = _Cell(value_19)
                return value_12(value_15, value_18, value_20)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36), (state, capture0, capture1, capture2,))
        value_21 = value_12(value_7, value_9, value_11)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_21, True)
        return None
    except _Return as returned:
        return returned.value
