# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_897511d883 = False
def fn____npm_cache_packages_e149b34141797f1bdf_897511d883(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_897511d883"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_897511d883, unit_232313f05355, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_897511d883:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_897511d883 = True
    try:
        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = local_t2p_l6_67104717c4_6
        value_9 = local_t2p_l5_b0cb50bf84_4
        local_t2p_l7_cf2c831fd4_9 = value_9
        value_11 = local_t2p_l7_cf2c831fd4_9
        value_12 = value_11.tag
        value_13 = value_12 == 0
        value_14 = value_13
        if not value_13:
            value_15 = local_t2p_l7_cf2c831fd4_9
            value_16 = value_15.tag
            value_17 = value_16 == 1
            value_14 = value_17
        if value_14:
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_18 = value_19
        else:
            value_20 = local_t2p_l7_cf2c831fd4_9
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "callee", True)
            value_18 = value_21
        value_22 = value_18
        local_t2p_l8_73d7c64049_22 = value_22
        value_24 = local_t2p_l8_73d7c64049_22
        value_25 = value_24.tag
        value_26 = value_25 == 0
        value_27 = value_26
        if not value_26:
            value_28 = local_t2p_l8_73d7c64049_22
            value_29 = value_28.tag
            value_30 = value_29 == 1
            value_27 = value_30
        if value_27:
            value_32 = local_t2p_l4_683efe3e44_3
            value_31 = value_32
        else:
            value_33 = local_t2p_l8_73d7c64049_22
            value_31 = value_33
        value_34 = value_31
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "callee", value_34, True)
        value_36 = local_t2p_l6_67104717c4_6
        value_37 = local_t2p_l5_b0cb50bf84_4
        local_t2p_l9_48b1474cb7_37 = value_37
        value_39 = local_t2p_l9_48b1474cb7_37
        value_40 = value_39.tag
        value_41 = value_40 == 0
        value_42 = value_41
        if not value_41:
            value_43 = local_t2p_l9_48b1474cb7_37
            value_44 = value_43.tag
            value_45 = value_44 == 1
            value_42 = value_45
        if value_42:
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_46 = value_47
        else:
            value_48 = local_t2p_l9_48b1474cb7_37
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "Err", True)
            value_46 = value_49
        value_50 = value_46
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, "Err", value_50, True)
        value_52 = local_t2p_l6_67104717c4_6
        value_53 = value_52
        return value_53
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14efc858aa = False
def fn____npm_cache_packages_e149b34141797f1bdf_14efc858aa(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14efc858aa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14efc858aa, unit_5f1acd6a945c, unit_b46ff0af19d6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14efc858aa:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14efc858aa = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6579084ba4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6579084ba4(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2, local_t2p_l70_df915044d4_3, local_t2p_l71_410ee583b3_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6579084ba4"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
        local_t2p_l71_410ee583b3_4 = local_t2p_l71_410ee583b3_4._value if not local_t2p_l71_410ee583b3_4._state else local_t2p_l71_410ee583b3_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6579084ba4, unit_05c5b9600a1d, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6579084ba4:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6579084ba4 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        local_t2p_l72_8a8b358134_7 = value_7
        value_9 = local_t2p_l72_8a8b358134_7
        value_10 = "finalizeIssue"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l73_0c46b7f83c_12 = value_12
        value_14 = local_t2p_l72_8a8b358134_7
        value_15 = local_t2p_l73_0c46b7f83c_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l74_dfd2936577_16 = value_16
        value_18 = local_t2p_l74_dfd2936577_16
        value_19 = local_t2p_l72_8a8b358134_7
        value_20 = local_t2p_l73_0c46b7f83c_12
        value_21 = local_t2p_l71_410ee583b3_4
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l67_c324e1f797_0
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = _Cell(value_24)
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l75_8904cfc5f1_27 = value_27
        value_29 = local_t2p_l75_8904cfc5f1_27
        value_30 = "config"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l76_7abea40ec6_32 = value_32
        value_34 = local_t2p_l75_8904cfc5f1_27
        value_35 = local_t2p_l76_7abea40ec6_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l77_93acd82ba8_36 = value_36
        value_38 = local_t2p_l77_93acd82ba8_36
        value_39 = local_t2p_l75_8904cfc5f1_27
        value_40 = local_t2p_l76_7abea40ec6_32
        value_41 = _Vector([], 0)
        local_t2p_l78_74f2c69a00_41 = _Cell(value_41)
        value_43 = local_t2p_l78_74f2c69a00_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_44, True)
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_22, value_25, value_47], 3)
        local_t2p_l79_e582939d8a_48 = _Cell(value_48)
        value_50 = local_t2p_l79_e582939d8a_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_51, True)
        value_53 = value_52
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479(state, local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1, local_t2p_l139_5521bc3a57_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479"
    if not _by_value:
        local_t2p_l139_5521bc3a57_2 = local_t2p_l139_5521bc3a57_2._value if not local_t2p_l139_5521bc3a57_2._state else local_t2p_l139_5521bc3a57_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479 = True
    try:
        value_4 = local_t2p_l139_5521bc3a57_2
        value_5 = local_t2p_l139_5521bc3a57_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7(state, local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7"
    if not _by_value:
        local_t2p_l249_fdaedc4341_0 = local_t2p_l249_fdaedc4341_0._value if not local_t2p_l249_fdaedc4341_0._state else local_t2p_l249_fdaedc4341_0.get()
        local_t2p_l250_56655f14ae_1 = local_t2p_l250_56655f14ae_1._value if not local_t2p_l250_56655f14ae_1._state else local_t2p_l250_56655f14ae_1.get()
        local_t2p_l251_ee109d0e5e_2 = local_t2p_l251_ee109d0e5e_2._value if not local_t2p_l251_ee109d0e5e_2._state else local_t2p_l251_ee109d0e5e_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7, unit_89ba89eaf5d5, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_7 as unit_89ba89eaf5d5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7 = True
    try:
        value_4 = local_t2p_l251_ee109d0e5e_2
        value_5 = local_t2p_l251_ee109d0e5e_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "value_1082", value_6, True)
        value_8 = local_t2p_l251_ee109d0e5e_2
        value_9 = local_t2p_l249_fdaedc4341_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l250_56655f14ae_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_9f7b1a0c81(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_9f7b1a0c81, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_9f7b1a0c81), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_047d04fb69 = False
def fn____npm_cache_packages_e149b34141797f1bdf_047d04fb69(state, local_t2p_l305_b60955803d_0, local_t2p_l306_e215249c92_1, local_t2p_l307_165bfd6498_2, local_t2p_l308_3e54626ab3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_047d04fb69"
    if not _by_value:
        local_t2p_l308_3e54626ab3_3 = local_t2p_l308_3e54626ab3_3._value if not local_t2p_l308_3e54626ab3_3._state else local_t2p_l308_3e54626ab3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_047d04fb69, unit_36bc92ef753e, unit_ac2a4879f67a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_047d04fb69:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_0 as unit_36bc92ef753e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_047d04fb69 = True
    try:
        value_5 = local_t2p_l308_3e54626ab3_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3, invoke, clone, state._function_code(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "(schema, value, _ctx) => {\n    const ctx = _ctx ? { ..._ctx, async: false } : { async: false };\n    const result = schema._zod.run({ value, issues: [] }, ctx);\n    if (result instanceof Promise) {\n        throw new core.$ZodAsyncError();\n    }\n    return result.issues.length ? failure(_Err, result.issues, ctx) : { success: true, data: result.value };\n}", False, True, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc53c1e59b = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc53c1e59b(state, local_t2p_l456_b9221b7e47_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc53c1e59b"
    if not _by_value:
        local_t2p_l456_b9221b7e47_0 = local_t2p_l456_b9221b7e47_0._value if not local_t2p_l456_b9221b7e47_0._state else local_t2p_l456_b9221b7e47_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc53c1e59b, unit_0260a531f05d, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc53c1e59b:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc53c1e59b = True
    try:
        value_2 = local_t2p_l456_b9221b7e47_0
        value_3 = local_t2p_l456_b9221b7e47_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        local_t2p_l457_5c93c63624_4 = value_4
        value_6 = local_t2p_l456_b9221b7e47_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_6, "result_5711", True)
        value_8 = local_t2p_l457_5c93c63624_4
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_7, value_8, True)
        value_10 = local_t2p_l457_5c93c63624_4
        value_11 = value_10
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_11, True)
        value_13 = local_t2p_l456_b9221b7e47_0
        def value_14():
            def invoke(argument0):
                return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0(state, _Cell(argument0))
            def clone():
                return value_14()
            return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0), (state, ))
        value_15 = value_14()
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_86fed1a8c0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_86fed1a8c0(state, local_t2p_l668_105b601752_0, local_t2p_l669_b5eb9cb06d_1, local_t2p_l670_82db0306ec_2, local_t2p_l671_de96e09137_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_86fed1a8c0"
    if not _by_value:
        local_t2p_l668_105b601752_0 = local_t2p_l668_105b601752_0._value if not local_t2p_l668_105b601752_0._state else local_t2p_l668_105b601752_0.get()
        local_t2p_l669_b5eb9cb06d_1 = local_t2p_l669_b5eb9cb06d_1._value if not local_t2p_l669_b5eb9cb06d_1._state else local_t2p_l669_b5eb9cb06d_1.get()
        local_t2p_l671_de96e09137_3 = local_t2p_l671_de96e09137_3._value if not local_t2p_l671_de96e09137_3._state else local_t2p_l671_de96e09137_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_86fed1a8c0, unit_51fda80c043a, unit_ca6ee9c8fcbb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_86fed1a8c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_c as unit_ca6ee9c8fcbb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_86fed1a8c0 = True
    try:
        value_5 = local_t2p_l671_de96e09137_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l668_105b601752_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l669_b5eb9cb06d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l671_de96e09137_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_7932bfa432(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_47c49929d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_47c49929d6(state, local_t2p_l782_9fb05ece17_0, local_t2p_l783_2669cbf378_1, local_t2p_l784_c1f4f6aa18_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_47c49929d6"
    if not _by_value:
        local_t2p_l782_9fb05ece17_0 = local_t2p_l782_9fb05ece17_0._value if not local_t2p_l782_9fb05ece17_0._state else local_t2p_l782_9fb05ece17_0.get()
        local_t2p_l783_2669cbf378_1 = local_t2p_l783_2669cbf378_1._value if not local_t2p_l783_2669cbf378_1._state else local_t2p_l783_2669cbf378_1.get()
        local_t2p_l784_c1f4f6aa18_2 = local_t2p_l784_c1f4f6aa18_2._value if not local_t2p_l784_c1f4f6aa18_2._state else local_t2p_l784_c1f4f6aa18_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_47c49929d6, unit_51fda80c043a, unit_64e3f6c26f55, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_47c49929d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_47c49929d6 = True
    try:
        value_4 = local_t2p_l783_2669cbf378_1
        value_5 = local_t2p_l784_c1f4f6aa18_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l785_e1d90031cb_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l785_e1d90031cb_6
                value_11 = local_t2p_l784_c1f4f6aa18_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:8097:8103:parameterInput", value_12, True)
                value_14 = local_t2p_l785_e1d90031cb_6
                value_15 = local_t2p_l784_c1f4f6aa18_2
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, "@t2:async:8105:8110:parameterInput", value_16, True)
                value_18 = local_t2p_l785_e1d90031cb_6
                value_19 = local_t2p_l784_c1f4f6aa18_2
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_18, "@t2:async:8112:8116:parameterInput", value_20, True)
                value_22 = local_t2p_l785_e1d90031cb_6
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_22, "schema_8097", "schema", True, True)
                value_24 = local_t2p_l785_e1d90031cb_6
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_24, "value_8105", "value", True, True)
                value_26 = local_t2p_l785_e1d90031cb_6
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_26, "_ctx_8112", "_ctx", True, True)
                value_28 = local_t2p_l785_e1d90031cb_6
                value_29 = local_t2p_l782_9fb05ece17_0
                value_30 = _Cell(value_29)
                def value_31(capture0):
                    def invoke(argument1):
                        return unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_97f472297e(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0._value if not capture0._state else capture0.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        return value_31(value_34)
                    return _Function(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_97f472297e, invoke, clone, state._function_code(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_97f472297e), (state, capture0,))
                value_35 = value_31(value_30)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_28, value_35, True)
                raise _Return(value_36)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l786_6ad99cade3_36 = _Cell(value_9.value)
                    value_38 = local_t2p_l785_e1d90031cb_6
                    value_39 = local_t2p_l786_6ad99cade3_36._value if not local_t2p_l786_6ad99cade3_36._state else local_t2p_l786_6ad99cade3_36.get()
                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_38, value_39, True)
                    value_41 = local_t2p_l785_e1d90031cb_6
                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_41, True)
                    raise _Return(value_42)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cc23e3194e = False
