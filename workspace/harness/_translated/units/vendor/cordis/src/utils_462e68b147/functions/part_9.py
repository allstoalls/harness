# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e = False
def fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e(state, local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e"
    if not _by_value:
        local_t2p_l439_3c123da189_1 = local_t2p_l439_3c123da189_1._value if not local_t2p_l439_3c123da189_1._state else local_t2p_l439_3c123da189_1.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e = True
    try:
        value_3 = local_t2p_l439_3c123da189_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "map", True)
        local_t2p_l440_8d797c0d3a_4 = value_4
        value_6 = local_t2p_l440_8d797c0d3a_4
        value_7 = "values"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l441_8510a59661_9 = value_9
        value_11 = local_t2p_l440_8d797c0d3a_4
        value_12 = local_t2p_l441_8510a59661_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l442_981916214f_13 = value_13
        value_15 = local_t2p_l442_981916214f_13
        value_16 = local_t2p_l440_8d797c0d3a_4
        value_17 = local_t2p_l441_8510a59661_9
        value_18 = _Vector([], 0)
        local_t2p_l443_7cdff1acde_18 = _Cell(value_18)
        value_20 = local_t2p_l443_7cdff1acde_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8(state, local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8"
    if not _by_value:
        local_t2p_l534_4bfc2a95c8_0 = local_t2p_l534_4bfc2a95c8_0._value if not local_t2p_l534_4bfc2a95c8_0._state else local_t2p_l534_4bfc2a95c8_0.get()
        local_t2p_l535_ce7ac7303c_1 = local_t2p_l535_ce7ac7303c_1._value if not local_t2p_l535_ce7ac7303c_1._state else local_t2p_l535_ce7ac7303c_1.get()
        local_t2p_l537_b6bbef3564_3 = local_t2p_l537_b6bbef3564_3._value if not local_t2p_l537_b6bbef3564_3._state else local_t2p_l537_b6bbef3564_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8, unit_309c3ac679f3, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8 = True
    try:
        value_5 = local_t2p_l535_ce7ac7303c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l537_b6bbef3564_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l534_4bfc2a95c8_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l537_b6bbef3564_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l537_b6bbef3564_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_getTraceable__2eb7423f14(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8(state, local_t2p_l702_aeca9e656a_0, local_t2p_l703_80f3c30de0_1, local_t2p_l704_98633b8250_2, local_t2p_l705_e7f5534963_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8"
    if not _by_value:
        local_t2p_l702_aeca9e656a_0 = local_t2p_l702_aeca9e656a_0._value if not local_t2p_l702_aeca9e656a_0._state else local_t2p_l702_aeca9e656a_0.get()
        local_t2p_l703_80f3c30de0_1 = local_t2p_l703_80f3c30de0_1._value if not local_t2p_l703_80f3c30de0_1._state else local_t2p_l703_80f3c30de0_1.get()
        local_t2p_l705_e7f5534963_3 = local_t2p_l705_e7f5534963_3._value if not local_t2p_l705_e7f5534963_3._state else local_t2p_l705_e7f5534963_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8, unit_51fda80c043a, unit_f286ad9b615e
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_8 as unit_f286ad9b615e
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8 = True
    try:
        value_5 = local_t2p_l703_80f3c30de0_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l705_e7f5534963_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l702_aeca9e656a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l705_e7f5534963_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_buildOuterSta_ee35a2a64a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_2b1c2aeedc = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_2b1c2aeedc(state, local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_2b1c2aeedc"
    if not _by_value:
        local_t2p_l746_59fb67cb5d_0 = local_t2p_l746_59fb67cb5d_0._value if not local_t2p_l746_59fb67cb5d_0._state else local_t2p_l746_59fb67cb5d_0.get()
        local_t2p_l747_6887dac200_1 = local_t2p_l747_6887dac200_1._value if not local_t2p_l747_6887dac200_1._state else local_t2p_l747_6887dac200_1.get()
        local_t2p_l749_43b5bcfde9_3 = local_t2p_l749_43b5bcfde9_3._value if not local_t2p_l749_43b5bcfde9_3._state else local_t2p_l749_43b5bcfde9_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_2b1c2aeedc, unit_51fda80c043a, unit_6411b0b63bec
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_2b1c2aeedc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_2b1c2aeedc = True
    try:
        value_5 = local_t2p_l747_6887dac200_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l749_43b5bcfde9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l746_59fb67cb5d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l749_43b5bcfde9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l749_43b5bcfde9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l749_43b5bcfde9_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_createCallabl_f541691759(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a, unit_73e301235121
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cordis_src_utils_ts_t2p_call_vend_2b1c2aeedc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cordis_src_utils_ts_t2p_call_vend_2b1c2aeedc, invoke, clone, state._function_code(fn_vendor_cordis_src_utils_ts_t2p_call_vend_2b1c2aeedc), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:9297", "createCallable", 3.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
