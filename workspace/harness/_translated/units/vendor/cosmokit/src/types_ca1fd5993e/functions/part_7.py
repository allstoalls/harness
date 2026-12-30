# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_module__beee408a80 = False
def fn_vendor_cosmokit_src_types_ts_t2p_module__beee408a80(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_module__beee408a80"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__beee408a80, unit_5d9771473774, unit_dbeee1d3e2c3
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__beee408a80:
        from harness._translated.units.vendor.cosmokit.src import volatile_8d75acbcf9 as unit_5d9771473774
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__beee408a80 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l140_e536a2cffc_5 = _Cell(value_5)
        value_7 = local_t2p_l140_e536a2cffc_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_module__28096d2844 = False
def fn_vendor_cosmokit_src_types_ts_t2p_module__28096d2844(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_module__28096d2844"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__28096d2844, unit_5f1acd6a945c, unit_5f3557233179, unit_968afcee9ac7
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__28096d2844:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_2 as unit_968afcee9ac7
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__28096d2844 = True
    try:
        def value_1():
            def invoke():
                return unit_968afcee9ac7.fn_vendor_cosmokit_src_types_ts_t2p_module__fbffc78b5b(state)
            def clone():
                return value_1()
            return _Function(unit_968afcee9ac7.fn_vendor_cosmokit_src_types_ts_t2p_module__fbffc78b5b, invoke, clone, state._function_code(unit_968afcee9ac7.fn_vendor_cosmokit_src_types_ts_t2p_module__fbffc78b5b), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isNullable", "./misc.ts", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd(state)
            def clone():
                return value_5()
            return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_module__62b8e760fd), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isVolatile", "./volatile.ts", value_6, True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_4, value_8], 2)
        local_t2p_l142_7614050236_9 = _Cell(value_9)
        value_11 = local_t2p_l142_7614050236_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_b23099e680 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_24_b23099e680(state, local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2, local_t2p_l228_6a7fb1bc94_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_24_b23099e680"
    if not _by_value:
        local_t2p_l225_a8efe57cb0_0 = local_t2p_l225_a8efe57cb0_0._value if not local_t2p_l225_a8efe57cb0_0._state else local_t2p_l225_a8efe57cb0_0.get()
        local_t2p_l226_6c9e9c148d_1 = local_t2p_l226_6c9e9c148d_1._value if not local_t2p_l226_6c9e9c148d_1._state else local_t2p_l226_6c9e9c148d_1.get()
        local_t2p_l228_6a7fb1bc94_3 = local_t2p_l228_6a7fb1bc94_3._value if not local_t2p_l228_6a7fb1bc94_3._state else local_t2p_l228_6a7fb1bc94_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_b23099e680, unit_51fda80c043a, unit_5f3557233179
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_b23099e680:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_b23099e680 = True
    try:
        value_5 = local_t2p_l228_6a7fb1bc94_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l225_a8efe57cb0_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l226_6c9e9c148d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l228_6a7fb1bc94_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_fn_2432_f2e8ce74db(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_22_0573cdc9e2 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_22_0573cdc9e2(state, local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1, local_t2p_l247_8ba40fafca_2, local_t2p_l248_babe08786a_3, local_t2p_l249_fdaedc4341_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_22_0573cdc9e2"
    if not _by_value:
        local_t2p_l245_2dbae27358_0 = local_t2p_l245_2dbae27358_0._value if not local_t2p_l245_2dbae27358_0._state else local_t2p_l245_2dbae27358_0.get()
        local_t2p_l246_0cb76d6b74_1 = local_t2p_l246_0cb76d6b74_1._value if not local_t2p_l246_0cb76d6b74_1._state else local_t2p_l246_0cb76d6b74_1.get()
        local_t2p_l247_8ba40fafca_2 = local_t2p_l247_8ba40fafca_2._value if not local_t2p_l247_8ba40fafca_2._state else local_t2p_l247_8ba40fafca_2.get()
        local_t2p_l248_babe08786a_3 = local_t2p_l248_babe08786a_3._value if not local_t2p_l248_babe08786a_3._state else local_t2p_l248_babe08786a_3.get()
        local_t2p_l249_fdaedc4341_4 = local_t2p_l249_fdaedc4341_4._value if not local_t2p_l249_fdaedc4341_4._state else local_t2p_l249_fdaedc4341_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_22_0573cdc9e2, unit_51fda80c043a, unit_cf49a410868e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_22_0573cdc9e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_e as unit_cf49a410868e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_22_0573cdc9e2 = True
    try:
        value_6 = local_t2p_l245_2dbae27358_0
        value_7 = local_t2p_l249_fdaedc4341_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l246_0cb76d6b74_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l247_8ba40fafca_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l248_babe08786a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l249_fdaedc4341_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_fn_2265_15dddfa97b(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6221_419ace0c5c = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_6221_419ace0c5c(state, local_t2p_l389_3da7494dc8_0, local_t2p_l390_a7b6cdc305_1, local_t2p_l391_0a6d4143c5_2, local_t2p_l392_0156687b58_3, local_t2p_l393_684f42a4bb_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_6221_419ace0c5c"
    if not _by_value:
        local_t2p_l392_0156687b58_3 = local_t2p_l392_0156687b58_3._value if not local_t2p_l392_0156687b58_3._state else local_t2p_l392_0156687b58_3.get()
        local_t2p_l393_684f42a4bb_4 = local_t2p_l393_684f42a4bb_4._value if not local_t2p_l393_684f42a4bb_4._state else local_t2p_l393_684f42a4bb_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6221_419ace0c5c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6221_419ace0c5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6221_419ace0c5c = True
    try:
        value_6 = local_t2p_l392_0156687b58_3
        local_t2p_l394_ee865972b1_6 = value_6
        value_8 = local_t2p_l394_ee865972b1_6
        value_9 = "valueOf"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l395_a63f6b0a08_11 = value_11
        value_13 = local_t2p_l394_ee865972b1_6
        value_14 = local_t2p_l395_a63f6b0a08_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l396_9ca710b6bd_15 = value_15
        value_17 = local_t2p_l396_9ca710b6bd_15
        value_18 = local_t2p_l394_ee865972b1_6
        value_19 = local_t2p_l395_a63f6b0a08_11
        value_20 = _Vector([], 0)
        local_t2p_l397_42544d1d8d_20 = _Cell(value_20)
        value_22 = local_t2p_l397_42544d1d8d_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = local_t2p_l393_684f42a4bb_4
        local_t2p_l398_6356d2a8f4_26 = value_26
        value_28 = local_t2p_l398_6356d2a8f4_26
        value_29 = "valueOf"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l399_3667e9a70a_31 = value_31
        value_33 = local_t2p_l398_6356d2a8f4_26
        value_34 = local_t2p_l399_3667e9a70a_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l400_502dc902b0_35 = value_35
        value_37 = local_t2p_l400_502dc902b0_35
        value_38 = local_t2p_l398_6356d2a8f4_26
        value_39 = local_t2p_l399_3667e9a70a_31
        value_40 = _Vector([], 0)
        local_t2p_l401_708029a851_40 = _Cell(value_40)
        value_42 = local_t2p_l401_708029a851_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_43, True)
        value_45 = value_44
        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_25, value_45, True)
        value_47 = value_46
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
        return value_48
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e(state, local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1, local_t2p_l404_5f22ac6c13_2, local_t2p_l405_1e5446f27f_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e"
    if not _by_value:
        local_t2p_l402_f15f260e94_0 = local_t2p_l402_f15f260e94_0._value if not local_t2p_l402_f15f260e94_0._state else local_t2p_l402_f15f260e94_0.get()
        local_t2p_l403_6b35d8057f_1 = local_t2p_l403_6b35d8057f_1._value if not local_t2p_l403_6b35d8057f_1._state else local_t2p_l403_6b35d8057f_1.get()
        local_t2p_l405_1e5446f27f_3 = local_t2p_l405_1e5446f27f_3._value if not local_t2p_l405_1e5446f27f_3._state else local_t2p_l405_1e5446f27f_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e = True
    try:
        value_5 = local_t2p_l405_1e5446f27f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l402_f15f260e94_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l403_6b35d8057f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l405_1e5446f27f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l405_1e5446f27f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cosmokit_src_types_ts_t2p_fn_6221_419ace0c5c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__817a422821 = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__817a422821(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__817a422821"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__817a422821, unit_63eca28218a2, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__817a422821:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_4 as unit_63eca28218a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__817a422821 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_63eca28218a2.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_63eca28218a2.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5, invoke, clone, state._function_code(unit_63eca28218a2.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:5314", "deepEqual", 3.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts__initializa_fe8c4ed293 = False
def fn_vendor_cosmokit_src_types_ts__initializa_fe8c4ed293(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_types_ts__initializa_fe8c4ed293"
    global _linked_fn_vendor_cosmokit_src_types_ts__initializa_fe8c4ed293, unit_963808828b0a
    if not _linked_fn_vendor_cosmokit_src_types_ts__initializa_fe8c4ed293:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_1 as unit_963808828b0a
        _linked_fn_vendor_cosmokit_src_types_ts__initializa_fe8c4ed293 = True
    try:
        value_1 = unit_963808828b0a.fn_vendor_cosmokit_src_types_ts__initializa_de681e938d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
