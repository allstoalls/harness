# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87 = False
def fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87"
    if not _by_value:
        local_t2p_l28_fa5f01525c_3 = local_t2p_l28_fa5f01525c_3._value if not local_t2p_l28_fa5f01525c_3._state else local_t2p_l28_fa5f01525c_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0e25d4f9ffb, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_0 as unit_a0e25d4f9ffb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:974", "isArrayBufferLike", 1.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l28_fa5f01525c_3
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l29_4c5d1997b2_11 = _Cell(value_11)
        value_13 = local_t2p_l29_4c5d1997b2_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "isArrayBufferLike", True, True)
        local_t2p_l30_f4b3324412_15 = value_15
        value_17 = local_t2p_l30_f4b3324412_15
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_20 = local_t2p_l30_f4b3324412_15
            value_19 = value_20
        else:
            value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "ArrayBuffer", True, True)
            local_t2p_l31_c45a39a612_21 = value_21
            value_23 = local_t2p_l31_c45a39a612_21
            value_24 = "isView"
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
            local_t2p_l32_adacdc6612_26 = value_26
            value_28 = local_t2p_l31_c45a39a612_21
            value_29 = local_t2p_l32_adacdc6612_26
            value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
            local_t2p_l33_2273933e52_30 = value_30
            value_32 = local_t2p_l33_2273933e52_30
            value_33 = local_t2p_l31_c45a39a612_21
            value_34 = local_t2p_l32_adacdc6612_26
            value_35 = local_t2p_l28_fa5f01525c_3
            value_36 = _Cell(value_35)
            value_37 = _Vector([value_36], 1)
            local_t2p_l34_ff37ecc8ca_37 = _Cell(value_37)
            value_39 = local_t2p_l34_ff37ecc8ca_37
            value_40 = value_39
            value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_40, True)
            value_42 = value_41
            value_19 = value_42
        value_43 = value_19
        return value_43
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746(state, local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l424_7b20a309d4_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746"
    if not _by_value:
        local_t2p_l421_8683cd7679_0 = local_t2p_l421_8683cd7679_0._value if not local_t2p_l421_8683cd7679_0._state else local_t2p_l421_8683cd7679_0.get()
        local_t2p_l422_e0d8907585_1 = local_t2p_l422_e0d8907585_1._value if not local_t2p_l422_e0d8907585_1._state else local_t2p_l422_e0d8907585_1.get()
        local_t2p_l424_7b20a309d4_3 = local_t2p_l424_7b20a309d4_3._value if not local_t2p_l424_7b20a309d4_3._state else local_t2p_l424_7b20a309d4_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746, unit_51fda80c043a, unit_613f6f1db720
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_a as unit_613f6f1db720
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746 = True
    try:
        value_5 = local_t2p_l424_7b20a309d4_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l421_8683cd7679_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l422_e0d8907585_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l424_7b20a309d4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l424_7b20a309d4_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_613f6f1db720.fn_vendor_cosmokit_src_types_ts_t2p_fn_6348_ebdd4c6ce6(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d(state, local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d"
    if not _by_value:
        local_t2p_l454_5c168e2a85_0 = local_t2p_l454_5c168e2a85_0._value if not local_t2p_l454_5c168e2a85_0._state else local_t2p_l454_5c168e2a85_0.get()
        local_t2p_l455_0676711305_1 = local_t2p_l455_0676711305_1._value if not local_t2p_l455_0676711305_1._state else local_t2p_l455_0676711305_1.get()
        local_t2p_l457_5c93c63624_3 = local_t2p_l457_5c93c63624_3._value if not local_t2p_l457_5c93c63624_3._state else local_t2p_l457_5c93c63624_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d, unit_51fda80c043a, unit_5f3557233179
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d = True
    try:
        value_5 = local_t2p_l457_5c93c63624_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l454_5c168e2a85_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l455_0676711305_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l457_5c93c63624_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
