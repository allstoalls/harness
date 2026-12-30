# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_3e693a2587 = False
def fn____npm_cache_packages_087394cbb9aede56c3_3e693a2587(state) -> None:
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_3e693a2587"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_3e693a2587, unit_a28d0c353178, unit_ac2a4879f67a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_3e693a2587:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_3e693a2587 = True
    try:
        value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_bb1289fe47
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_087394cbb9aede56c3_04d2adca71(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_04d2adca71, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_04d2adca71), (state, ))
        value_3 = value_2()
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "createStoreImpl", 1.0, "", False, True, value_3, True)
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_4, True)
        value_6 = state.global____npm_cache_packages_087394cbb9aede56c3_3f128e60b3
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_087394cbb9aede56c3_16bdf13536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_16bdf13536, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_16bdf13536), (state, ))
        value_8 = value_7()
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "createStore", 1.0, "", False, True, value_8, True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_9, True)
        value_11 = state.global____npm_cache_packages_087394cbb9aede56c3_da22df2836
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_087394cbb9aede56c3_aca7a443b8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_12()
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_aca7a443b8, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_aca7a443b8), (state, ))
        value_13 = value_12()
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "vanilla", 1.0, "", False, True, value_13, True)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_11, value_14, True)
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_4de0bbcb0d(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_4de0bbcb0d"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l1_135d58562b_1 = _Cell(value_1)
        value_3 = local_t2p_l1_135d58562b_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_875e1d12a3 = False
def fn____npm_cache_packages_087394cbb9aede56c3_875e1d12a3(state) -> None:
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_875e1d12a3"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_875e1d12a3, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_875e1d12a3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_875e1d12a3 = True
    try:
        value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_90cff04a32 = False
def fn____npm_cache_packages_087394cbb9aede56c3_90cff04a32(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_90cff04a32"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_90cff04a32, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_90cff04a32:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_90cff04a32 = True
    try:
        value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_087394cbb9aede56c3_e0e1634bfc(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_e0e1634bfc, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_e0e1634bfc), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "createStore", value_1, "createStore_1266", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn____npm_cache_packages_087394cbb9aede56c3_230d6d1fbd(state)
            def clone():
                return value_7()
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_230d6d1fbd, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_230d6d1fbd), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "default", value_6, "vanilla_1363", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_10], 2)
        local_t2p_l2_2f5406a576_11 = _Cell(value_11)
        value_13 = local_t2p_l2_2f5406a576_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_5cfeb643d9(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_5cfeb643d9"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_71c2a55df8 = False
def fn____npm_cache_packages_087394cbb9aede56c3_71c2a55df8(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_71c2a55df8"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
        local_t2p_l9_48b1474cb7_5 = local_t2p_l9_48b1474cb7_5._value if not local_t2p_l9_48b1474cb7_5._state else local_t2p_l9_48b1474cb7_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_71c2a55df8, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_71c2a55df8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_71c2a55df8 = True
    try:
        value_7 = local_t2p_l9_48b1474cb7_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l4_683efe3e44_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l5_b0cb50bf84_1
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_11, value_14], 2)
        local_t2p_l10_bfb1783f2d_15 = _Cell(value_15)
        value_17 = local_t2p_l10_bfb1783f2d_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_18, "listener", True, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_482fc9f4fa = False
