# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17(state, local_t2p_l334_b526001ead_0, local_t2p_l335_a902c26e78_1, local_t2p_l336_38fbb941ca_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17"
    if not _by_value:
        local_t2p_l334_b526001ead_0 = local_t2p_l334_b526001ead_0._value if not local_t2p_l334_b526001ead_0._state else local_t2p_l334_b526001ead_0.get()
        local_t2p_l335_a902c26e78_1 = local_t2p_l335_a902c26e78_1._value if not local_t2p_l335_a902c26e78_1._state else local_t2p_l335_a902c26e78_1.get()
        local_t2p_l336_38fbb941ca_2 = local_t2p_l336_38fbb941ca_2._value if not local_t2p_l336_38fbb941ca_2._state else local_t2p_l336_38fbb941ca_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17, unit_51fda80c043a, unit_e52c2eb7c37a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17 = True
    try:
        value_4 = local_t2p_l334_b526001ead_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l335_a902c26e78_1
        value_7 = local_t2p_l336_38fbb941ca_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l336_38fbb941ca_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_method__d3f100a137(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_9101ae48d9 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_9101ae48d9(state, local_t2p_l788_cc7389185a_0, local_t2p_l789_b9b5eeef75_1, local_t2p_l790_c854a6275b_2, local_t2p_l791_77a3dcc44d_3, local_t2p_l792_e80decd9ae_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_9101ae48d9"
    if not _by_value:
        local_t2p_l788_cc7389185a_0 = local_t2p_l788_cc7389185a_0._value if not local_t2p_l788_cc7389185a_0._state else local_t2p_l788_cc7389185a_0.get()
        local_t2p_l789_b9b5eeef75_1 = local_t2p_l789_b9b5eeef75_1._value if not local_t2p_l789_b9b5eeef75_1._state else local_t2p_l789_b9b5eeef75_1.get()
        local_t2p_l790_c854a6275b_2 = local_t2p_l790_c854a6275b_2._value if not local_t2p_l790_c854a6275b_2._state else local_t2p_l790_c854a6275b_2.get()
        local_t2p_l791_77a3dcc44d_3 = local_t2p_l791_77a3dcc44d_3._value if not local_t2p_l791_77a3dcc44d_3._state else local_t2p_l791_77a3dcc44d_3.get()
        local_t2p_l792_e80decd9ae_4 = local_t2p_l792_e80decd9ae_4._value if not local_t2p_l792_e80decd9ae_4._state else local_t2p_l792_e80decd9ae_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_9101ae48d9, unit_7e146a847f0c, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_9101ae48d9:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_9101ae48d9 = True
    try:
        value_6 = local_t2p_l792_e80decd9ae_4
        value_7 = local_t2p_l788_cc7389185a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l789_b9b5eeef75_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l790_c854a6275b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l791_77a3dcc44d_3
        value_14 = _Cell(value_13)
        def value_15(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_generat_d0ec60ab83(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                value_24 = capture3._value if not capture3._state else capture3.get()
                value_25 = _Cell(value_24)
                return value_15(value_18, value_21, value_23, value_25)
            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_generat_d0ec60ab83, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_generat_d0ec60ab83), (state, capture0, capture1, capture2, capture3,))
        value_26 = value_15(value_8, value_10, value_12, value_14)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3(state, local_t2p_l871_93477ab4a2_0, local_t2p_l872_b37558516d_1, local_t2p_l873_0f0d041dcc_2, local_t2p_l874_6b05b47c9c_3, local_t2p_l875_a1e9e482e6_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3"
    if not _by_value:
        local_t2p_l871_93477ab4a2_0 = local_t2p_l871_93477ab4a2_0._value if not local_t2p_l871_93477ab4a2_0._state else local_t2p_l871_93477ab4a2_0.get()
        local_t2p_l872_b37558516d_1 = local_t2p_l872_b37558516d_1._value if not local_t2p_l872_b37558516d_1._state else local_t2p_l872_b37558516d_1.get()
        local_t2p_l873_0f0d041dcc_2 = local_t2p_l873_0f0d041dcc_2._value if not local_t2p_l873_0f0d041dcc_2._state else local_t2p_l873_0f0d041dcc_2.get()
        local_t2p_l874_6b05b47c9c_3 = local_t2p_l874_6b05b47c9c_3._value if not local_t2p_l874_6b05b47c9c_3._state else local_t2p_l874_6b05b47c9c_3.get()
        local_t2p_l875_a1e9e482e6_4 = local_t2p_l875_a1e9e482e6_4._value if not local_t2p_l875_a1e9e482e6_4._state else local_t2p_l875_a1e9e482e6_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3, unit_0318d9b8e7b9, unit_17c2fe8cd71e, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3 = True
    try:
        value_6 = local_t2p_l875_a1e9e482e6_4
        value_7 = local_t2p_l874_6b05b47c9c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l871_93477ab4a2_0
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                return value_11(value_13, value_16)
            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469), (state, capture0, capture1,))
        value_17 = value_11(value_8, value_10)
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getTarget", 2.0, "", False, True, value_17, True)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_18, True)
        value_20 = local_t2p_l875_a1e9e482e6_4
        value_21 = local_t2p_l871_93477ab4a2_0
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l872_b37558516d_1
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l873_0f0d041dcc_2
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l874_6b05b47c9c_3
        value_28 = _Cell(value_27)
        def value_29(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                value_32 = _Cell(value_31)
                value_33 = capture1._value if not capture1._state else capture1.get()
                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                value_35 = _Cell(value_34)
                value_36 = capture2._value if not capture2._state else capture2.get()
                value_37 = _Cell(value_36)
                value_38 = capture3._value if not capture3._state else capture3.get()
                value_39 = _Cell(value_38)
                return value_29(value_32, value_35, value_37, value_39)
            return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_8b0af56ea1), (state, capture0, capture1, capture2, capture3,))
        value_40 = value_29(value_22, value_24, value_26, value_28)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359(state, local_t2p_l892_9fa616feda_0, local_t2p_l893_e4f1de5e53_1, local_t2p_l894_2801a66eb1_2, local_t2p_l895_a5e669fba9_3, local_t2p_l896_cb333022e9_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359"
    if not _by_value:
        local_t2p_l892_9fa616feda_0 = local_t2p_l892_9fa616feda_0._value if not local_t2p_l892_9fa616feda_0._state else local_t2p_l892_9fa616feda_0.get()
        local_t2p_l893_e4f1de5e53_1 = local_t2p_l893_e4f1de5e53_1._value if not local_t2p_l893_e4f1de5e53_1._state else local_t2p_l893_e4f1de5e53_1.get()
        local_t2p_l894_2801a66eb1_2 = local_t2p_l894_2801a66eb1_2._value if not local_t2p_l894_2801a66eb1_2._state else local_t2p_l894_2801a66eb1_2.get()
        local_t2p_l895_a5e669fba9_3 = local_t2p_l895_a5e669fba9_3._value if not local_t2p_l895_a5e669fba9_3._state else local_t2p_l895_a5e669fba9_3.get()
        local_t2p_l896_cb333022e9_4 = local_t2p_l896_cb333022e9_4._value if not local_t2p_l896_cb333022e9_4._state else local_t2p_l896_cb333022e9_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359, unit_1e1d5992a89a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_8 as unit_1e1d5992a89a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359 = True
    try:
        value_6 = local_t2p_l896_cb333022e9_4
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l897_3dd52b6d85_7 = value_7
        value_9 = local_t2p_l897_3dd52b6d85_7
        value_10 = "isArray"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l898_3a443874b5_12 = value_12
        value_14 = local_t2p_l897_3dd52b6d85_7
        value_15 = local_t2p_l898_3a443874b5_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l899_4fde799f57_16 = value_16
        value_18 = local_t2p_l899_4fde799f57_16
        value_19 = local_t2p_l897_3dd52b6d85_7
        value_20 = local_t2p_l898_3a443874b5_12
        value_21 = local_t2p_l893_e4f1de5e53_1
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l900_89fe1ccc52_23 = _Cell(value_23)
        value_25 = local_t2p_l900_89fe1ccc52_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
        if value_29:
            value_31 = local_t2p_l893_e4f1de5e53_1
            local_t2p_l901_5009d65922_31 = value_31
            value_33 = local_t2p_l901_5009d65922_31
            value_34 = "map"
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
            value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
            local_t2p_l902_a41dcfb6d4_36 = value_36
            value_38 = local_t2p_l901_5009d65922_31
            value_39 = local_t2p_l902_a41dcfb6d4_36
            value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
            local_t2p_l903_d57d2019b6_40 = value_40
            value_42 = local_t2p_l903_d57d2019b6_40
            value_43 = local_t2p_l901_5009d65922_31
            value_44 = local_t2p_l902_a41dcfb6d4_36
            value_45 = local_t2p_l895_a5e669fba9_3
            value_46 = _Cell(value_45)
            def value_47(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_48 = capture0._value if not capture0._state else capture0.get()
                    value_49 = _Cell(value_48)
                    return value_47(value_49)
                return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a), (state, capture0,))
            value_50 = value_47(value_46)
            value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_50, True)
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_52], 1)
            local_t2p_l904_e7b9d7ae21_53 = _Cell(value_53)
            value_55 = local_t2p_l904_e7b9d7ae21_53
            value_56 = value_55
            value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_56, True)
            value_58 = value_57
            value_30 = value_58
        else:
            value_59 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l905_9650a0a178_59 = value_59
            value_61 = local_t2p_l905_9650a0a178_59
            value_62 = "entries"
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
            value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
            local_t2p_l906_90092b2cc7_64 = value_64
            value_66 = local_t2p_l905_9650a0a178_59
            value_67 = local_t2p_l906_90092b2cc7_64
            value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
            local_t2p_l907_a3437a993c_68 = value_68
            value_70 = local_t2p_l907_a3437a993c_68
            value_71 = local_t2p_l905_9650a0a178_59
            value_72 = local_t2p_l906_90092b2cc7_64
            value_73 = local_t2p_l893_e4f1de5e53_1
            value_74 = _Cell(value_73)
            value_75 = _Vector([value_74], 1)
            local_t2p_l908_7db36b2428_75 = _Cell(value_75)
            value_77 = local_t2p_l908_7db36b2428_75
            value_78 = value_77
            value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_78, True)
            value_80 = value_79
            value_30 = value_80
        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_30, True)
        value_82 = local_t2p_l896_cb333022e9_4
        value_83 = local_t2p_l892_9fa616feda_0
        value_84 = _Cell(value_83)
        value_85 = local_t2p_l893_e4f1de5e53_1
        value_86 = _Cell(value_85)
        value_87 = local_t2p_l894_2801a66eb1_2
        value_88 = _Cell(value_87)
        value_89 = local_t2p_l895_a5e669fba9_3
        value_90 = _Cell(value_89)
        def value_91(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_92 = capture0._value if not capture0._state else capture0.get()
                value_93 = _storage._copy_e18b50ad06c684(value_92, True)
                value_94 = _Cell(value_93)
                value_95 = capture1._value if not capture1._state else capture1.get()
                value_96 = _storage._copy_e18b50ad06c684(value_95, True)
                value_97 = _Cell(value_96)
                value_98 = capture2._value if not capture2._state else capture2.get()
                value_99 = _Cell(value_98)
                value_100 = capture3._value if not capture3._state else capture3.get()
                value_101 = _Cell(value_100)
                return value_91(value_94, value_97, value_99, value_101)
            return _Function(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6, invoke, clone, state._function_code(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6), (state, capture0, capture1, capture2, capture3,))
        value_102 = value_91(value_84, value_86, value_88, value_90)
        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_82, value_102, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__5b21090190 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__5b21090190(state, local_t2p_l937_05a72c8605_0, local_t2p_l938_4acf75f896_1, local_t2p_l939_cbe7f05893_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__5b21090190"
    if not _by_value:
        local_t2p_l938_4acf75f896_1 = local_t2p_l938_4acf75f896_1._value if not local_t2p_l938_4acf75f896_1._state else local_t2p_l938_4acf75f896_1.get()
        local_t2p_l939_cbe7f05893_2 = local_t2p_l939_cbe7f05893_2._value if not local_t2p_l939_cbe7f05893_2._state else local_t2p_l939_cbe7f05893_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__5b21090190, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__5b21090190:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__5b21090190 = True
    try:
        value_4 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "getTraceable", "getTraceable", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l938_4acf75f896_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l939_cbe7f05893_2
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_9, value_11], 2)
        local_t2p_l940_d44095e315_12 = _Cell(value_12)
        value_14 = local_t2p_l940_d44095e315_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_15, "getTraceable", True, True)
        return value_16
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_8169306970 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_19_8169306970(state, local_t2p_l980_a8ab78fe8b_0, local_t2p_l981_fdcc19d9fb_1, local_t2p_l982_9f3ce3e41f_2, local_t2p_l983_a39571ced0_3, local_t2p_l984_4cbc439eff_4, local_t2p_l985_b7ab385b8e_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_19_8169306970"
    if not _by_value:
        local_t2p_l980_a8ab78fe8b_0 = local_t2p_l980_a8ab78fe8b_0._value if not local_t2p_l980_a8ab78fe8b_0._state else local_t2p_l980_a8ab78fe8b_0.get()
        local_t2p_l981_fdcc19d9fb_1 = local_t2p_l981_fdcc19d9fb_1._value if not local_t2p_l981_fdcc19d9fb_1._state else local_t2p_l981_fdcc19d9fb_1.get()
        local_t2p_l982_9f3ce3e41f_2 = local_t2p_l982_9f3ce3e41f_2._value if not local_t2p_l982_9f3ce3e41f_2._state else local_t2p_l982_9f3ce3e41f_2.get()
        local_t2p_l983_a39571ced0_3 = local_t2p_l983_a39571ced0_3._value if not local_t2p_l983_a39571ced0_3._state else local_t2p_l983_a39571ced0_3.get()
        local_t2p_l985_b7ab385b8e_5 = local_t2p_l985_b7ab385b8e_5._value if not local_t2p_l985_b7ab385b8e_5._state else local_t2p_l985_b7ab385b8e_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_8169306970, unit_1e10c5c55ee0, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_8169306970:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_9 as unit_1e10c5c55ee0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_8169306970 = True
    try:
        value_7 = local_t2p_l980_a8ab78fe8b_0
        value_8 = local_t2p_l981_fdcc19d9fb_1
        value_9 = local_t2p_l985_b7ab385b8e_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l982_9f3ce3e41f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l983_a39571ced0_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l985_b7ab385b8e_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l985_b7ab385b8e_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l985_b7ab385b8e_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_fn_1946_1ad2f2b37e(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value
