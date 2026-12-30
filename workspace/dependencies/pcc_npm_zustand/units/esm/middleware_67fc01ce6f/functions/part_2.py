# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_a7d0af2aaf = False
def fn____npm_cache_packages_087394cbb9aede56c3_a7d0af2aaf(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l41_2e65edf862_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_a7d0af2aaf"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
        local_t2p_l38_1ba6fabe56_2 = local_t2p_l38_1ba6fabe56_2._value if not local_t2p_l38_1ba6fabe56_2._state else local_t2p_l38_1ba6fabe56_2.get()
        local_t2p_l39_f5e4bdac94_3 = local_t2p_l39_f5e4bdac94_3._value if not local_t2p_l39_f5e4bdac94_3._state else local_t2p_l39_f5e4bdac94_3.get()
        local_t2p_l41_2e65edf862_5 = local_t2p_l41_2e65edf862_5._value if not local_t2p_l41_2e65edf862_5._state else local_t2p_l41_2e65edf862_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_a7d0af2aaf, unit_51fda80c043a, unit_d6ab9f6c6ccb
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_a7d0af2aaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_0 as unit_d6ab9f6c6ccb
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_a7d0af2aaf = True
    try:
        value_7 = local_t2p_l36_817f2a98e4_0
        value_8 = local_t2p_l37_91a9f6584d_1
        value_9 = local_t2p_l41_2e65edf862_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l38_1ba6fabe56_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l39_f5e4bdac94_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l41_2e65edf862_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_fd1462b584(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_055019fb4a = False
def fn____npm_cache_packages_087394cbb9aede56c3_055019fb4a(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_055019fb4a"
    if not _by_value:
        local_t2p_l80_57d75c6e32_3 = local_t2p_l80_57d75c6e32_3._value if not local_t2p_l80_57d75c6e32_3._state else local_t2p_l80_57d75c6e32_3.get()
        local_t2p_l81_ac80d6242e_4 = local_t2p_l81_ac80d6242e_4._value if not local_t2p_l81_ac80d6242e_4._state else local_t2p_l81_ac80d6242e_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_055019fb4a, unit_88a0b801dd28, unit_ac2a4879f67a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_055019fb4a:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_055019fb4a = True
    try:
        value_6 = local_t2p_l80_57d75c6e32_3
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l81_ac80d6242e_4
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                return value_10(value_13, value_16)
            return _Function(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7, invoke, clone, state._function_code(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7), (state, capture0, capture1,))
        value_17 = value_10(value_7, value_9)
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "", False, True, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e1d6895f9f = False
def fn____npm_cache_packages_087394cbb9aede56c3_e1d6895f9f(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e1d6895f9f"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
        local_t2p_l135_096085a258_3 = local_t2p_l135_096085a258_3._value if not local_t2p_l135_096085a258_3._state else local_t2p_l135_096085a258_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e1d6895f9f, unit_51fda80c043a, unit_856f53a0b353
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e1d6895f9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_a as unit_856f53a0b353
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e1d6895f9f = True
    try:
        value_5 = local_t2p_l135_096085a258_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l132_5f21fb8a24_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l133_93c8fd8dd5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l135_096085a258_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_34ac1c58b6(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e4fbe84bf7 = False
def fn____npm_cache_packages_087394cbb9aede56c3_e4fbe84bf7(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e4fbe84bf7"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e4fbe84bf7, unit_cd8f1bf3f4c0
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e4fbe84bf7:
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e4fbe84bf7 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_087394cbb9aede56c3_1ebb6c8339 = False
def fn____npm_cache_packages_087394cbb9aede56c3_1ebb6c8339(state, local_t2p_l635_82f0ee5a18_0, local_t2p_l636_6650c94c34_1, local_t2p_l637_47b830c661_2, local_t2p_l638_6444e06f1d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_1ebb6c8339"
    if not _by_value:
        local_t2p_l638_6444e06f1d_3 = local_t2p_l638_6444e06f1d_3._value if not local_t2p_l638_6444e06f1d_3._state else local_t2p_l638_6444e06f1d_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_1ebb6c8339, unit_5e1635a7b8e7, unit_ac2a4879f67a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_1ebb6c8339:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_1ebb6c8339 = True
    try:
        value_5 = local_t2p_l638_6444e06f1d_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_425619b863(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_425619b863, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_425619b863), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "", False, True, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_dbae927552 = False
def fn____npm_cache_packages_087394cbb9aede56c3_dbae927552(state, local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2, local_t2p_l658_63d3135f75_3, local_t2p_l659_baca5b472a_4, local_t2p_l660_4f8a1c8e3f_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_dbae927552"
    if not _by_value:
        local_t2p_l655_353af15445_0 = local_t2p_l655_353af15445_0._value if not local_t2p_l655_353af15445_0._state else local_t2p_l655_353af15445_0.get()
        local_t2p_l656_cd98ff9fb5_1 = local_t2p_l656_cd98ff9fb5_1._value if not local_t2p_l656_cd98ff9fb5_1._state else local_t2p_l656_cd98ff9fb5_1.get()
        local_t2p_l657_7d4f4a1a81_2 = local_t2p_l657_7d4f4a1a81_2._value if not local_t2p_l657_7d4f4a1a81_2._state else local_t2p_l657_7d4f4a1a81_2.get()
        local_t2p_l658_63d3135f75_3 = local_t2p_l658_63d3135f75_3._value if not local_t2p_l658_63d3135f75_3._state else local_t2p_l658_63d3135f75_3.get()
        local_t2p_l660_4f8a1c8e3f_5 = local_t2p_l660_4f8a1c8e3f_5._value if not local_t2p_l660_4f8a1c8e3f_5._state else local_t2p_l660_4f8a1c8e3f_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_dbae927552, unit_176a4f69985d, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_dbae927552:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_dbae927552 = True
    try:
        value_7 = local_t2p_l655_353af15445_0
        value_8 = local_t2p_l656_cd98ff9fb5_1
        value_9 = local_t2p_l660_4f8a1c8e3f_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l657_7d4f4a1a81_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l658_63d3135f75_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l660_4f8a1c8e3f_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_15, 0.0, True)
        value_17 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_01e0859e73(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_4ac298d57b = False
def fn____npm_cache_packages_087394cbb9aede56c3_4ac298d57b(state, local_t2p_l730_a369769739_0, local_t2p_l731_e461b371ea_1, local_t2p_l732_e28acc78b3_2, local_t2p_l733_6213e045f8_3, local_t2p_l734_5594816b35_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_4ac298d57b"
    if not _by_value:
        local_t2p_l730_a369769739_0 = local_t2p_l730_a369769739_0._value if not local_t2p_l730_a369769739_0._state else local_t2p_l730_a369769739_0.get()
        local_t2p_l734_5594816b35_4 = local_t2p_l734_5594816b35_4._value if not local_t2p_l734_5594816b35_4._state else local_t2p_l734_5594816b35_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_4ac298d57b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_4ac298d57b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_4ac298d57b = True
    try:
        value_6 = local_t2p_l730_a369769739_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l735_f2e3b34d93_7 = value_7
        value_9 = local_t2p_l735_f2e3b34d93_7
        value_10 = "removeItem"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l736_ceda6febf0_12 = value_12
        value_14 = local_t2p_l735_f2e3b34d93_7
        value_15 = local_t2p_l736_ceda6febf0_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l737_ae3796d40f_16 = value_16
        value_18 = local_t2p_l737_ae3796d40f_16
        value_19 = local_t2p_l735_f2e3b34d93_7
        value_20 = local_t2p_l736_ceda6febf0_12
        value_21 = local_t2p_l734_5594816b35_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l738_fd51c84d26_23 = _Cell(value_23)
        value_25 = local_t2p_l738_fd51c84d26_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d9e84f0b8c = False
def fn____npm_cache_packages_087394cbb9aede56c3_d9e84f0b8c(state, local_t2p_l880_52670afae0_0, local_t2p_l881_b4a7eb71be_1, local_t2p_l882_9d551eadc5_2, local_t2p_l883_04753322ef_3, local_t2p_l884_c044311f5f_4, local_t2p_l885_4a798794b6_5, local_t2p_l886_1e2d09f06c_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d9e84f0b8c"
    if not _by_value:
        local_t2p_l880_52670afae0_0 = local_t2p_l880_52670afae0_0._value if not local_t2p_l880_52670afae0_0._state else local_t2p_l880_52670afae0_0.get()
        local_t2p_l881_b4a7eb71be_1 = local_t2p_l881_b4a7eb71be_1._value if not local_t2p_l881_b4a7eb71be_1._state else local_t2p_l881_b4a7eb71be_1.get()
        local_t2p_l882_9d551eadc5_2 = local_t2p_l882_9d551eadc5_2._value if not local_t2p_l882_9d551eadc5_2._state else local_t2p_l882_9d551eadc5_2.get()
        local_t2p_l883_04753322ef_3 = local_t2p_l883_04753322ef_3._value if not local_t2p_l883_04753322ef_3._state else local_t2p_l883_04753322ef_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d9e84f0b8c, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_963d89728c4c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b37e5fdd30c9, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d9e84f0b8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_9 as unit_963d89728c4c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d9e84f0b8c = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l887_cde8f3ad78_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "errorInSync", True, True)
        local_t2p_l888_2e85d73c00_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "thenable", False, True)
        local_t2p_l889_49782b2e23_12 = value_12
        value_14 = local_t2p_l887_cde8f3ad78_8
        value_15 = local_t2p_l881_b4a7eb71be_1
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        local_t2p_l890_81eec5714b_16 = value_16
        value_18 = local_t2p_l890_81eec5714b_16
        value_19 = "partialize"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
        local_t2p_l891_d1382abcb2_21 = value_21
        value_23 = local_t2p_l890_81eec5714b_16
        value_24 = local_t2p_l891_d1382abcb2_21
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
        local_t2p_l892_9fa616feda_25 = value_25
        value_27 = local_t2p_l892_9fa616feda_25
        value_28 = local_t2p_l890_81eec5714b_16
        value_29 = local_t2p_l891_d1382abcb2_21
        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l893_e4f1de5e53_30 = value_30
        value_32 = local_t2p_l893_e4f1de5e53_30
        value_33 = local_t2p_l880_52670afae0_0
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = _Vector([], 0)
        local_t2p_l894_2801a66eb1_35 = _Cell(value_35)
        value_37 = local_t2p_l894_2801a66eb1_35
        value_38 = value_37
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_38, "get", True, True)
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_32, value_39, True)
        value_41 = local_t2p_l893_e4f1de5e53_30
        value_42 = value_41
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l895_a5e669fba9_44 = _Cell(value_44)
        value_46 = local_t2p_l895_a5e669fba9_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_47, True)
        value_49 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_49, True)
        value_51 = local_t2p_l888_2e85d73c00_10
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_52, True)
        value_54 = local_t2p_l889_49782b2e23_12
        value_55 = local_t2p_l883_04753322ef_3
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_58():
            nonlocal local_t2p_l880_52670afae0_0, local_t2p_l881_b4a7eb71be_1, local_t2p_l882_9d551eadc5_2, local_t2p_l883_04753322ef_3
            value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l896_cb333022e9_59 = value_59
            value_61 = local_t2p_l896_cb333022e9_59
            value_62 = local_t2p_l887_cde8f3ad78_8
            value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
            value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_61, "state", value_63, True)
            value_65 = local_t2p_l896_cb333022e9_59
            value_66 = local_t2p_l881_b4a7eb71be_1
            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
            value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "version", True)
            value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_65, "version", value_68, True)
            value_70 = local_t2p_l896_cb333022e9_59
            value_71 = value_70
            return value_71
        value_72 = value_58()
        value_73 = _Cell(value_72)
        value_74 = _Vector([value_73], 1)
        local_t2p_l897_3dd52b6d85_74 = _Cell(value_74)
        value_76 = local_t2p_l897_3dd52b6d85_74
        value_77 = value_76
        value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_56, value_57, value_77, "thenableSerialize", True, True)
        local_t2p_l898_3a443874b5_78 = value_78
        value_80 = local_t2p_l898_3a443874b5_78
        value_81 = "then"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_80, value_82, True)
        local_t2p_l899_4fde799f57_83 = value_83
        value_85 = local_t2p_l898_3a443874b5_78
        value_86 = local_t2p_l899_4fde799f57_83
        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_85, value_86, True)
        local_t2p_l900_89fe1ccc52_87 = value_87
        value_89 = local_t2p_l900_89fe1ccc52_87
        value_90 = local_t2p_l898_3a443874b5_78
        value_91 = local_t2p_l899_4fde799f57_83
        value_92 = local_t2p_l881_b4a7eb71be_1
        value_93 = _Cell(value_92)
        value_94 = local_t2p_l882_9d551eadc5_2
        value_95 = _Cell(value_94)
        def value_96(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_ff502a3207(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_97 = capture0._value if not capture0._state else capture0.get()
                value_98 = _Cell(value_97)
                value_99 = capture1._value if not capture1._state else capture1.get()
                value_100 = _Cell(value_99)
                return value_96(value_98, value_100)
            return _Function(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_ff502a3207, invoke, clone, state._function_code(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_ff502a3207), (state, capture0, capture1,))
        value_101 = value_96(value_93, value_95)
        value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_101, True)
        value_103 = _Cell(value_102)
        value_104 = _Vector([value_103], 1)
        local_t2p_l901_5009d65922_104 = _Cell(value_104)
        value_106 = local_t2p_l901_5009d65922_104
        value_107 = value_106
        value_108 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_90, value_91, value_107, True)
        value_109 = value_108
        local_t2p_l902_a41dcfb6d4_109 = value_109
        value_111 = local_t2p_l902_a41dcfb6d4_109
        value_112 = "catch"
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
        value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_111, value_113, True)
        local_t2p_l903_d57d2019b6_114 = value_114
        value_116 = local_t2p_l902_a41dcfb6d4_109
        value_117 = local_t2p_l903_d57d2019b6_114
        value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_116, value_117, True)
        local_t2p_l904_e7b9d7ae21_118 = value_118
        value_120 = local_t2p_l904_e7b9d7ae21_118
        value_121 = local_t2p_l902_a41dcfb6d4_109
        value_122 = local_t2p_l903_d57d2019b6_114
        value_123 = local_t2p_l888_2e85d73c00_10
        value_124 = _Cell(value_123)
        def value_125(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_2a6cfd4fe4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_126 = capture0._value if not capture0._state else capture0.get()
                value_127 = _Cell(value_126)
                return value_125(value_127)
            return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_2a6cfd4fe4, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_2a6cfd4fe4), (state, capture0,))
        value_128 = value_125(value_124)
        value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_128, True)
        value_130 = _Cell(value_129)
        value_131 = _Vector([value_130], 1)
        local_t2p_l905_9650a0a178_131 = _Cell(value_131)
        value_133 = local_t2p_l905_9650a0a178_131
        value_134 = value_133
        value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_120, value_121, value_122, value_134, True)
        value_136 = value_135
        value_137 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_136, True)
        value_138 = local_t2p_l888_2e85d73c00_10
        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
        value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_139, True)
        if value_140:
            value_141 = local_t2p_l888_2e85d73c00_10
            value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141, True)
            raise _Thrown("_exception_e18b50ad06c684", value_142, True)
        else:
            pass
        value_143 = local_t2p_l889_49782b2e23_12
        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
        raise _Return(value_144)
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_145)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e7b4b70490 = False
def fn____npm_cache_packages_087394cbb9aede56c3_e7b4b70490(state, local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3, local_t2p_l959_2bb5b029e5_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e7b4b70490"
    if not _by_value:
        local_t2p_l955_ed4038ec66_0 = local_t2p_l955_ed4038ec66_0._value if not local_t2p_l955_ed4038ec66_0._state else local_t2p_l955_ed4038ec66_0.get()
        local_t2p_l959_2bb5b029e5_4 = local_t2p_l959_2bb5b029e5_4._value if not local_t2p_l959_2bb5b029e5_4._state else local_t2p_l959_2bb5b029e5_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e7b4b70490, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e7b4b70490:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e7b4b70490 = True
    try:
        value_6 = local_t2p_l959_2bb5b029e5_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l955_ed4038ec66_0
            value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
            local_t2p_l960_822107ecc4_9 = value_9
            value_11 = local_t2p_l960_822107ecc4_9
            value_12 = "deserialize"
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
            value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
            local_t2p_l961_2d46d8b4ae_14 = value_14
            value_16 = local_t2p_l960_822107ecc4_9
            value_17 = local_t2p_l961_2d46d8b4ae_14
            value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
            local_t2p_l962_0bd80b9ec5_18 = value_18
            value_20 = local_t2p_l962_0bd80b9ec5_18
            value_21 = local_t2p_l960_822107ecc4_9
            value_22 = local_t2p_l961_2d46d8b4ae_14
            value_23 = local_t2p_l959_2bb5b029e5_4
            value_24 = _Cell(value_23)
            value_25 = _Vector([value_24], 1)
            local_t2p_l963_56f6105e34_25 = _Cell(value_25)
            value_27 = local_t2p_l963_56f6105e34_25
            value_28 = value_27
            value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
            value_30 = value_29
            return value_30
        else:
            pass
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104 = False
def fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104(state, local_t2p_l1008_bf0a245b94_0, local_t2p_l1009_59750beb02_1, local_t2p_l1010_9d06159309_2, local_t2p_l1011_0b8148a55f_3, local_t2p_l1012_d9641f60b9_4, local_t2p_l1013_78f7c393d1_5, local_t2p_l1014_c613cca9a6_6, local_t2p_l1015_0e45ce844a_7, local_t2p_l1016_c31e294762_8, local_t2p_l1017_9476119c8e_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104"
    if not _by_value:
        local_t2p_l1008_bf0a245b94_0 = local_t2p_l1008_bf0a245b94_0._value if not local_t2p_l1008_bf0a245b94_0._state else local_t2p_l1008_bf0a245b94_0.get()
        local_t2p_l1009_59750beb02_1 = local_t2p_l1009_59750beb02_1._value if not local_t2p_l1009_59750beb02_1._state else local_t2p_l1009_59750beb02_1.get()
        local_t2p_l1010_9d06159309_2 = local_t2p_l1010_9d06159309_2._value if not local_t2p_l1010_9d06159309_2._state else local_t2p_l1010_9d06159309_2.get()
        local_t2p_l1011_0b8148a55f_3 = local_t2p_l1011_0b8148a55f_3._value if not local_t2p_l1011_0b8148a55f_3._state else local_t2p_l1011_0b8148a55f_3.get()
        local_t2p_l1012_d9641f60b9_4 = local_t2p_l1012_d9641f60b9_4._value if not local_t2p_l1012_d9641f60b9_4._state else local_t2p_l1012_d9641f60b9_4.get()
        local_t2p_l1013_78f7c393d1_5 = local_t2p_l1013_78f7c393d1_5._value if not local_t2p_l1013_78f7c393d1_5._state else local_t2p_l1013_78f7c393d1_5.get()
        local_t2p_l1014_c613cca9a6_6 = local_t2p_l1014_c613cca9a6_6._value if not local_t2p_l1014_c613cca9a6_6._state else local_t2p_l1014_c613cca9a6_6.get()
        local_t2p_l1015_0e45ce844a_7 = local_t2p_l1015_0e45ce844a_7._value if not local_t2p_l1015_0e45ce844a_7._state else local_t2p_l1015_0e45ce844a_7.get()
        local_t2p_l1017_9476119c8e_9 = local_t2p_l1017_9476119c8e_9._value if not local_t2p_l1017_9476119c8e_9._state else local_t2p_l1017_9476119c8e_9.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104, unit_176a4f69985d, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104 = True
    try:
        value_11 = local_t2p_l1008_bf0a245b94_0
        value_12 = local_t2p_l1009_59750beb02_1
        value_13 = local_t2p_l1010_9d06159309_2
        value_14 = local_t2p_l1011_0b8148a55f_3
        value_15 = local_t2p_l1012_d9641f60b9_4
        value_16 = local_t2p_l1013_78f7c393d1_5
        value_17 = local_t2p_l1017_9476119c8e_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l1014_c613cca9a6_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1015_0e45ce844a_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l1017_9476119c8e_9
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_2f6f2fcacf(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_bb1de2b484 = False
def fn____npm_cache_packages_087394cbb9aede56c3_bb1de2b484(state, local_t2p_l1029_2426763fb3_0, local_t2p_l1030_27ce635381_1, local_t2p_l1031_6529ea265b_2, local_t2p_l1032_ef2c76b35d_3, local_t2p_l1033_2226c52d3e_4, local_t2p_l1034_89709077ed_5, local_t2p_l1035_96afe2a29e_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_bb1de2b484"
    if not _by_value:
        local_t2p_l1029_2426763fb3_0 = local_t2p_l1029_2426763fb3_0._value if not local_t2p_l1029_2426763fb3_0._state else local_t2p_l1029_2426763fb3_0.get()
        local_t2p_l1030_27ce635381_1 = local_t2p_l1030_27ce635381_1._value if not local_t2p_l1030_27ce635381_1._state else local_t2p_l1030_27ce635381_1.get()
        local_t2p_l1031_6529ea265b_2 = local_t2p_l1031_6529ea265b_2._value if not local_t2p_l1031_6529ea265b_2._state else local_t2p_l1031_6529ea265b_2.get()
        local_t2p_l1032_ef2c76b35d_3 = local_t2p_l1032_ef2c76b35d_3._value if not local_t2p_l1032_ef2c76b35d_3._state else local_t2p_l1032_ef2c76b35d_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_bb1de2b484, unit_51fda80c043a, unit_7b3fe7ddb961, unit_856f53a0b353, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_bb1de2b484:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_a as unit_856f53a0b353
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_bb1de2b484 = True
    try:
        value_8 = local_t2p_l1032_ef2c76b35d_3
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = _Cell(value_9)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_12 = _Cell(value_11)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_10, value_12)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = 0.0
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = value_20
            value_17 = value_21
        else:
            value_22 = local_t2p_l1032_ef2c76b35d_3
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_25 = local_t2p_l1031_6529ea265b_2
            value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
            value_27 = _Cell(value_26)
            value_28 = 0.0
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_31 = value_30
            value_32 = _Cell(value_31)
            value_33 = _Vector([value_27, value_32], 2)
            local_t2p_l1036_fc230e2556_33 = _Cell(value_33)
            value_35 = local_t2p_l1036_fc230e2556_33
            value_36 = value_35
            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_36, "postRehydrationCallback", True, True)
            value_17 = value_37
        value_38 = True
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        local_t2p_l1037_810c09e7d3_39 = value_39
        value_41 = local_t2p_l1029_2426763fb3_0
        value_42 = local_t2p_l1037_810c09e7d3_39
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_41, value_42, True)
        value_44 = local_t2p_l1037_810c09e7d3_39
        value_45 = value_44
        value_46 = value_45
        value_47 = local_t2p_l1030_27ce635381_1
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        local_t2p_l1038_e517f62b16_48 = value_48
        value_50 = local_t2p_l1038_e517f62b16_48
        value_51 = "forEach"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l1039_1785849b0e_53 = value_53
        value_55 = local_t2p_l1038_e517f62b16_48
        value_56 = local_t2p_l1039_1785849b0e_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l1040_4a3a623d6b_57 = value_57
        value_59 = local_t2p_l1040_4a3a623d6b_57
        value_60 = local_t2p_l1038_e517f62b16_48
        value_61 = local_t2p_l1039_1785849b0e_53
        value_62 = local_t2p_l1031_6529ea265b_2
        value_63 = _Cell(value_62)
        def value_64(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_24a3f4979e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_65 = capture0._value if not capture0._state else capture0.get()
                value_66 = _Cell(value_65)
                return value_64(value_66)
            return _Function(unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_24a3f4979e, invoke, clone, state._function_code(unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_24a3f4979e), (state, capture0,))
        value_67 = value_64(value_63)
        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_67, True)
        value_69 = _Cell(value_68)
        value_70 = _Vector([value_69], 1)
        local_t2p_l1041_ac7d1b4b58_70 = _Cell(value_70)
        value_72 = local_t2p_l1041_ac7d1b4b58_70
        value_73 = value_72
        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_73, True)
        value_75 = value_74
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_76
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_b56146671f = False
def fn____npm_cache_packages_087394cbb9aede56c3_b56146671f(state, local_t2p_l1141_7fa8b14fcb_0, local_t2p_l1142_1894439895_1, local_t2p_l1143_8eebfb4069_2, local_t2p_l1144_c87b11c899_3, local_t2p_l1145_410750a4d8_4, local_t2p_l1146_cfff42b6f7_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_b56146671f"
    if not _by_value:
        local_t2p_l1141_7fa8b14fcb_0 = local_t2p_l1141_7fa8b14fcb_0._value if not local_t2p_l1141_7fa8b14fcb_0._state else local_t2p_l1141_7fa8b14fcb_0.get()
        local_t2p_l1142_1894439895_1 = local_t2p_l1142_1894439895_1._value if not local_t2p_l1142_1894439895_1._state else local_t2p_l1142_1894439895_1.get()
        local_t2p_l1143_8eebfb4069_2 = local_t2p_l1143_8eebfb4069_2._value if not local_t2p_l1143_8eebfb4069_2._state else local_t2p_l1143_8eebfb4069_2.get()
        local_t2p_l1144_c87b11c899_3 = local_t2p_l1144_c87b11c899_3._value if not local_t2p_l1144_c87b11c899_3._state else local_t2p_l1144_c87b11c899_3.get()
        local_t2p_l1146_cfff42b6f7_5 = local_t2p_l1146_cfff42b6f7_5._value if not local_t2p_l1146_cfff42b6f7_5._state else local_t2p_l1146_cfff42b6f7_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_b56146671f, unit_51fda80c043a, unit_88a0b801dd28
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_b56146671f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_b56146671f = True
    try:
        value_7 = local_t2p_l1141_7fa8b14fcb_0
        value_8 = local_t2p_l1142_1894439895_1
        value_9 = local_t2p_l1146_cfff42b6f7_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1143_8eebfb4069_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1144_c87b11c899_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1146_cfff42b6f7_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_c92183240b = False
def fn____npm_cache_packages_087394cbb9aede56c3_c92183240b(state, local_t2p_l1176_0132ea759c_0, local_t2p_l1177_430b8f22ad_1, local_t2p_l1178_c094519707_2, local_t2p_l1179_e093c216ba_3, local_t2p_l1180_69ee3a64e9_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_c92183240b"
    if not _by_value:
        local_t2p_l1176_0132ea759c_0 = local_t2p_l1176_0132ea759c_0._value if not local_t2p_l1176_0132ea759c_0._state else local_t2p_l1176_0132ea759c_0.get()
        local_t2p_l1177_430b8f22ad_1 = local_t2p_l1177_430b8f22ad_1._value if not local_t2p_l1177_430b8f22ad_1._state else local_t2p_l1177_430b8f22ad_1.get()
        local_t2p_l1178_c094519707_2 = local_t2p_l1178_c094519707_2._value if not local_t2p_l1178_c094519707_2._state else local_t2p_l1178_c094519707_2.get()
        local_t2p_l1180_69ee3a64e9_4 = local_t2p_l1180_69ee3a64e9_4._value if not local_t2p_l1180_69ee3a64e9_4._state else local_t2p_l1180_69ee3a64e9_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_c92183240b, unit_51912b912434
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_c92183240b:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_d as unit_51912b912434
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_c92183240b = True
    try:
        value_6 = local_t2p_l1176_0132ea759c_0
        value_7 = local_t2p_l1180_69ee3a64e9_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1177_430b8f22ad_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1178_c094519707_2
        value_12 = _Cell(value_11)
        value_13 = unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_5908797e9a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_4dfabc5930 = False
def fn____npm_cache_packages_087394cbb9aede56c3_4dfabc5930(state, local_t2p_l1322_756a391089_0, local_t2p_l1323_d093f98300_1, local_t2p_l1324_4e4b2a8f03_2, local_t2p_l1325_1b71715160_3, local_t2p_l1326_d8536add1b_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_4dfabc5930"
    if not _by_value:
        local_t2p_l1325_1b71715160_3 = local_t2p_l1325_1b71715160_3._value if not local_t2p_l1325_1b71715160_3._state else local_t2p_l1325_1b71715160_3.get()
        local_t2p_l1326_d8536add1b_4 = local_t2p_l1326_d8536add1b_4._value if not local_t2p_l1326_d8536add1b_4._state else local_t2p_l1326_d8536add1b_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_4dfabc5930, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_4dfabc5930:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_4dfabc5930 = True
    try:
        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1327_535037eea0_6 = value_6
        value_8 = local_t2p_l1327_535037eea0_6
        value_9 = local_t2p_l1326_d8536add1b_4
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_8, value_9, True)
        value_11 = local_t2p_l1327_535037eea0_6
        value_12 = local_t2p_l1325_1b71715160_3
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_11, value_12, True)
        value_14 = local_t2p_l1327_535037eea0_6
        value_15 = value_14
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_2dc245fc5c = False
def fn____npm_cache_packages_087394cbb9aede56c3_2dc245fc5c(state, local_t2p_l1627_840b758a66_0, local_t2p_l1628_92e2eb1007_1, local_t2p_l1629_225115dc4e_2, local_t2p_l1630_53c0918757_3, local_t2p_l1631_2c12d76c13_4, local_t2p_l1632_02766829db_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_2dc245fc5c"
    if not _by_value:
        local_t2p_l1627_840b758a66_0 = local_t2p_l1627_840b758a66_0._value if not local_t2p_l1627_840b758a66_0._state else local_t2p_l1627_840b758a66_0.get()
        local_t2p_l1628_92e2eb1007_1 = local_t2p_l1628_92e2eb1007_1._value if not local_t2p_l1628_92e2eb1007_1._state else local_t2p_l1628_92e2eb1007_1.get()
        local_t2p_l1629_225115dc4e_2 = local_t2p_l1629_225115dc4e_2._value if not local_t2p_l1629_225115dc4e_2._state else local_t2p_l1629_225115dc4e_2.get()
        local_t2p_l1630_53c0918757_3 = local_t2p_l1630_53c0918757_3._value if not local_t2p_l1630_53c0918757_3._state else local_t2p_l1630_53c0918757_3.get()
        local_t2p_l1632_02766829db_5 = local_t2p_l1632_02766829db_5._value if not local_t2p_l1632_02766829db_5._state else local_t2p_l1632_02766829db_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_2dc245fc5c, unit_88a0b801dd28
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_2dc245fc5c:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_2dc245fc5c = True
    try:
        value_7 = local_t2p_l1627_840b758a66_0
        value_8 = local_t2p_l1628_92e2eb1007_1
        value_9 = local_t2p_l1632_02766829db_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1629_225115dc4e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1630_53c0918757_3
        value_14 = _Cell(value_13)
        value_15 = unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_27b5ec20bb = False
def fn____npm_cache_packages_087394cbb9aede56c3_27b5ec20bb(state, local_t2p_l1670_d1f716a6cc_0, local_t2p_l1671_6371ac42f6_1, local_t2p_l1672_81284dc594_2, local_t2p_l1673_422f307572_3, local_t2p_l1674_9f13339adc_4, local_t2p_l1675_fb8b5f4f14_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_27b5ec20bb"
    if not _by_value:
        local_t2p_l1670_d1f716a6cc_0 = local_t2p_l1670_d1f716a6cc_0._value if not local_t2p_l1670_d1f716a6cc_0._state else local_t2p_l1670_d1f716a6cc_0.get()
        local_t2p_l1671_6371ac42f6_1 = local_t2p_l1671_6371ac42f6_1._value if not local_t2p_l1671_6371ac42f6_1._state else local_t2p_l1671_6371ac42f6_1.get()
        local_t2p_l1672_81284dc594_2 = local_t2p_l1672_81284dc594_2._value if not local_t2p_l1672_81284dc594_2._state else local_t2p_l1672_81284dc594_2.get()
        local_t2p_l1673_422f307572_3 = local_t2p_l1673_422f307572_3._value if not local_t2p_l1673_422f307572_3._state else local_t2p_l1673_422f307572_3.get()
        local_t2p_l1675_fb8b5f4f14_5 = local_t2p_l1675_fb8b5f4f14_5._value if not local_t2p_l1675_fb8b5f4f14_5._state else local_t2p_l1675_fb8b5f4f14_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_27b5ec20bb, unit_8b118f05f99e
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_27b5ec20bb:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_27b5ec20bb = True
    try:
        value_7 = local_t2p_l1670_d1f716a6cc_0
        value_8 = local_t2p_l1671_6371ac42f6_1
        value_9 = local_t2p_l1675_fb8b5f4f14_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1672_81284dc594_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1673_422f307572_3
        value_14 = _Cell(value_13)
        value_15 = unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_76b58f1ec5(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