def fn____npm_cache_packages_e149b34141797f1bdf_cc23e3194e(state, local_t2p_l787_046bc2e8f1_0, local_t2p_l788_cc7389185a_1, local_t2p_l789_b9b5eeef75_2, local_t2p_l790_c854a6275b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cc23e3194e"
    if not _by_value:
        local_t2p_l790_c854a6275b_3 = local_t2p_l790_c854a6275b_3._value if not local_t2p_l790_c854a6275b_3._state else local_t2p_l790_c854a6275b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc23e3194e, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc23e3194e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc23e3194e = True
    try:
        value_5 = local_t2p_l790_c854a6275b_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_47c49929d6(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_47c49929d6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_47c49929d6), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 3.0, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c38dc4a5a = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c38dc4a5a(state, local_t2p_l791_77a3dcc44d_0, local_t2p_l792_e80decd9ae_1, local_t2p_l793_344a959441_2, local_t2p_l794_27b0d47a26_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c38dc4a5a"
    if not _by_value:
        local_t2p_l791_77a3dcc44d_0 = local_t2p_l791_77a3dcc44d_0._value if not local_t2p_l791_77a3dcc44d_0._state else local_t2p_l791_77a3dcc44d_0.get()
        local_t2p_l792_e80decd9ae_1 = local_t2p_l792_e80decd9ae_1._value if not local_t2p_l792_e80decd9ae_1._state else local_t2p_l792_e80decd9ae_1.get()
        local_t2p_l794_27b0d47a26_3 = local_t2p_l794_27b0d47a26_3._value if not local_t2p_l794_27b0d47a26_3._state else local_t2p_l794_27b0d47a26_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c38dc4a5a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c38dc4a5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c38dc4a5a = True
    try:
        value_5 = local_t2p_l794_27b0d47a26_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l791_77a3dcc44d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l792_e80decd9ae_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l794_27b0d47a26_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_cc23e3194e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1fe1390e75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1fe1390e75(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1fe1390e75"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1fe1390e75, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1fe1390e75:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1fe1390e75 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2f0df6cb56
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cceae578f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cceae578f6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cceae578f6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cceae578f6, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cceae578f6:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cceae578f6 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0aa1dca394
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2311f7be27 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2311f7be27(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2311f7be27"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2311f7be27, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2311f7be27:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2311f7be27 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "decode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_76a876b49b = False
def fn____npm_cache_packages_e149b34141797f1bdf_76a876b49b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_76a876b49b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_76a876b49b, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_76a876b49b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_76a876b49b = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_encodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d9d6736ea3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d9d6736ea3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d9d6736ea3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9d6736ea3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9d6736ea3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9d6736ea3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_safeDecode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f980e7b4ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_f980e7b4ee(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f980e7b4ee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f980e7b4ee, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f980e7b4ee:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f980e7b4ee = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_safeDecodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