def fn____npm_cache_packages_087394cbb9aede56c3_482fc9f4fa(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4, local_t2p_l16_0ee134e0ea_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_482fc9f4fa"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
        local_t2p_l13_7c5e0b83ce_2 = local_t2p_l13_7c5e0b83ce_2._value if not local_t2p_l13_7c5e0b83ce_2._state else local_t2p_l13_7c5e0b83ce_2.get()
        local_t2p_l14_1e0578a88a_3 = local_t2p_l14_1e0578a88a_3._value if not local_t2p_l14_1e0578a88a_3._state else local_t2p_l14_1e0578a88a_3.get()
        local_t2p_l16_0ee134e0ea_5 = local_t2p_l16_0ee134e0ea_5._value if not local_t2p_l16_0ee134e0ea_5._state else local_t2p_l16_0ee134e0ea_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_482fc9f4fa, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_482fc9f4fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_482fc9f4fa = True
    try:
        value_7 = local_t2p_l11_3de17e38ad_0
        value_8 = local_t2p_l12_ce5cecb714_1
        value_9 = local_t2p_l16_0ee134e0ea_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l13_7c5e0b83ce_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l14_1e0578a88a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l16_0ee134e0ea_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn____npm_cache_packages_087394cbb9aede56c3_71c2a55df8(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_83fc67f759 = False
def fn____npm_cache_packages_087394cbb9aede56c3_83fc67f759(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, local_t2p_l21_5df930dc86_4, local_t2p_l22_ac72df1520_5, local_t2p_l23_70c7383ef8_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_83fc67f759"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
        local_t2p_l18_8601e4b9fd_1 = local_t2p_l18_8601e4b9fd_1._value if not local_t2p_l18_8601e4b9fd_1._state else local_t2p_l18_8601e4b9fd_1.get()
        local_t2p_l22_ac72df1520_5 = local_t2p_l22_ac72df1520_5._value if not local_t2p_l22_ac72df1520_5._state else local_t2p_l22_ac72df1520_5.get()
        local_t2p_l23_70c7383ef8_6 = local_t2p_l23_70c7383ef8_6._value if not local_t2p_l23_70c7383ef8_6._state else local_t2p_l23_70c7383ef8_6.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_83fc67f759, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_83fc67f759:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_83fc67f759 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "nextState", False, True)
        local_t2p_l24_80c640f929_8 = value_8
        value_10 = local_t2p_l24_80c640f929_8
        value_11 = local_t2p_l22_ac72df1520_5
        value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = "function"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_14, value_16, True)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_22 = local_t2p_l22_ac72df1520_5
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = local_t2p_l17_abcbcd630c_0
            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
            value_26 = _Cell(value_25)
            value_27 = _Vector([value_26], 1)
            local_t2p_l25_e68f9c066f_27 = _Cell(value_27)
            value_29 = local_t2p_l25_e68f9c066f_27
            value_30 = value_29
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_30, "partial", True, True)
            value_21 = value_31
        else:
            value_32 = local_t2p_l22_ac72df1520_5
            value_21 = value_32
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_21, True)
        value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l26_3953cfda15_34 = value_34
        value_36 = local_t2p_l26_3953cfda15_34
        value_37 = "is"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l27_bbe1d21ecf_39 = value_39
        value_41 = local_t2p_l26_3953cfda15_34
        value_42 = local_t2p_l27_bbe1d21ecf_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l28_fa5f01525c_43 = value_43
        value_45 = local_t2p_l28_fa5f01525c_43
        value_46 = local_t2p_l26_3953cfda15_34
        value_47 = local_t2p_l27_bbe1d21ecf_39
        value_48 = local_t2p_l24_80c640f929_8
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l17_abcbcd630c_0
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_50, value_53], 2)
        local_t2p_l29_4c5d1997b2_54 = _Cell(value_54)
        value_56 = local_t2p_l29_4c5d1997b2_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_57, True)
        value_59 = value_58
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        value_61 = not (value_60)
        value_62 = value_61
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "previousState", False, True)
            local_t2p_l30_f4b3324412_65 = value_65
            value_67 = local_t2p_l30_f4b3324412_65
            value_68 = local_t2p_l17_abcbcd630c_0
            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
            value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_69, True)
            value_71 = local_t2p_l23_70c7383ef8_6
            value_72 = _Cell(value_71)
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_74 = _Cell(value_73)
            value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_72, value_74)
            value_76 = not (value_75)
            value_77 = value_76
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_78, True)
            if value_79:
                value_81 = local_t2p_l23_70c7383ef8_6
                value_80 = value_81
            else:
                value_82 = local_t2p_l24_80c640f929_8
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
                value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_83, True)
                value_85 = value_84
                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                value_87 = "object"
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_86, value_88, True)
                value_90 = not (value_89)
                value_91 = value_90
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                local_t2p_l31_c45a39a612_92 = value_92
                value_94 = local_t2p_l31_c45a39a612_92
                value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_94, True)
                if value_95:
                    value_97 = local_t2p_l31_c45a39a612_92
                    value_96 = value_97
                else:
                    value_98 = local_t2p_l24_80c640f929_8
                    value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
                    value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_99, value_100, True)
                    value_102 = value_101
                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                    value_96 = value_103
                value_104 = value_96
                value_80 = value_104
            value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_80, True)
            if value_105:
                value_107 = local_t2p_l24_80c640f929_8
                value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
                value_106 = value_108
            else:
                value_109 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l32_adacdc6612_109 = value_109
                value_111 = local_t2p_l32_adacdc6612_109
                value_112 = "assign"
                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_111, value_113, True)
                local_t2p_l33_2273933e52_114 = value_114
                value_116 = local_t2p_l32_adacdc6612_109
                value_117 = local_t2p_l33_2273933e52_114
                value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_116, value_117, True)
                local_t2p_l34_ff37ecc8ca_118 = value_118
                value_120 = local_t2p_l34_ff37ecc8ca_118
                value_121 = local_t2p_l32_adacdc6612_109
                value_122 = local_t2p_l33_2273933e52_114
                value_123 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l35_b2aa569bbd_123 = value_123
                value_125 = local_t2p_l35_b2aa569bbd_123
                value_126 = value_125
                value_127 = _Cell(value_126)
                value_128 = local_t2p_l17_abcbcd630c_0
                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128, True)
                value_130 = _Cell(value_129)
                value_131 = local_t2p_l24_80c640f929_8
                value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
                value_133 = _Cell(value_132)
                value_134 = _Vector([value_127, value_130, value_133], 3)
                local_t2p_l36_817f2a98e4_134 = _Cell(value_134)
                value_136 = local_t2p_l36_817f2a98e4_134
                value_137 = value_136
                value_138 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_120, value_121, value_122, value_137, True)
                value_139 = value_138
                value_106 = value_139
            local_t2p_l37_91a9f6584d_139 = value_106
            value_141 = local_t2p_l17_abcbcd630c_0
            value_142 = local_t2p_l37_91a9f6584d_139
            value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_141, value_142, True)
            value_144 = local_t2p_l37_91a9f6584d_139
            value_145 = value_144
            value_146 = value_145
            value_147 = local_t2p_l18_8601e4b9fd_1
            value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147, True)
            local_t2p_l38_1ba6fabe56_148 = value_148
            value_150 = local_t2p_l38_1ba6fabe56_148
            value_151 = "forEach"
            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
            value_153 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_150, value_152, True)
            local_t2p_l39_f5e4bdac94_153 = value_153
            value_155 = local_t2p_l38_1ba6fabe56_148
            value_156 = local_t2p_l39_f5e4bdac94_153
            value_157 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_155, value_156, True)
            local_t2p_l40_8779ef86a9_157 = value_157
            value_159 = local_t2p_l40_8779ef86a9_157
            value_160 = local_t2p_l38_1ba6fabe56_148
            value_161 = local_t2p_l39_f5e4bdac94_153
            value_162 = local_t2p_l17_abcbcd630c_0
            value_163 = _Cell(value_162)
            value_164 = local_t2p_l30_f4b3324412_65
            value_165 = _Cell(value_164)
            def value_166(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return fn____npm_cache_packages_087394cbb9aede56c3_482fc9f4fa(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_167 = capture0._value if not capture0._state else capture0.get()
                    value_168 = _Cell(value_167)
                    value_169 = capture1._value if not capture1._state else capture1.get()
                    value_170 = _Cell(value_169)
                    return value_166(value_168, value_170)
                return _Function(fn____npm_cache_packages_087394cbb9aede56c3_482fc9f4fa, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_482fc9f4fa), (state, capture0, capture1,))
            value_171 = value_166(value_163, value_165)
            value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_171, True)
            value_173 = _Cell(value_172)
            value_174 = _Vector([value_173], 1)
            local_t2p_l41_2e65edf862_174 = _Cell(value_174)
            value_176 = local_t2p_l41_2e65edf862_174
            value_177 = value_176
            value_178 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_159, value_160, value_161, value_177, True)
            value_179 = value_178
        else:
            pass
        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_180
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_c5d7ebe2c0 = False
def fn____npm_cache_packages_087394cbb9aede56c3_c5d7ebe2c0(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4, local_t2p_l47_e24738c294_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_c5d7ebe2c0"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
        local_t2p_l43_afdf41e8b9_1 = local_t2p_l43_afdf41e8b9_1._value if not local_t2p_l43_afdf41e8b9_1._state else local_t2p_l43_afdf41e8b9_1.get()
        local_t2p_l44_98e87f3811_2 = local_t2p_l44_98e87f3811_2._value if not local_t2p_l44_98e87f3811_2._state else local_t2p_l44_98e87f3811_2.get()
        local_t2p_l45_43479e4ff3_3 = local_t2p_l45_43479e4ff3_3._value if not local_t2p_l45_43479e4ff3_3._state else local_t2p_l45_43479e4ff3_3.get()
        local_t2p_l47_e24738c294_5 = local_t2p_l47_e24738c294_5._value if not local_t2p_l47_e24738c294_5._state else local_t2p_l47_e24738c294_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_c5d7ebe2c0, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_c5d7ebe2c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_c5d7ebe2c0 = True
    try:
        value_7 = local_t2p_l42_cf6373f4d7_0
        value_8 = local_t2p_l43_afdf41e8b9_1
        value_9 = local_t2p_l47_e24738c294_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l44_98e87f3811_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l45_43479e4ff3_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l47_e24738c294_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l47_e24738c294_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = fn____npm_cache_packages_087394cbb9aede56c3_83fc67f759(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_002cc46dd1 = False
def fn____npm_cache_packages_087394cbb9aede56c3_002cc46dd1(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, local_t2p_l51_495981ac44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_002cc46dd1"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_002cc46dd1, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_002cc46dd1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_002cc46dd1 = True
    try:
        value_5 = local_t2p_l48_6e13c3f6c3_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_944fd5562e(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, local_t2p_l56_3eec12e389_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_944fd5562e"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l54_0591951947_2 = local_t2p_l54_0591951947_2._value if not local_t2p_l54_0591951947_2._state else local_t2p_l54_0591951947_2.get()
        local_t2p_l56_3eec12e389_4 = local_t2p_l56_3eec12e389_4._value if not local_t2p_l56_3eec12e389_4._state else local_t2p_l56_3eec12e389_4.get()
    try:
        value_6 = local_t2p_l52_4223434bf1_0
        value_7 = local_t2p_l56_3eec12e389_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l53_5fc9cb59f5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l54_0591951947_2
        value_12 = _Cell(value_11)
        value_13 = fn____npm_cache_packages_087394cbb9aede56c3_002cc46dd1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e352640a9b = False
def fn____npm_cache_packages_087394cbb9aede56c3_e352640a9b(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e352640a9b"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e352640a9b, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e352640a9b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e352640a9b = True
    try:
        value_5 = local_t2p_l57_b6d032597d_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_7003714a4e(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, local_t2p_l65_f9c133897b_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_7003714a4e"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
        local_t2p_l63_db453540ac_2 = local_t2p_l63_db453540ac_2._value if not local_t2p_l63_db453540ac_2._state else local_t2p_l63_db453540ac_2.get()
        local_t2p_l65_f9c133897b_4 = local_t2p_l65_f9c133897b_4._value if not local_t2p_l65_f9c133897b_4._state else local_t2p_l65_f9c133897b_4.get()
    try:
        value_6 = local_t2p_l61_2f58a2b6a6_0
        value_7 = local_t2p_l65_f9c133897b_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l62_b3013a9588_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l63_db453540ac_2
        value_12 = _Cell(value_11)
        value_13 = fn____npm_cache_packages_087394cbb9aede56c3_e352640a9b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0aac52923a = False
def fn____npm_cache_packages_087394cbb9aede56c3_0aac52923a(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l70_df915044d4_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0aac52923a"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
        local_t2p_l67_c324e1f797_1 = local_t2p_l67_c324e1f797_1._value if not local_t2p_l67_c324e1f797_1._state else local_t2p_l67_c324e1f797_1.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0aac52923a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0aac52923a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0aac52923a = True
    try:
        value_6 = local_t2p_l66_5e235f308e_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l71_410ee583b3_7 = value_7
        value_9 = local_t2p_l71_410ee583b3_7
        value_10 = "delete"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l72_8a8b358134_12 = value_12
        value_14 = local_t2p_l71_410ee583b3_7
        value_15 = local_t2p_l72_8a8b358134_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l73_0c46b7f83c_16 = value_16
        value_18 = local_t2p_l73_0c46b7f83c_16
        value_19 = local_t2p_l71_410ee583b3_7
        value_20 = local_t2p_l72_8a8b358134_12
        value_21 = local_t2p_l67_c324e1f797_1
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l74_dfd2936577_23 = _Cell(value_23)
        value_25 = local_t2p_l74_dfd2936577_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        return value_28
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_b3b5939f59(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, local_t2p_l80_57d75c6e32_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_b3b5939f59"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_0 = local_t2p_l75_8904cfc5f1_0._value if not local_t2p_l75_8904cfc5f1_0._state else local_t2p_l75_8904cfc5f1_0.get()
        local_t2p_l76_7abea40ec6_1 = local_t2p_l76_7abea40ec6_1._value if not local_t2p_l76_7abea40ec6_1._state else local_t2p_l76_7abea40ec6_1.get()
        local_t2p_l77_93acd82ba8_2 = local_t2p_l77_93acd82ba8_2._value if not local_t2p_l77_93acd82ba8_2._state else local_t2p_l77_93acd82ba8_2.get()
        local_t2p_l78_74f2c69a00_3 = local_t2p_l78_74f2c69a00_3._value if not local_t2p_l78_74f2c69a00_3._state else local_t2p_l78_74f2c69a00_3.get()
        local_t2p_l80_57d75c6e32_5 = local_t2p_l80_57d75c6e32_5._value if not local_t2p_l80_57d75c6e32_5._state else local_t2p_l80_57d75c6e32_5.get()
    try:
        value_7 = local_t2p_l75_8904cfc5f1_0
        value_8 = local_t2p_l76_7abea40ec6_1
        value_9 = local_t2p_l80_57d75c6e32_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l77_93acd82ba8_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l78_74f2c69a00_3
        value_14 = _Cell(value_13)
        value_15 = fn____npm_cache_packages_087394cbb9aede56c3_0aac52923a(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_de05be06a7 = False
def fn____npm_cache_packages_087394cbb9aede56c3_de05be06a7(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, local_t2p_l83_8862fa430a_2, local_t2p_l84_b80febd6a6_3, local_t2p_l85_d19e62c43f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_de05be06a7"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
        local_t2p_l85_d19e62c43f_4 = local_t2p_l85_d19e62c43f_4._value if not local_t2p_l85_d19e62c43f_4._state else local_t2p_l85_d19e62c43f_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_de05be06a7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_de05be06a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_de05be06a7 = True
    try:
        value_6 = local_t2p_l81_ac80d6242e_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l86_e42fdd540d_7 = value_7
        value_9 = local_t2p_l86_e42fdd540d_7
        value_10 = "add"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l87_b8501ed3b0_12 = value_12
        value_14 = local_t2p_l86_e42fdd540d_7
        value_15 = local_t2p_l87_b8501ed3b0_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l88_53a4f681e3_16 = value_16
        value_18 = local_t2p_l88_53a4f681e3_16
        value_19 = local_t2p_l86_e42fdd540d_7
        value_20 = local_t2p_l87_b8501ed3b0_12
        value_21 = local_t2p_l85_d19e62c43f_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l89_8ab40717a2_23 = _Cell(value_23)
        value_25 = local_t2p_l89_8ab40717a2_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = local_t2p_l81_ac80d6242e_0
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l85_d19e62c43f_4
        value_32 = _Cell(value_31)
        def value_33(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn____npm_cache_packages_087394cbb9aede56c3_b3b5939f59(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                value_36 = capture1._value if not capture1._state else capture1.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                return value_33(value_35, value_38)
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_b3b5939f59, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_b3b5939f59), (state, capture0, capture1,))
        value_39 = value_33(value_30, value_32)
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_39, True)
        return value_40
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e561029274 = False
def fn____npm_cache_packages_087394cbb9aede56c3_e561029274(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2, local_t2p_l93_bae8f70828_3, local_t2p_l94_457d2acd90_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e561029274"
    if not _by_value:
        local_t2p_l90_7eadb0def4_0 = local_t2p_l90_7eadb0def4_0._value if not local_t2p_l90_7eadb0def4_0._state else local_t2p_l90_7eadb0def4_0.get()
        local_t2p_l91_73f9084c56_1 = local_t2p_l91_73f9084c56_1._value if not local_t2p_l91_73f9084c56_1._state else local_t2p_l91_73f9084c56_1.get()
        local_t2p_l92_887e886a3b_2 = local_t2p_l92_887e886a3b_2._value if not local_t2p_l92_887e886a3b_2._state else local_t2p_l92_887e886a3b_2.get()
        local_t2p_l94_457d2acd90_4 = local_t2p_l94_457d2acd90_4._value if not local_t2p_l94_457d2acd90_4._state else local_t2p_l94_457d2acd90_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e561029274, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e561029274:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e561029274 = True
    try:
        value_6 = local_t2p_l90_7eadb0def4_0
        value_7 = local_t2p_l94_457d2acd90_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l91_73f9084c56_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l92_887e886a3b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l94_457d2acd90_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn____npm_cache_packages_087394cbb9aede56c3_de05be06a7(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_ab98adaba6(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_ab98adaba6"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d845080bc6 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d845080bc6(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d845080bc6"
    if not _by_value:
        local_t2p_l95_83189293b8_0 = local_t2p_l95_83189293b8_0._value if not local_t2p_l95_83189293b8_0._state else local_t2p_l95_83189293b8_0.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d845080bc6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d8d0bbb06088
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d845080bc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d845080bc6 = True
    try:
        value_5 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_5, "node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/vanilla.mjs", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "env", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        if value_8:
            value_10 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
            value_10 = value_10._value if not value_10._state else value_10.get()
            value_11 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_10, "node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/vanilla.mjs", True)
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "env", True)
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "MODE", True)
            value_9 = value_13
        else:
            value_14 = 0.0
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_17 = value_16
            value_9 = value_17
        value_18 = "production"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_19, True)
        value_21 = not (value_20)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
            local_t2p_l99_92f082e013_25 = value_25
            value_27 = local_t2p_l99_92f082e013_25
            value_28 = "warn"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
            local_t2p_l100_b145b592de_30 = value_30
            value_32 = local_t2p_l99_92f082e013_25
            value_33 = local_t2p_l100_b145b592de_30
            value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
            local_t2p_l101_11840e347f_34 = value_34
            value_36 = local_t2p_l101_11840e347f_34
            value_37 = local_t2p_l99_92f082e013_25
            value_38 = local_t2p_l100_b145b592de_30
            value_39 = "[DEPRECATED] The `destroy` method will be unsupported in a future version. Instead use unsubscribe function returned by subscribe. Everything will be garbage-collected if store is garbage-collected."
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = _Cell(value_40)
            value_42 = _Vector([value_41], 1)
            local_t2p_l102_cfdbf1cea5_42 = _Cell(value_42)
            value_44 = local_t2p_l102_cfdbf1cea5_42
            value_45 = value_44
            value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_45, True)
            value_47 = value_46
        else:
            pass
        value_48 = local_t2p_l95_83189293b8_0
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
        local_t2p_l103_c6600a5705_49 = value_49
        value_51 = local_t2p_l103_c6600a5705_49
        value_52 = "clear"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
        local_t2p_l104_7e36effbcb_54 = value_54
        value_56 = local_t2p_l103_c6600a5705_49
        value_57 = local_t2p_l104_7e36effbcb_54
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
        local_t2p_l105_94afa48e74_58 = value_58
        value_60 = local_t2p_l105_94afa48e74_58
        value_61 = local_t2p_l103_c6600a5705_49
        value_62 = local_t2p_l104_7e36effbcb_54
        value_63 = _Vector([], 0)
        local_t2p_l106_ce297db04e_63 = _Cell(value_63)
        value_65 = local_t2p_l106_ce297db04e_63
        value_66 = value_65
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_66, True)
        value_68 = value_67
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_69
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_27f31876f2(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, local_t2p_l111_90fcc95819_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_27f31876f2"
    if not _by_value:
        local_t2p_l107_4e12ac27c8_0 = local_t2p_l107_4e12ac27c8_0._value if not local_t2p_l107_4e12ac27c8_0._state else local_t2p_l107_4e12ac27c8_0.get()
        local_t2p_l108_d9cd7b3475_1 = local_t2p_l108_d9cd7b3475_1._value if not local_t2p_l108_d9cd7b3475_1._state else local_t2p_l108_d9cd7b3475_1.get()
        local_t2p_l109_9cb708f1bd_2 = local_t2p_l109_9cb708f1bd_2._value if not local_t2p_l109_9cb708f1bd_2._state else local_t2p_l109_9cb708f1bd_2.get()
        local_t2p_l111_90fcc95819_4 = local_t2p_l111_90fcc95819_4._value if not local_t2p_l111_90fcc95819_4._state else local_t2p_l111_90fcc95819_4.get()
    try:
        value_6 = local_t2p_l107_4e12ac27c8_0
        value_7 = local_t2p_l111_90fcc95819_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l108_d9cd7b3475_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l109_9cb708f1bd_2
        value_12 = _Cell(value_11)
        value_13 = fn____npm_cache_packages_087394cbb9aede56c3_d845080bc6(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d1d9cb0985 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d1d9cb0985(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d1d9cb0985"
    if not _by_value:
        local_t2p_l115_7d3eede67d_3 = local_t2p_l115_7d3eede67d_3._value if not local_t2p_l115_7d3eede67d_3._state else local_t2p_l115_7d3eede67d_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d1d9cb0985, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d1d9cb0985:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d1d9cb0985 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", True, True)
        local_t2p_l116_1b5eaeac14_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "listeners", False, True)
        local_t2p_l117_eddef7ff3e_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "setState", False, True)
        local_t2p_l118_0f6ac37989_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getState", False, True)
        local_t2p_l119_ee62bc8e3f_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getInitialState", False, True)
        local_t2p_l120_83e9545801_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "subscribe", False, True)
        local_t2p_l121_e79894b9e9_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "destroy", False, True)
        local_t2p_l122_6062ad4e09_17 = value_17
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "api", False, True)
        local_t2p_l123_b768544202_19 = value_19
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "initialState", False, True)
        local_t2p_l124_90f030d837_21 = value_21
        value_23 = local_t2p_l116_1b5eaeac14_5
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_24, True)
        value_26 = local_t2p_l117_eddef7ff3e_7
        value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_28 = _Vector([], 0)
        local_t2p_l125_dfc203f750_28 = _Cell(value_28)
        value_30 = local_t2p_l125_dfc203f750_28
        value_31 = value_30
        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_27, value_31, True)
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_32, True)
        value_34 = local_t2p_l118_0f6ac37989_9
        value_35 = local_t2p_l116_1b5eaeac14_5
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l117_eddef7ff3e_7
        value_38 = _Cell(value_37)
        def value_39(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn____npm_cache_packages_087394cbb9aede56c3_c5d7ebe2c0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _Cell(value_40)
                value_42 = capture1._value if not capture1._state else capture1.get()
                value_43 = _Cell(value_42)
                return value_39(value_41, value_43)
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_c5d7ebe2c0, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_c5d7ebe2c0), (state, capture0, capture1,))
        value_44 = value_39(value_36, value_38)
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "setState", 2.0, "", False, True, value_44, True)
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_45, True)
        value_47 = local_t2p_l119_ee62bc8e3f_11
        value_48 = local_t2p_l116_1b5eaeac14_5
        value_49 = _Cell(value_48)
        def value_50(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_087394cbb9aede56c3_944fd5562e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_51 = capture0._value if not capture0._state else capture0.get()
                value_52 = _Cell(value_51)
                return value_50(value_52)
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_944fd5562e, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_944fd5562e), (state, capture0,))
        value_53 = value_50(value_49)
        value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getState", 0.0, "", False, True, value_53, True)
        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_54, True)
        value_56 = local_t2p_l120_83e9545801_13
        value_57 = local_t2p_l124_90f030d837_21
        value_58 = _Cell(value_57)
        def value_59(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_087394cbb9aede56c3_7003714a4e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_60 = capture0._value if not capture0._state else capture0.get()
                value_61 = _Cell(value_60)
                return value_59(value_61)
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_7003714a4e, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_7003714a4e), (state, capture0,))
        value_62 = value_59(value_58)
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getInitialState", 0.0, "", False, True, value_62, True)
        value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_63, True)
        value_65 = local_t2p_l121_e79894b9e9_15
        value_66 = local_t2p_l117_eddef7ff3e_7
        value_67 = _Cell(value_66)
        def value_68(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_087394cbb9aede56c3_e561029274(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_69 = capture0._value if not capture0._state else capture0.get()
                value_70 = _Cell(value_69)
                return value_68(value_70)
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_e561029274, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_e561029274), (state, capture0,))
        value_71 = value_68(value_67)
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "subscribe", 1.0, "", False, True, value_71, True)
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_72, True)
        value_74 = local_t2p_l122_6062ad4e09_17
        value_75 = local_t2p_l117_eddef7ff3e_7
        value_76 = _Cell(value_75)
        def value_77(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_087394cbb9aede56c3_27f31876f2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_78 = capture0._value if not capture0._state else capture0.get()
                value_79 = _Cell(value_78)
                return value_77(value_79)
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_27f31876f2, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_27f31876f2), (state, capture0,))
        value_80 = value_77(value_76)
        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "destroy", 0.0, "", False, True, value_80, True)
        value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_81, True)
        value_83 = local_t2p_l123_b768544202_19
        value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l126_a538c967b7_84 = value_84
        value_86 = local_t2p_l126_a538c967b7_84
        value_87 = local_t2p_l118_0f6ac37989_9
        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_86, "setState", value_88, True)
        value_90 = local_t2p_l126_a538c967b7_84
        value_91 = local_t2p_l119_ee62bc8e3f_11
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
        value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_90, "getState", value_92, True)
        value_94 = local_t2p_l126_a538c967b7_84
        value_95 = local_t2p_l120_83e9545801_13
        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95, True)
        value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_94, "getInitialState", value_96, True)
        value_98 = local_t2p_l126_a538c967b7_84
        value_99 = local_t2p_l121_e79894b9e9_15
        value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99, True)
        value_101 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_98, "subscribe", value_100, True)
        value_102 = local_t2p_l126_a538c967b7_84
        value_103 = local_t2p_l122_6062ad4e09_17
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_102, "destroy", value_104, True)
        value_106 = local_t2p_l126_a538c967b7_84
        value_107 = value_106
        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_83, value_107, True)
        value_109 = local_t2p_l124_90f030d837_21
        value_110 = local_t2p_l115_7d3eede67d_3
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_112 = local_t2p_l118_0f6ac37989_9
        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
        value_114 = _Cell(value_113)
        value_115 = local_t2p_l119_ee62bc8e3f_11
        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
        value_117 = _Cell(value_116)
        value_118 = local_t2p_l123_b768544202_19
        value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
        value_120 = _Cell(value_119)
        value_121 = _Vector([value_114, value_117, value_120], 3)
        local_t2p_l127_ca7e0756c7_121 = _Cell(value_121)
        value_123 = local_t2p_l127_ca7e0756c7_121
        value_124 = value_123
        value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_110, value_111, value_124, "createState", True, True)
        local_t2p_l128_3a025aedb1_125 = value_125
        value_127 = local_t2p_l116_1b5eaeac14_5
        value_128 = local_t2p_l128_3a025aedb1_125
        value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_127, value_128, True)
        value_130 = local_t2p_l128_3a025aedb1_125
        value_131 = value_130
        value_132 = value_131
        value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_132, True)
        value_134 = local_t2p_l123_b768544202_19
        value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134, True)
        return value_135
        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_136
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_04d2adca71 = False
def fn____npm_cache_packages_087394cbb9aede56c3_04d2adca71(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_04d2adca71"
    if not _by_value:
        local_t2p_l129_56603719a4_0 = local_t2p_l129_56603719a4_0._value if not local_t2p_l129_56603719a4_0._state else local_t2p_l129_56603719a4_0.get()
        local_t2p_l130_57da4bd172_1 = local_t2p_l130_57da4bd172_1._value if not local_t2p_l130_57da4bd172_1._state else local_t2p_l130_57da4bd172_1.get()
        local_t2p_l132_5f21fb8a24_3 = local_t2p_l132_5f21fb8a24_3._value if not local_t2p_l132_5f21fb8a24_3._state else local_t2p_l132_5f21fb8a24_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_04d2adca71, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_04d2adca71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_04d2adca71 = True
    try:
        value_5 = local_t2p_l132_5f21fb8a24_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l129_56603719a4_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l130_57da4bd172_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l132_5f21fb8a24_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_087394cbb9aede56c3_d1d9cb0985(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_7ec812f43e = False
def fn____npm_cache_packages_087394cbb9aede56c3_7ec812f43e(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, local_t2p_l135_096085a258_2, local_t2p_l136_ae846fa7aa_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_7ec812f43e"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_3 = local_t2p_l136_ae846fa7aa_3._value if not local_t2p_l136_ae846fa7aa_3._state else local_t2p_l136_ae846fa7aa_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_7ec812f43e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_7ec812f43e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_7ec812f43e = True
    try:
        value_5 = local_t2p_l136_ae846fa7aa_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_8 = state.global____npm_cache_packages_087394cbb9aede56c3_bb1289fe47
            value_8 = value_8._value if not value_8._state else value_8.get()
            value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "createStoreImpl", True)
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_11 = local_t2p_l136_ae846fa7aa_3
            value_12 = _Cell(value_11)
            value_13 = _Vector([value_12], 1)
            local_t2p_l137_81d478ef98_13 = _Cell(value_13)
            value_15 = local_t2p_l137_81d478ef98_13
            value_16 = value_15
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_16, "createStoreImpl", True, True)
            value_7 = value_17
        else:
            value_18 = state.global____npm_cache_packages_087394cbb9aede56c3_bb1289fe47
            value_18 = value_18._value if not value_18._state else value_18.get()
            value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_18, "createStoreImpl", True)
            value_7 = value_19
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_16bdf13536 = False
def fn____npm_cache_packages_087394cbb9aede56c3_16bdf13536(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_16bdf13536"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
        local_t2p_l139_5521bc3a57_1 = local_t2p_l139_5521bc3a57_1._value if not local_t2p_l139_5521bc3a57_1._state else local_t2p_l139_5521bc3a57_1.get()
        local_t2p_l141_870182163f_3 = local_t2p_l141_870182163f_3._value if not local_t2p_l141_870182163f_3._state else local_t2p_l141_870182163f_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_16bdf13536, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_16bdf13536:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_16bdf13536 = True
    try:
        value_5 = local_t2p_l141_870182163f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l138_ca7e7b6362_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l139_5521bc3a57_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l141_870182163f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_087394cbb9aede56c3_7ec812f43e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_7e8024f3ff = False
def fn____npm_cache_packages_087394cbb9aede56c3_7e8024f3ff(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_7e8024f3ff"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_3 = local_t2p_l145_0cd52f4c23_3._value if not local_t2p_l145_0cd52f4c23_3._state else local_t2p_l145_0cd52f4c23_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_7e8024f3ff, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_7e8024f3ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_7e8024f3ff = True
    try:
        value_5 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_5, "node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/vanilla.mjs", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "env", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        if value_8:
            value_10 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
            value_10 = value_10._value if not value_10._state else value_10.get()
            value_11 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_10, "node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/vanilla.mjs", True)
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "env", True)
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "MODE", True)
            value_9 = value_13
        else:
            value_14 = 0.0
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_17 = value_16
            value_9 = value_17
        value_18 = "production"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_19, True)
        value_21 = not (value_20)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
            local_t2p_l146_e0c98ecf34_25 = value_25
            value_27 = local_t2p_l146_e0c98ecf34_25
            value_28 = "warn"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
            local_t2p_l147_f90dc91665_30 = value_30
            value_32 = local_t2p_l146_e0c98ecf34_25
            value_33 = local_t2p_l147_f90dc91665_30
            value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
            local_t2p_l148_6d4368a803_34 = value_34
            value_36 = local_t2p_l148_6d4368a803_34
            value_37 = local_t2p_l146_e0c98ecf34_25
            value_38 = local_t2p_l147_f90dc91665_30
            value_39 = "[DEPRECATED] Default export is deprecated. Instead use import { createStore } from 'zustand/vanilla'."
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = _Cell(value_40)
            value_42 = _Vector([value_41], 1)
            local_t2p_l149_a3697c3e83_42 = _Cell(value_42)
            value_44 = local_t2p_l149_a3697c3e83_42
            value_45 = value_44
            value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_45, True)
            value_47 = value_46
        else:
            pass
        value_48 = state.global____npm_cache_packages_087394cbb9aede56c3_3f128e60b3
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_48, "createStore", True)
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_51 = local_t2p_l145_0cd52f4c23_3
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l150_e87f8ce08f_53 = _Cell(value_53)
        value_55 = local_t2p_l150_e87f8ce08f_53
        value_56 = value_55
        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_50, value_56, "createStore", True, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_aca7a443b8 = False
