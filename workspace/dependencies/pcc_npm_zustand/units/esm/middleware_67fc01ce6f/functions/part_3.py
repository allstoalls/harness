# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_36258f8593 = False
def fn____npm_cache_packages_087394cbb9aede56c3_36258f8593(state) -> None:
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_36258f8593"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_36258f8593, unit_5f1acd6a945c, unit_cd8f1bf3f4c0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_36258f8593:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_36258f8593 = True
    try:
        value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d189d94577 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d189d94577(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d189d94577"
    if not _by_value:
        local_t2p_l106_ce297db04e_0 = local_t2p_l106_ce297db04e_0._value if not local_t2p_l106_ce297db04e_0._state else local_t2p_l106_ce297db04e_0.get()
        local_t2p_l107_4e12ac27c8_1 = local_t2p_l107_4e12ac27c8_1._value if not local_t2p_l107_4e12ac27c8_1._state else local_t2p_l107_4e12ac27c8_1.get()
        local_t2p_l109_9cb708f1bd_3 = local_t2p_l109_9cb708f1bd_3._value if not local_t2p_l109_9cb708f1bd_3._state else local_t2p_l109_9cb708f1bd_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d189d94577, unit_51fda80c043a, unit_b3812b289ee3
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d189d94577:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d189d94577 = True
    try:
        value_5 = local_t2p_l109_9cb708f1bd_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l106_ce297db04e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l107_4e12ac27c8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l109_9cb708f1bd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_f4861eeacc(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1 = False
def fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1(state, local_t2p_l536_9efe786c56_0, local_t2p_l537_b6bbef3564_1, local_t2p_l538_5b7157ca52_2, local_t2p_l539_8d81df9e6d_3, local_t2p_l540_bee0969299_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1"
    if not _by_value:
        local_t2p_l539_8d81df9e6d_3 = local_t2p_l539_8d81df9e6d_3._value if not local_t2p_l539_8d81df9e6d_3._state else local_t2p_l539_8d81df9e6d_3.get()
        local_t2p_l540_bee0969299_4 = local_t2p_l540_bee0969299_4._value if not local_t2p_l540_bee0969299_4._state else local_t2p_l540_bee0969299_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1, unit_232313f05355, unit_5e1635a7b8e7, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1 = True
    try:
        value_6 = local_t2p_l540_bee0969299_4
        local_t2p_l541_21c83f85b0_6 = value_6
        value_8 = local_t2p_l541_21c83f85b0_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l542_38d677de85_12 = value_12
            value_14 = local_t2p_l542_38d677de85_12
            value_15 = value_14
            value_11 = value_15
        else:
            value_16 = local_t2p_l541_21c83f85b0_6
            value_11 = value_16
        value_17 = value_11
        local_t2p_l543_2f6cc98940_17 = value_17
        value_19 = local_t2p_l539_8d81df9e6d_3
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l543_2f6cc98940_17
        value_22 = _Cell(value_21)
        def value_23(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                return value_23(value_26, value_29)
            return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9), (state, capture0, capture1,))
        value_30 = value_23(value_20, value_22)
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "", False, True, value_30, True)
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612 = False
def fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612(state, local_t2p_l569_e4066fede4_0, local_t2p_l570_031a6232cd_1, local_t2p_l571_1d9b267f7c_2, local_t2p_l572_9c6a68fa26_3, local_t2p_l573_faea95a5e7_4, local_t2p_l574_0796ad2be3_5, local_t2p_l575_47f4bb310b_6, local_t2p_l576_40d0b7954d_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612"
    if not _by_value:
        local_t2p_l569_e4066fede4_0 = local_t2p_l569_e4066fede4_0._value if not local_t2p_l569_e4066fede4_0._state else local_t2p_l569_e4066fede4_0.get()
        local_t2p_l570_031a6232cd_1 = local_t2p_l570_031a6232cd_1._value if not local_t2p_l570_031a6232cd_1._state else local_t2p_l570_031a6232cd_1.get()
        local_t2p_l571_1d9b267f7c_2 = local_t2p_l571_1d9b267f7c_2._value if not local_t2p_l571_1d9b267f7c_2._state else local_t2p_l571_1d9b267f7c_2.get()
        local_t2p_l572_9c6a68fa26_3 = local_t2p_l572_9c6a68fa26_3._value if not local_t2p_l572_9c6a68fa26_3._state else local_t2p_l572_9c6a68fa26_3.get()
        local_t2p_l576_40d0b7954d_7 = local_t2p_l576_40d0b7954d_7._value if not local_t2p_l576_40d0b7954d_7._state else local_t2p_l576_40d0b7954d_7.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "nextSlice", False, True)
        local_t2p_l577_ad277bd12b_9 = value_9
        value_11 = local_t2p_l577_ad277bd12b_9
        value_12 = local_t2p_l569_e4066fede4_0
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = local_t2p_l576_40d0b7954d_7
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_15], 1)
        local_t2p_l578_3cf192e1e4_16 = _Cell(value_16)
        value_18 = local_t2p_l578_3cf192e1e4_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_19, "selector", True, True)
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_20, True)
        value_22 = local_t2p_l571_1d9b267f7c_2
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_25 = local_t2p_l572_9c6a68fa26_3
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l577_ad277bd12b_9
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_27, value_30], 2)
        local_t2p_l579_5663c96628_31 = _Cell(value_31)
        value_33 = local_t2p_l579_5663c96628_31
        value_34 = value_33
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_34, "equalityFn", True, True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        value_37 = not (value_36)
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
        if value_40:
            value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "previousSlice", False, True)
            local_t2p_l580_2e3b90f1e5_41 = value_41
            value_43 = local_t2p_l580_2e3b90f1e5_41
            value_44 = local_t2p_l572_9c6a68fa26_3
            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
            value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_45, True)
            value_47 = local_t2p_l570_031a6232cd_1
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_49 = local_t2p_l577_ad277bd12b_9
            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
            local_t2p_l581_a21ccbd132_50 = value_50
            value_52 = local_t2p_l572_9c6a68fa26_3
            value_53 = local_t2p_l581_a21ccbd132_50
            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_52, value_53, True)
            value_55 = local_t2p_l581_a21ccbd132_50
            value_56 = value_55
            value_57 = value_56
            value_58 = _Cell(value_57)
            value_59 = local_t2p_l580_2e3b90f1e5_41
            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
            value_61 = _Cell(value_60)
            value_62 = _Vector([value_58, value_61], 2)
            local_t2p_l582_9d7e92cd4c_62 = _Cell(value_62)
            value_64 = local_t2p_l582_9d7e92cd4c_62
            value_65 = value_64
            value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_47, value_48, value_65, "optListener", True, True)
        else:
            pass
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_67
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703 = False
def fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703(state, local_t2p_l670_82db0306ec_0, local_t2p_l671_de96e09137_1, local_t2p_l672_cebd02ed0f_2, local_t2p_l673_c96414d41c_3, local_t2p_l674_d1ce2788bf_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703"
    if not _by_value:
        local_t2p_l670_82db0306ec_0 = local_t2p_l670_82db0306ec_0._value if not local_t2p_l670_82db0306ec_0._state else local_t2p_l670_82db0306ec_0.get()
        local_t2p_l674_d1ce2788bf_4 = local_t2p_l674_d1ce2788bf_4._value if not local_t2p_l674_d1ce2788bf_4._state else local_t2p_l674_d1ce2788bf_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703 = True
    try:
        value_6 = local_t2p_l674_d1ce2788bf_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            return value_12
        else:
            pass
        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l675_4094721b58_13 = value_13
        value_15 = local_t2p_l675_4094721b58_13
        value_16 = "parse"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l676_0cbaeab165_18 = value_18
        value_20 = local_t2p_l675_4094721b58_13
        value_21 = local_t2p_l676_0cbaeab165_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l677_94601467aa_22 = value_22
        value_24 = local_t2p_l677_94601467aa_22
        value_25 = local_t2p_l675_4094721b58_13
        value_26 = local_t2p_l676_0cbaeab165_18
        value_27 = local_t2p_l674_d1ce2788bf_4
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l670_82db0306ec_0
        value_30 = _Cell(value_29)
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_32 = _Cell(value_31)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_30, value_32)
        value_34 = value_33
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        if value_36:
            value_38 = 0.0
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_41 = value_40
            value_37 = value_41
        else:
            value_42 = local_t2p_l670_82db0306ec_0
            value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "reviver", True)
            value_37 = value_43
        value_44 = _Cell(value_37)
        value_45 = _Vector([value_28, value_44], 2)
        local_t2p_l678_6c87c6a3ff_45 = _Cell(value_45)
        value_47 = local_t2p_l678_6c87c6a3ff_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_48, True)
        value_50 = value_49
        return value_50
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4 = False
def fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4(state, local_t2p_l811_dbc73851c1_0, local_t2p_l812_8be75d12a9_1, local_t2p_l813_c80be2be52_2):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4, unit_9cf40e83cb9a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4 = True
    try:
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "localStorage", True, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067 = False
def fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067(state, local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1, local_t2p_l916_39a91f0ae6_2, local_t2p_l917_2f1829726b_3, local_t2p_l918_0317907e44_4, local_t2p_l919_656cf0cafa_5, local_t2p_l920_69fd72e8f7_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067"
    if not _by_value:
        local_t2p_l914_cc39e8f058_0 = local_t2p_l914_cc39e8f058_0._value if not local_t2p_l914_cc39e8f058_0._state else local_t2p_l914_cc39e8f058_0.get()
        local_t2p_l915_8f4ac80bf9_1 = local_t2p_l915_8f4ac80bf9_1._value if not local_t2p_l915_8f4ac80bf9_1._state else local_t2p_l915_8f4ac80bf9_1.get()
        local_t2p_l919_656cf0cafa_5 = local_t2p_l919_656cf0cafa_5._value if not local_t2p_l919_656cf0cafa_5._state else local_t2p_l919_656cf0cafa_5.get()
        local_t2p_l920_69fd72e8f7_6 = local_t2p_l920_69fd72e8f7_6._value if not local_t2p_l920_69fd72e8f7_6._state else local_t2p_l920_69fd72e8f7_6.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067 = True
    try:
        value_8 = local_t2p_l915_8f4ac80bf9_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l919_656cf0cafa_5
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l920_69fd72e8f7_6
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_12, value_14], 2)
        local_t2p_l921_7b8cf40a5a_15 = _Cell(value_15)
        value_17 = local_t2p_l921_7b8cf40a5a_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_18, "savedSetState", True, True)
        value_20 = local_t2p_l914_cc39e8f058_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = _Vector([], 0)
        local_t2p_l922_ec6882db8b_23 = _Cell(value_23)
        value_25 = local_t2p_l922_ec6882db8b_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_26, "setItem", True, True)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a = False
def fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a(state, local_t2p_l983_a39571ced0_0, local_t2p_l984_4cbc439eff_1, local_t2p_l985_b7ab385b8e_2, local_t2p_l986_7abf4359b2_3, local_t2p_l987_128bf4d0e4_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a"
    if not _by_value:
        local_t2p_l983_a39571ced0_0 = local_t2p_l983_a39571ced0_0._value if not local_t2p_l983_a39571ced0_0._state else local_t2p_l983_a39571ced0_0.get()
        local_t2p_l984_4cbc439eff_1 = local_t2p_l984_4cbc439eff_1._value if not local_t2p_l984_4cbc439eff_1._state else local_t2p_l984_4cbc439eff_1.get()
        local_t2p_l985_b7ab385b8e_2 = local_t2p_l985_b7ab385b8e_2._value if not local_t2p_l985_b7ab385b8e_2._state else local_t2p_l985_b7ab385b8e_2.get()
        local_t2p_l987_128bf4d0e4_4 = local_t2p_l987_128bf4d0e4_4._value if not local_t2p_l987_128bf4d0e4_4._state else local_t2p_l987_128bf4d0e4_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a, unit_51fda80c043a, unit_8b118f05f99e
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a = True
    try:
        value_6 = local_t2p_l983_a39571ced0_0
        value_7 = local_t2p_l987_128bf4d0e4_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l984_4cbc439eff_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l985_b7ab385b8e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l987_128bf4d0e4_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_571c360400(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac = False
def fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac(state, local_t2p_l1050_c6e972a369_0, local_t2p_l1051_c275c7fbfe_1, local_t2p_l1052_78b45c0cec_2, local_t2p_l1053_2918442e62_3, local_t2p_l1054_6d22659b4b_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac"
    if not _by_value:
        local_t2p_l1050_c6e972a369_0 = local_t2p_l1050_c6e972a369_0._value if not local_t2p_l1050_c6e972a369_0._state else local_t2p_l1050_c6e972a369_0.get()
        local_t2p_l1054_6d22659b4b_4 = local_t2p_l1054_6d22659b4b_4._value if not local_t2p_l1054_6d22659b4b_4._state else local_t2p_l1054_6d22659b4b_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac = True
    try:
        value_6 = local_t2p_l1050_c6e972a369_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = _Cell(value_7)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_10 = _Cell(value_9)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_8, value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_16 = 0.0
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = value_18
            value_15 = value_19
        else:
            value_20 = local_t2p_l1050_c6e972a369_0
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = 0.0
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_26 = value_25
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l1054_6d22659b4b_4
            value_29 = _Cell(value_28)
            value_30 = _Vector([value_27, value_29], 2)
            local_t2p_l1055_c754651b30_30 = _Cell(value_30)
            value_32 = local_t2p_l1055_c754651b30_30
            value_33 = value_32
            value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_33, "postRehydrationCallback", True, True)
            value_15 = value_34
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215 = False
def fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215(state, local_t2p_l1147_0f0441cc3f_0, local_t2p_l1148_47a2de92d5_1, local_t2p_l1149_9821e3a5c3_2, local_t2p_l1150_5c304d2740_3, local_t2p_l1151_df4acaaa09_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215"
    if not _by_value:
        local_t2p_l1147_0f0441cc3f_0 = local_t2p_l1147_0f0441cc3f_0._value if not local_t2p_l1147_0f0441cc3f_0._state else local_t2p_l1147_0f0441cc3f_0.get()
        local_t2p_l1148_47a2de92d5_1 = local_t2p_l1148_47a2de92d5_1._value if not local_t2p_l1148_47a2de92d5_1._state else local_t2p_l1148_47a2de92d5_1.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215 = True
    try:
        value_6 = local_t2p_l1148_47a2de92d5_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = _Cell(value_7)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_10 = _Cell(value_9)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_8, value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_16 = 0.0
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = value_18
            value_15 = value_19
        else:
            value_20 = local_t2p_l1148_47a2de92d5_1
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
            local_t2p_l1152_98e9b8f484_21 = value_21
            value_23 = local_t2p_l1152_98e9b8f484_21
            value_24 = "removeItem"
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
            local_t2p_l1153_6cd3bb7472_26 = value_26
            value_28 = local_t2p_l1152_98e9b8f484_21
            value_29 = local_t2p_l1153_6cd3bb7472_26
            value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
            local_t2p_l1154_e0e91b4285_30 = value_30
            value_32 = local_t2p_l1154_e0e91b4285_30
            value_33 = local_t2p_l1152_98e9b8f484_21
            value_34 = local_t2p_l1153_6cd3bb7472_26
            value_35 = local_t2p_l1147_0f0441cc3f_0
            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "name", True)
            value_38 = _Cell(value_37)
            value_39 = _Vector([value_38], 1)
            local_t2p_l1155_4e1c5f6b6a_39 = _Cell(value_39)
            value_41 = local_t2p_l1155_4e1c5f6b6a_39
            value_42 = value_41
            value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_42, True)
            value_44 = value_43
            value_15 = value_44
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_45
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_285bb930af = False
def fn____npm_cache_packages_087394cbb9aede56c3_285bb930af(state, local_t2p_l1205_51ff5ca962_0, local_t2p_l1206_497353d60a_1, local_t2p_l1207_58134b0d4f_2, local_t2p_l1208_bb5100fe78_3, local_t2p_l1209_2e2e786e38_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_285bb930af"
    if not _by_value:
        local_t2p_l1205_51ff5ca962_0 = local_t2p_l1205_51ff5ca962_0._value if not local_t2p_l1205_51ff5ca962_0._state else local_t2p_l1205_51ff5ca962_0.get()
        local_t2p_l1209_2e2e786e38_4 = local_t2p_l1209_2e2e786e38_4._value if not local_t2p_l1209_2e2e786e38_4._state else local_t2p_l1209_2e2e786e38_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_285bb930af, unit_51fda80c043a, unit_5e1635a7b8e7, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_285bb930af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_285bb930af = True
    try:
        value_6 = local_t2p_l1205_51ff5ca962_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l1210_f2562269ef_7 = value_7
        value_9 = local_t2p_l1210_f2562269ef_7
        value_10 = "add"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l1211_2004cbb1f3_12 = value_12
        value_14 = local_t2p_l1210_f2562269ef_7
        value_15 = local_t2p_l1211_2004cbb1f3_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l1212_1a9f128058_16 = value_16
        value_18 = local_t2p_l1212_1a9f128058_16
        value_19 = local_t2p_l1210_f2562269ef_7
        value_20 = local_t2p_l1211_2004cbb1f3_12
        value_21 = local_t2p_l1209_2e2e786e38_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l1213_2ffbcadcdd_23 = _Cell(value_23)
        value_25 = local_t2p_l1213_2ffbcadcdd_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = local_t2p_l1205_51ff5ca962_0
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l1209_2e2e786e38_4
        value_32 = _Cell(value_31)
        def value_33(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                value_36 = capture1._value if not capture1._state else capture1.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                return value_33(value_35, value_38)
            return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d), (state, capture0, capture1,))
        value_39 = value_33(value_30, value_32)
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_39, True)
        return value_40
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d27398333d = False
def fn____npm_cache_packages_087394cbb9aede56c3_d27398333d(state, local_t2p_l1248_b638bb0326_0, local_t2p_l1249_20ebb28f4c_1, local_t2p_l1250_b33f2a40c3_2, local_t2p_l1251_5e5d7c8318_3, local_t2p_l1252_ccf57baf2e_4, local_t2p_l1253_e44fae6421_5, local_t2p_l1254_322aa9bc6c_6, local_t2p_l1255_7c2e749da2_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d27398333d"
    if not _by_value:
        local_t2p_l1248_b638bb0326_0 = local_t2p_l1248_b638bb0326_0._value if not local_t2p_l1248_b638bb0326_0._state else local_t2p_l1248_b638bb0326_0.get()
        local_t2p_l1249_20ebb28f4c_1 = local_t2p_l1249_20ebb28f4c_1._value if not local_t2p_l1249_20ebb28f4c_1._state else local_t2p_l1249_20ebb28f4c_1.get()
        local_t2p_l1253_e44fae6421_5 = local_t2p_l1253_e44fae6421_5._value if not local_t2p_l1253_e44fae6421_5._state else local_t2p_l1253_e44fae6421_5.get()
        local_t2p_l1254_322aa9bc6c_6 = local_t2p_l1254_322aa9bc6c_6._value if not local_t2p_l1254_322aa9bc6c_6._state else local_t2p_l1254_322aa9bc6c_6.get()
        local_t2p_l1255_7c2e749da2_7 = local_t2p_l1255_7c2e749da2_7._value if not local_t2p_l1255_7c2e749da2_7._state else local_t2p_l1255_7c2e749da2_7.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d27398333d, unit_176a4f69985d, unit_232313f05355, unit_2f2b66fd17c0, unit_4d89f1d7a209, unit_51fda80c043a, unit_5e1635a7b8e7, unit_5e223c5a54fc, unit_66cd12e18018, unit_73e301235121, unit_7b3fe7ddb961, unit_856f53a0b353, unit_88a0b801dd28, unit_8b118f05f99e, unit_958813c7e5b7, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b37e5fdd30c9, unit_cd8f1bf3f4c0, unit_d6ab9f6c6ccb, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d27398333d:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_b as unit_2f2b66fd17c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_a as unit_856f53a0b353
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_0 as unit_d6ab9f6c6ccb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d27398333d = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "options", True, True)
        local_t2p_l1256_db7b8302ba_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hasHydrated", True, True)
        local_t2p_l1257_e4bec27cc2_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hydrationListeners", False, True)
        local_t2p_l1258_ee2b8dadb8_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "finishHydrationListeners", False, True)
        local_t2p_l1259_a8d27df13c_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "storage", True, True)
        local_t2p_l1260_54ede439a7_17 = value_17
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "thenableSerialize", False, True)
        local_t2p_l1261_b8de300dd3_19 = value_19
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "setItem", False, True)
        local_t2p_l1262_54f2257155_21 = value_21
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "savedSetState", False, True)
        local_t2p_l1263_ded13b6c2a_23 = value_23
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "configResult", False, True)
        local_t2p_l1264_205ab2dc4c_25 = value_25
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "stateFromStorage", True, True)
        local_t2p_l1265_ed8f8ec145_27 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hydrate", False, True)
        local_t2p_l1266_4b898b4f34_29 = value_29
        value_31 = local_t2p_l1256_db7b8302ba_9
        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1267_d33e6ac9cb_32 = value_32
        value_34 = local_t2p_l1267_d33e6ac9cb_32
        def value_35():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_35()
            return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a), (state, ))
        value_36 = value_35()
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getStorage", 0.0, "", False, True, value_36, True)
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "getStorage", value_37, True)
        value_39 = local_t2p_l1267_d33e6ac9cb_32
        value_40 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "stringify", True)
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_39, "serialize", value_41, True)
        value_43 = local_t2p_l1267_d33e6ac9cb_32
        value_44 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "parse", True)
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_43, "deserialize", value_45, True)
        value_47 = local_t2p_l1267_d33e6ac9cb_32
        def value_48():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_887c527237(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_48()
            return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_887c527237, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_887c527237), (state, ))
        value_49 = value_48()
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "partialize", 1.0, "", False, True, value_49, True)
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_47, "partialize", value_50, True)
        value_52 = local_t2p_l1267_d33e6ac9cb_32
        value_53 = 0.0
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_52, "version", value_54, True)
        value_56 = local_t2p_l1267_d33e6ac9cb_32
        def value_57():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_57()
            return _Function(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99, invoke, clone, state._function_code(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99), (state, ))
        value_58 = value_57()
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "merge", 2.0, "", False, True, value_58, True)
        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_56, "merge", value_59, True)
        value_61 = local_t2p_l1267_d33e6ac9cb_32
        value_62 = local_t2p_l1249_20ebb28f4c_1
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_61, value_62, True)
        value_64 = local_t2p_l1267_d33e6ac9cb_32
        value_65 = value_64
        value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_65, True)
        value_67 = local_t2p_l1257_e4bec27cc2_11
        value_68 = False
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
        value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_69, True)
        value_71 = local_t2p_l1258_ee2b8dadb8_13
        value_72 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_73 = _Vector([], 0)
        local_t2p_l1268_099379b84d_73 = _Cell(value_73)
        value_75 = local_t2p_l1268_099379b84d_73
        value_76 = value_75
        value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_72, value_76, True)
        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_77, True)
        value_79 = local_t2p_l1259_a8d27df13c_15
        value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_81 = _Vector([], 0)
        local_t2p_l1269_3d3f5a42c0_81 = _Cell(value_81)
        value_83 = local_t2p_l1269_3d3f5a42c0_81
        value_84 = value_83
        value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_80, value_84, True)
        value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_85, True)
        value_87 = local_t2p_l1260_54ede439a7_17
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_87, value_88, True)
        value_90 = None
        try:
            try:
                def value_92():
                    nonlocal local_t2p_l1248_b638bb0326_0, local_t2p_l1249_20ebb28f4c_1, local_t2p_l1253_e44fae6421_5, local_t2p_l1254_322aa9bc6c_6, local_t2p_l1255_7c2e749da2_7
                    value_93 = local_t2p_l1256_db7b8302ba_9
                    value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93, True)
                    local_t2p_l1270_8ea8a6f395_94 = value_94
                    value_96 = local_t2p_l1270_8ea8a6f395_94
                    value_97 = "getStorage"
                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                    value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_96, value_98, True)
                    local_t2p_l1271_b9456dd8da_99 = value_99
                    value_101 = local_t2p_l1270_8ea8a6f395_94
                    value_102 = local_t2p_l1271_b9456dd8da_99
                    value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_101, value_102, True)
                    local_t2p_l1272_9f2f24446b_103 = value_103
                    value_105 = local_t2p_l1272_9f2f24446b_103
                    value_106 = local_t2p_l1270_8ea8a6f395_94
                    value_107 = local_t2p_l1271_b9456dd8da_99
                    value_108 = _Vector([], 0)
                    local_t2p_l1273_f9a4ae6046_108 = _Cell(value_108)
                    value_110 = local_t2p_l1273_f9a4ae6046_108
                    value_111 = value_110
                    value_112 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_105, value_106, value_107, value_111, True)
                    value_113 = value_112
                    return value_113
                value_114 = value_92()
                local_t2p_l1274_8901729a71_114 = value_114
                value_116 = local_t2p_l1260_54ede439a7_17
                value_117 = local_t2p_l1274_8901729a71_114
                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_116, value_117, True)
                value_119 = local_t2p_l1274_8901729a71_114
                value_120 = value_119
                value_121 = value_120
            except _Thrown as value_91:
                if value_91.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1275_9115866005_121 = _Cell(value_91.value)
                else:
                    raise
        except BaseException as value_91:
            value_90 = value_91
        if not isinstance(value_90, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_90):
                    pass
            except BaseException as value_91:
                value_90 = value_91
        if value_90 is not None:
            raise value_90
        value_123 = local_t2p_l1260_54ede439a7_17
        value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123, True)
        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_124, True)
        value_126 = not (value_125)
        value_127 = value_126
        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_127,))
        value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_128, True)
        if value_129:
            value_130 = local_t2p_l1248_b638bb0326_0
            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_132 = local_t2p_l1253_e44fae6421_5
            value_133 = _Cell(value_132)
            value_134 = local_t2p_l1256_db7b8302ba_9
            value_135 = _Cell(value_134)
            def value_136(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_137 = capture0._value if not capture0._state else capture0.get()
                    value_138 = _storage._copy_e18b50ad06c684(value_137, True)
                    value_139 = _Cell(value_138)
                    value_140 = capture1._value if not capture1._state else capture1.get()
                    value_141 = _Cell(value_140)
                    return value_136(value_139, value_141)
                return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00), (state, capture0, capture1,))
            value_142 = value_136(value_133, value_135)
            value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_142, True)
            value_144 = _Cell(value_143)
            value_145 = local_t2p_l1254_322aa9bc6c_6
            value_146 = _Cell(value_145)
            value_147 = local_t2p_l1255_7c2e749da2_7
            value_148 = _Cell(value_147)
            value_149 = _Vector([value_144, value_146, value_148], 3)
            local_t2p_l1276_43936b19d9_149 = _Cell(value_149)
            value_151 = local_t2p_l1276_43936b19d9_149
            value_152 = value_151
            value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_130, value_131, value_152, "config", True, True)
            raise _Return(value_153)
        else:
            pass
        value_154 = local_t2p_l1261_b8de300dd3_19
        value_155 = state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664
        value_155 = value_155._value if not value_155._state else value_155.get()
        value_156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_155, "toThenable", True)
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_158 = local_t2p_l1256_db7b8302ba_9
        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_159, "serialize", True)
        value_161 = _Cell(value_160)
        value_162 = _Vector([value_161], 1)
        local_t2p_l1277_94638e1996_162 = _Cell(value_162)
        value_164 = local_t2p_l1277_94638e1996_162
        value_165 = value_164
        value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_156, value_157, value_165, "toThenable", True, True)
        value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_166, True)
        value_168 = local_t2p_l1262_54f2257155_21
        value_169 = local_t2p_l1254_322aa9bc6c_6
        value_170 = _Cell(value_169)
        value_171 = local_t2p_l1256_db7b8302ba_9
        value_172 = _Cell(value_171)
        value_173 = local_t2p_l1260_54ede439a7_17
        value_174 = _Cell(value_173)
        value_175 = local_t2p_l1261_b8de300dd3_19
        value_176 = _Cell(value_175)
        def value_177(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_178 = capture0._value if not capture0._state else capture0.get()
                value_179 = _storage._copy_e18b50ad06c684(value_178, True)
                value_180 = _Cell(value_179)
                value_181 = capture1._value if not capture1._state else capture1.get()
                value_182 = _Cell(value_181)
                value_183 = capture2._value if not capture2._state else capture2.get()
                value_184 = _Cell(value_183)
                value_185 = capture3._value if not capture3._state else capture3.get()
                value_186 = _Cell(value_185)
                return value_177(value_180, value_182, value_184, value_186)
            return _Function(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f, invoke, clone, state._function_code(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f), (state, capture0, capture1, capture2, capture3,))
        value_187 = value_177(value_170, value_172, value_174, value_176)
        value_188 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "setItem", 0.0, "", False, True, value_187, True)
        value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_168, value_188, True)
        value_190 = local_t2p_l1263_ded13b6c2a_23
        value_191 = local_t2p_l1255_7c2e749da2_7
        value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_191, "setState", True)
        value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_190, value_192, True)
        value_194 = local_t2p_l1255_7c2e749da2_7
        local_t2p_l1278_68996767a6_194 = value_194
        value_196 = "setState"
        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
        local_t2p_l1279_3218deda96_197 = value_197
        value_199 = local_t2p_l1262_54f2257155_21
        value_200 = _Cell(value_199)
        value_201 = local_t2p_l1263_ded13b6c2a_23
        value_202 = _Cell(value_201)
        def value_203(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_7495217276(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_204 = capture0._value if not capture0._state else capture0.get()
                value_205 = _Cell(value_204)
                value_206 = capture1._value if not capture1._state else capture1.get()
                value_207 = _Cell(value_206)
                return value_203(value_205, value_207)
            return _Function(unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_7495217276, invoke, clone, state._function_code(unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_7495217276), (state, capture0, capture1,))
        value_208 = value_203(value_200, value_202)
        value_209 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_208, True)
        local_t2p_l1280_d765974cf1_209 = value_209
        value_211 = local_t2p_l1278_68996767a6_194
        value_212 = local_t2p_l1279_3218deda96_197
        value_213 = local_t2p_l1280_d765974cf1_209
        value_214 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_211, value_212, value_213, True, True)
        value_215 = local_t2p_l1280_d765974cf1_209
        value_216 = value_215
        value_217 = value_216
        value_218 = local_t2p_l1264_205ab2dc4c_25
        value_219 = local_t2p_l1248_b638bb0326_0
        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_221 = local_t2p_l1253_e44fae6421_5
        value_222 = _Cell(value_221)
        value_223 = local_t2p_l1262_54f2257155_21
        value_224 = _Cell(value_223)
        def value_225(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_c9ccfe9f72(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_226 = capture0._value if not capture0._state else capture0.get()
                value_227 = _storage._copy_e18b50ad06c684(value_226, True)
                value_228 = _Cell(value_227)
                value_229 = capture1._value if not capture1._state else capture1.get()
                value_230 = _Cell(value_229)
                return value_225(value_228, value_230)
            return _Function(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_c9ccfe9f72, invoke, clone, state._function_code(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_c9ccfe9f72), (state, capture0, capture1,))
        value_231 = value_225(value_222, value_224)
        value_232 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_231, True)
        value_233 = _Cell(value_232)
        value_234 = local_t2p_l1254_322aa9bc6c_6
        value_235 = _Cell(value_234)
        value_236 = local_t2p_l1255_7c2e749da2_7
        value_237 = _Cell(value_236)
        value_238 = _Vector([value_233, value_235, value_237], 3)
        local_t2p_l1281_1d37910f04_238 = _Cell(value_238)
        value_240 = local_t2p_l1281_1d37910f04_238
        value_241 = value_240
        value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_219, value_220, value_241, "config", True, True)
        value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_218, value_242, True)
        value_244 = local_t2p_l1265_ed8f8ec145_27
        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_246 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_244, value_245, True)
        value_247 = local_t2p_l1266_4b898b4f34_29
        value_248 = local_t2p_l1253_e44fae6421_5
        value_249 = _Cell(value_248)
        value_250 = local_t2p_l1254_322aa9bc6c_6
        value_251 = _Cell(value_250)
        value_252 = local_t2p_l1256_db7b8302ba_9
        value_253 = _Cell(value_252)
        value_254 = local_t2p_l1257_e4bec27cc2_11
        value_255 = _Cell(value_254)
        value_256 = local_t2p_l1258_ee2b8dadb8_13
        value_257 = _Cell(value_256)
        value_258 = local_t2p_l1259_a8d27df13c_15
        value_259 = _Cell(value_258)
        value_260 = local_t2p_l1260_54ede439a7_17
        value_261 = _Cell(value_260)
        value_262 = local_t2p_l1262_54f2257155_21
        value_263 = _Cell(value_262)
        value_264 = local_t2p_l1264_205ab2dc4c_25
        value_265 = _Cell(value_264)
        value_266 = local_t2p_l1265_ed8f8ec145_27
        value_267 = _Cell(value_266)
        def value_268(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9):
            def invoke(argument10, argument11, argument12, argument13):
                return unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, _Cell(argument10), _Cell(argument11), _Cell(argument12), _Cell(argument13))
            def clone():
                value_269 = capture0._value if not capture0._state else capture0.get()
                value_270 = _storage._copy_e18b50ad06c684(value_269, True)
                value_271 = _Cell(value_270)
                value_272 = capture1._value if not capture1._state else capture1.get()
                value_273 = _storage._copy_e18b50ad06c684(value_272, True)
                value_274 = _Cell(value_273)
                value_275 = capture2._value if not capture2._state else capture2.get()
                value_276 = _Cell(value_275)
                value_277 = capture3._value if not capture3._state else capture3.get()
                value_278 = _Cell(value_277)
                value_279 = capture4._value if not capture4._state else capture4.get()
                value_280 = _Cell(value_279)
                value_281 = capture5._value if not capture5._state else capture5.get()
                value_282 = _Cell(value_281)
                value_283 = capture6._value if not capture6._state else capture6.get()
                value_284 = _Cell(value_283)
                value_285 = capture7._value if not capture7._state else capture7.get()
                value_286 = _Cell(value_285)
                value_287 = capture8._value if not capture8._state else capture8.get()
                value_288 = _Cell(value_287)
                value_289 = capture9._value if not capture9._state else capture9.get()
                value_290 = _Cell(value_289)
                return value_268(value_271, value_274, value_276, value_278, value_280, value_282, value_284, value_286, value_288, value_290)
            return _Function(unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27, invoke, clone, state._function_code(unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9,))
        value_291 = value_268(value_249, value_251, value_253, value_255, value_257, value_259, value_261, value_263, value_265, value_267)
        value_292 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "hydrate", 0.0, "", False, True, value_291, True)
        value_293 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_247, value_292, True)
        value_294 = local_t2p_l1255_7c2e749da2_7
        local_t2p_l1282_a3c76ab328_294 = value_294
        value_296 = "persist"
        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
        local_t2p_l1283_c52587626a_297 = value_297
        value_299 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1284_8eb395771a_299 = value_299
        value_301 = local_t2p_l1284_8eb395771a_299
        value_302 = local_t2p_l1256_db7b8302ba_9
        value_303 = _Cell(value_302)
        value_304 = local_t2p_l1260_54ede439a7_17
        value_305 = _Cell(value_304)
        def value_306(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_b56146671f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_307 = capture0._value if not capture0._state else capture0.get()
                value_308 = _Cell(value_307)
                value_309 = capture1._value if not capture1._state else capture1.get()
                value_310 = _Cell(value_309)
                return value_306(value_308, value_310)
            return _Function(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_b56146671f, invoke, clone, state._function_code(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_b56146671f), (state, capture0, capture1,))
        value_311 = value_306(value_303, value_305)
        value_312 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "setOptions", 1.0, "", False, True, value_311, True)
        value_313 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_301, "setOptions", value_312, True)
        value_314 = local_t2p_l1284_8eb395771a_299
        value_315 = local_t2p_l1256_db7b8302ba_9
        value_316 = _Cell(value_315)
        value_317 = local_t2p_l1260_54ede439a7_17
        value_318 = _Cell(value_317)
        def value_319(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_320 = capture0._value if not capture0._state else capture0.get()
                value_321 = _Cell(value_320)
                value_322 = capture1._value if not capture1._state else capture1.get()
                value_323 = _Cell(value_322)
                return value_319(value_321, value_323)
            return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4), (state, capture0, capture1,))
        value_324 = value_319(value_316, value_318)
        value_325 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "clearStorage", 0.0, "", False, True, value_324, True)
        value_326 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_314, "clearStorage", value_325, True)
        value_327 = local_t2p_l1284_8eb395771a_299
        value_328 = local_t2p_l1256_db7b8302ba_9
        value_329 = _Cell(value_328)
        def value_330(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_331 = capture0._value if not capture0._state else capture0.get()
                value_332 = _Cell(value_331)
                return value_330(value_332)
            return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104), (state, capture0,))
        value_333 = value_330(value_329)
        value_334 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getOptions", 0.0, "", False, True, value_333, True)
        value_335 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_327, "getOptions", value_334, True)
        value_336 = local_t2p_l1284_8eb395771a_299
        value_337 = local_t2p_l1266_4b898b4f34_29
        value_338 = _Cell(value_337)
        def value_339(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_c92183240b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_340 = capture0._value if not capture0._state else capture0.get()
                value_341 = _Cell(value_340)
                return value_339(value_341)
            return _Function(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_c92183240b, invoke, clone, state._function_code(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_c92183240b), (state, capture0,))
        value_342 = value_339(value_338)
        value_343 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "rehydrate", 0.0, "", False, True, value_342, True)
        value_344 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_336, "rehydrate", value_343, True)
        value_345 = local_t2p_l1284_8eb395771a_299
        value_346 = local_t2p_l1257_e4bec27cc2_11
        value_347 = _Cell(value_346)
        def value_348(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_349 = capture0._value if not capture0._state else capture0.get()
                value_350 = _Cell(value_349)
                return value_348(value_350)
            return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113), (state, capture0,))
        value_351 = value_348(value_347)
        value_352 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "hasHydrated", 0.0, "", False, True, value_351, True)
        value_353 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_345, "hasHydrated", value_352, True)
        value_354 = local_t2p_l1284_8eb395771a_299
        value_355 = local_t2p_l1258_ee2b8dadb8_13
        value_356 = _Cell(value_355)
        def value_357(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_235709b462(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_358 = capture0._value if not capture0._state else capture0.get()
                value_359 = _Cell(value_358)
                return value_357(value_359)
            return _Function(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_235709b462, invoke, clone, state._function_code(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_235709b462), (state, capture0,))
        value_360 = value_357(value_356)
        value_361 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "onHydrate", 1.0, "", False, True, value_360, True)
        value_362 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_354, "onHydrate", value_361, True)
        value_363 = local_t2p_l1284_8eb395771a_299
        value_364 = local_t2p_l1259_a8d27df13c_15
        value_365 = _Cell(value_364)
        def value_366(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_367 = capture0._value if not capture0._state else capture0.get()
                value_368 = _Cell(value_367)
                return value_366(value_368)
            return _Function(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0, invoke, clone, state._function_code(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0), (state, capture0,))
        value_369 = value_366(value_365)
        value_370 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "onFinishHydration", 1.0, "", False, True, value_369, True)
        value_371 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_363, "onFinishHydration", value_370, True)
        value_372 = local_t2p_l1284_8eb395771a_299
        value_373 = value_372
        local_t2p_l1285_349f76df3f_373 = value_373
        value_375 = local_t2p_l1282_a3c76ab328_294
        value_376 = local_t2p_l1283_c52587626a_297
        value_377 = local_t2p_l1285_349f76df3f_373
        value_378 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_375, value_376, value_377, True, True)
        value_379 = local_t2p_l1285_349f76df3f_373
        value_380 = value_379
        value_381 = value_380
        value_382 = local_t2p_l1266_4b898b4f34_29
        value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382, True)
        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_385 = _Vector([], 0)
        local_t2p_l1286_6858a65314_385 = _Cell(value_385)
        value_387 = local_t2p_l1286_6858a65314_385
        value_388 = value_387
        value_389 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_383, value_384, value_388, "hydrate", True, True)
        value_390 = local_t2p_l1265_ed8f8ec145_27
        value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_390, True)
        local_t2p_l1287_6c91ae2312_391 = value_391
        value_393 = local_t2p_l1287_6c91ae2312_391
        value_394 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_393, True)
        if value_394:
            value_396 = local_t2p_l1287_6c91ae2312_391
            value_395 = value_396
        else:
            value_397 = local_t2p_l1264_205ab2dc4c_25
            value_398 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_397, True)
            value_395 = value_398
        value_399 = value_395
        raise _Return(value_399)
        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_400)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190 = False
def fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190(state, local_t2p_l1428_22cf8ad1d7_0, local_t2p_l1429_2adeb15a29_1, local_t2p_l1430_1111e09a5c_2, local_t2p_l1431_9c67c33386_3, local_t2p_l1432_f66f0d12da_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190"
    if not _by_value:
        local_t2p_l1428_22cf8ad1d7_0 = local_t2p_l1428_22cf8ad1d7_0._value if not local_t2p_l1428_22cf8ad1d7_0._state else local_t2p_l1428_22cf8ad1d7_0.get()
        local_t2p_l1432_f66f0d12da_4 = local_t2p_l1432_f66f0d12da_4._value if not local_t2p_l1432_f66f0d12da_4._state else local_t2p_l1432_f66f0d12da_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190 = True
    try:
        value_6 = local_t2p_l1432_f66f0d12da_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l1432_f66f0d12da_4
            value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "version", True)
            value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_9, True)
            value_11 = value_10
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
            value_13 = "number"
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_14, True)
            value_16 = value_15
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
            local_t2p_l1433_0edc1c16a8_17 = value_17
            value_19 = local_t2p_l1433_0edc1c16a8_17
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
            if value_20:
                value_22 = local_t2p_l1432_f66f0d12da_4
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "version", True)
                value_24 = local_t2p_l1428_22cf8ad1d7_0
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "version", True)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_23, value_26, True)
                value_28 = not (value_27)
                value_29 = value_28
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                value_21 = value_30
            else:
                value_31 = local_t2p_l1433_0edc1c16a8_17
                value_21 = value_31
            value_32 = value_21
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
            if value_33:
                value_34 = local_t2p_l1428_22cf8ad1d7_0
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "migrate", True)
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
                if value_37:
                    value_38 = True
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                    value_40 = _Cell(value_39)
                    value_41 = local_t2p_l1428_22cf8ad1d7_0
                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
                    local_t2p_l1434_1598aff987_42 = value_42
                    value_44 = local_t2p_l1434_1598aff987_42
                    value_45 = "migrate"
                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                    value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_44, value_46, True)
                    local_t2p_l1435_bc94475ec9_47 = value_47
                    value_49 = local_t2p_l1434_1598aff987_42
                    value_50 = local_t2p_l1435_bc94475ec9_47
                    value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_49, value_50, True)
                    local_t2p_l1436_130cf73c22_51 = value_51
                    value_53 = local_t2p_l1436_130cf73c22_51
                    value_54 = local_t2p_l1434_1598aff987_42
                    value_55 = local_t2p_l1435_bc94475ec9_47
                    value_56 = local_t2p_l1432_f66f0d12da_4
                    value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "state", True)
                    value_58 = _Cell(value_57)
                    value_59 = local_t2p_l1432_f66f0d12da_4
                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "version", True)
                    value_61 = _Cell(value_60)
                    value_62 = _Vector([value_58, value_61], 2)
                    local_t2p_l1437_9a268fad33_62 = _Cell(value_62)
                    value_64 = local_t2p_l1437_9a268fad33_62
                    value_65 = value_64
                    value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_53, value_54, value_55, value_65, True)
                    value_67 = value_66
                    value_68 = _Cell(value_67)
                    value_69 = _Vector([value_40, value_68], 2)
                    local_t2p_l1438_abc0c0ef06_69 = _Cell(value_69)
                    value_71 = local_t2p_l1438_abc0c0ef06_69
                    value_72 = value_71
                    value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_72, True)
                    return value_73
                else:
                    pass
                value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
                local_t2p_l1439_1cd52adf1f_74 = value_74
                value_76 = local_t2p_l1439_1cd52adf1f_74
                value_77 = "error"
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_76, value_78, True)
                local_t2p_l1440_c582685831_79 = value_79
                value_81 = local_t2p_l1439_1cd52adf1f_74
                value_82 = local_t2p_l1440_c582685831_79
                value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_82, True)
                local_t2p_l1441_1104785d51_83 = value_83
                value_85 = local_t2p_l1441_1104785d51_83
                value_86 = local_t2p_l1439_1cd52adf1f_74
                value_87 = local_t2p_l1440_c582685831_79
                value_88 = "State loaded from storage couldn't be migrated since no migrate function was provided"
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                value_90 = _Cell(value_89)
                value_91 = _Vector([value_90], 1)
                local_t2p_l1442_929abd217e_91 = _Cell(value_91)
                value_93 = local_t2p_l1442_929abd217e_91
                value_94 = value_93
                value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_85, value_86, value_87, value_94, True)
                value_96 = value_95
            else:
                value_97 = False
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                value_99 = _Cell(value_98)
                value_100 = local_t2p_l1432_f66f0d12da_4
                value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_100, "state", True)
                value_102 = _Cell(value_101)
                value_103 = _Vector([value_99, value_102], 2)
                local_t2p_l1443_15e02f24ea_103 = _Cell(value_103)
                value_105 = local_t2p_l1443_15e02f24ea_103
                value_106 = value_105
                value_107 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_106, True)
                return value_107
        else:
            pass
        value_108 = False
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
        value_110 = _Cell(value_109)
        value_111 = 0.0
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_111,))
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_114 = value_113
        value_115 = _Cell(value_114)
        value_116 = _Vector([value_110, value_115], 2)
        local_t2p_l1444_54e75e0d24_116 = _Cell(value_116)
        value_118 = local_t2p_l1444_54e75e0d24_116
        value_119 = value_118
        value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_119, True)
        return value_120
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_121
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920 = False
def fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920(state, local_t2p_l1782_c3dc9bbc4e_0, local_t2p_l1783_c846255eaf_1, local_t2p_l1784_efa9f9f464_2, local_t2p_l1785_f7aec42a27_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920"
    if not _by_value:
        local_t2p_l1782_c3dc9bbc4e_0 = local_t2p_l1782_c3dc9bbc4e_0._value if not local_t2p_l1782_c3dc9bbc4e_0._state else local_t2p_l1782_c3dc9bbc4e_0.get()
        local_t2p_l1783_c846255eaf_1 = local_t2p_l1783_c846255eaf_1._value if not local_t2p_l1783_c846255eaf_1._state else local_t2p_l1783_c846255eaf_1.get()
        local_t2p_l1785_f7aec42a27_3 = local_t2p_l1785_f7aec42a27_3._value if not local_t2p_l1785_f7aec42a27_3._state else local_t2p_l1785_f7aec42a27_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920, unit_176a4f69985d, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920 = True
    try:
        value_5 = local_t2p_l1785_f7aec42a27_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1782_c3dc9bbc4e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1783_c846255eaf_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1785_f7aec42a27_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1785_f7aec42a27_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_902dea70b4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755 = False
def fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755, unit_cd8f1bf3f4c0
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755:
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_8e4e690c31
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58 = False
def fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "subscribeWithSelector", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