def fn____npm_cache_packages_087394cbb9aede56c3_aca7a443b8(state, local_t2p_l151_9fc4f6207a_0, local_t2p_l152_3241db987f_1, local_t2p_l153_32630c5be0_2, local_t2p_l154_d6377fcd0c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_aca7a443b8"
    if not _by_value:
        local_t2p_l151_9fc4f6207a_0 = local_t2p_l151_9fc4f6207a_0._value if not local_t2p_l151_9fc4f6207a_0._state else local_t2p_l151_9fc4f6207a_0.get()
        local_t2p_l152_3241db987f_1 = local_t2p_l152_3241db987f_1._value if not local_t2p_l152_3241db987f_1._state else local_t2p_l152_3241db987f_1.get()
        local_t2p_l154_d6377fcd0c_3 = local_t2p_l154_d6377fcd0c_3._value if not local_t2p_l154_d6377fcd0c_3._state else local_t2p_l154_d6377fcd0c_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_aca7a443b8, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_aca7a443b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_aca7a443b8 = True
    try:
        value_5 = local_t2p_l154_d6377fcd0c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l151_9fc4f6207a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l152_3241db987f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l154_d6377fcd0c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_087394cbb9aede56c3_7e8024f3ff(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_e0e1634bfc(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e0e1634bfc"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_3f128e60b3
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_087394cbb9aede56c3_230d6d1fbd(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_230d6d1fbd"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_da22df2836
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_087394cbb9aede56c3_fbcde7ca0d = False
def fn____npm_cache_packages_087394cbb9aede56c3_fbcde7ca0d(state) -> None:
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_fbcde7ca0d"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_fbcde7ca0d, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_fbcde7ca0d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_fbcde7ca0d = True
    try:
        value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_087394cbb9aede56c3_4de0bbcb0d(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_4de0bbcb0d, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_4de0bbcb0d), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_087394cbb9aede56c3_3e693a2587(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_3e693a2587, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_3e693a2587), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_087394cbb9aede56c3_90cff04a32(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_90cff04a32, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_90cff04a32), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_087394cbb9aede56c3_5cfeb643d9(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_5cfeb643d9, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_5cfeb643d9), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_8788ec9094 = False
def fn____npm_cache_packages_087394cbb9aede56c3_8788ec9094(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_8788ec9094"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_8788ec9094, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_8788ec9094:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_8788ec9094 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "createStoreImpl", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_1d8e63afa0 = False
def fn____npm_cache_packages_087394cbb9aede56c3_1d8e63afa0(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_1d8e63afa0"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_1d8e63afa0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_1d8e63afa0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_1d8e63afa0 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "createStore", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_2d8e922c2f = False
def fn____npm_cache_packages_087394cbb9aede56c3_2d8e922c2f(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_2d8e922c2f"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_2d8e922c2f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_2d8e922c2f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_2d8e922c2f = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "vanilla", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_924e29c7a2 = False
def fn____npm_cache_packages_087394cbb9aede56c3_924e29c7a2(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_924e29c7a2"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_924e29c7a2, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_924e29c7a2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_924e29c7a2 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_36b2c1301d(state) -> None:
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_36b2c1301d"
    try:
        value_1 = fn____npm_cache_packages_087394cbb9aede56c3_fbcde7ca0d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
