# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_e141656d14 = False
def fn____npm_cache_packages_087394cbb9aede56c3_e141656d14(state, local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, local_t2p_l219_02df5149c4_2, local_t2p_l220_e44eb8cb0e_3, local_t2p_l221_d6c300ab65_4, local_t2p_l222_6f0d581dde_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e141656d14"
    if not _by_value:
        local_t2p_l217_b4ca42f6f8_0 = local_t2p_l217_b4ca42f6f8_0._value if not local_t2p_l217_b4ca42f6f8_0._state else local_t2p_l217_b4ca42f6f8_0.get()
        local_t2p_l218_d0778f7314_1 = local_t2p_l218_d0778f7314_1._value if not local_t2p_l218_d0778f7314_1._state else local_t2p_l218_d0778f7314_1.get()
        local_t2p_l222_6f0d581dde_5 = local_t2p_l222_6f0d581dde_5._value if not local_t2p_l222_6f0d581dde_5._state else local_t2p_l222_6f0d581dde_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e141656d14, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e141656d14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e141656d14 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "originalIsRecording", False, True)
        local_t2p_l223_5ab93ccfa9_7 = value_7
        value_9 = local_t2p_l223_5ab93ccfa9_7
        value_10 = local_t2p_l218_d0778f7314_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11, True)
        value_13 = False
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l224_cf6aece5de_14 = value_14
        value_16 = local_t2p_l218_d0778f7314_1
        value_17 = local_t2p_l224_cf6aece5de_14
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_16, value_17, True)
        value_19 = local_t2p_l224_cf6aece5de_14
        value_20 = value_19
        value_21 = value_20
        value_22 = local_t2p_l217_b4ca42f6f8_0
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = _Vector([], 0)
        local_t2p_l225_a8efe57cb0_24 = _Cell(value_24)
        value_26 = local_t2p_l225_a8efe57cb0_24
        value_27 = local_t2p_l222_6f0d581dde_5
        value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_26, value_27, True)
        value_29 = local_t2p_l225_a8efe57cb0_24
        value_30 = value_29
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_30, "set", True, True)
        value_32 = local_t2p_l223_5ab93ccfa9_7
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        local_t2p_l226_6c9e9c148d_33 = value_33
        value_35 = local_t2p_l218_d0778f7314_1
        value_36 = local_t2p_l226_6c9e9c148d_33
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_35, value_36, True)
        value_38 = local_t2p_l226_6c9e9c148d_33
        value_39 = value_38
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_01e0859e73 = False
def fn____npm_cache_packages_087394cbb9aede56c3_01e0859e73(state, local_t2p_l643_9b82357b6d_0, local_t2p_l644_1fb6468999_1, local_t2p_l645_e74e9d1d11_2, local_t2p_l646_9f9576e58c_3, local_t2p_l647_f7fab69391_4, local_t2p_l648_ad779565a6_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_01e0859e73"
    if not _by_value:
        local_t2p_l643_9b82357b6d_0 = local_t2p_l643_9b82357b6d_0._value if not local_t2p_l643_9b82357b6d_0._state else local_t2p_l643_9b82357b6d_0.get()
        local_t2p_l644_1fb6468999_1 = local_t2p_l644_1fb6468999_1._value if not local_t2p_l644_1fb6468999_1._state else local_t2p_l644_1fb6468999_1.get()
        local_t2p_l648_ad779565a6_5 = local_t2p_l648_ad779565a6_5._value if not local_t2p_l648_ad779565a6_5._state else local_t2p_l648_ad779565a6_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_01e0859e73, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_01e0859e73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_01e0859e73 = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l649_05842a0753_7 = value_7
        value_9 = local_t2p_l649_05842a0753_7
        value_10 = "assign"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l650_18d74559bc_12 = value_12
        value_14 = local_t2p_l649_05842a0753_7
        value_15 = local_t2p_l650_18d74559bc_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l651_34cfb1359f_16 = value_16
        value_18 = local_t2p_l651_34cfb1359f_16
        value_19 = local_t2p_l649_05842a0753_7
        value_20 = local_t2p_l650_18d74559bc_12
        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l652_5894f26a25_21 = value_21
        value_23 = local_t2p_l652_5894f26a25_21
        value_24 = value_23
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l643_9b82357b6d_0
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l644_1fb6468999_1
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_30 = _Vector([], 0)
        local_t2p_l653_07b27e793e_30 = _Cell(value_30)
        value_32 = local_t2p_l653_07b27e793e_30
        value_33 = local_t2p_l648_ad779565a6_5
        value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_32, value_33, True)
        value_35 = local_t2p_l653_07b27e793e_30
        value_36 = value_35
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_28, value_29, value_36, "create", True, True)
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_25, value_27, value_38], 3)
        local_t2p_l654_678a640f03_39 = _Cell(value_39)
        value_41 = local_t2p_l654_678a640f03_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_42, True)
        value_44 = value_43
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d = False
def fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d(state, local_t2p_l724_f6c3da6884_0, local_t2p_l725_4c74794d5e_1, local_t2p_l726_e7c44aaf9c_2, local_t2p_l727_e2574c6b2b_3, local_t2p_l728_caa1846780_4, local_t2p_l729_b24802e782_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d"
    if not _by_value:
        local_t2p_l724_f6c3da6884_0 = local_t2p_l724_f6c3da6884_0._value if not local_t2p_l724_f6c3da6884_0._state else local_t2p_l724_f6c3da6884_0.get()
        local_t2p_l725_4c74794d5e_1 = local_t2p_l725_4c74794d5e_1._value if not local_t2p_l725_4c74794d5e_1._state else local_t2p_l725_4c74794d5e_1.get()
        local_t2p_l726_e7c44aaf9c_2 = local_t2p_l726_e7c44aaf9c_2._value if not local_t2p_l726_e7c44aaf9c_2._state else local_t2p_l726_e7c44aaf9c_2.get()
        local_t2p_l727_e2574c6b2b_3 = local_t2p_l727_e2574c6b2b_3._value if not local_t2p_l727_e2574c6b2b_3._state else local_t2p_l727_e2574c6b2b_3.get()
        local_t2p_l729_b24802e782_5 = local_t2p_l729_b24802e782_5._value if not local_t2p_l729_b24802e782_5._state else local_t2p_l729_b24802e782_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d, unit_51fda80c043a, unit_5e223c5a54fc
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d = True
    try:
        value_7 = local_t2p_l724_f6c3da6884_0
        value_8 = local_t2p_l725_4c74794d5e_1
        value_9 = local_t2p_l729_b24802e782_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l726_e7c44aaf9c_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l727_e2574c6b2b_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l729_b24802e782_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l729_b24802e782_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_53efaff063(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_17501f1763 = False
def fn____npm_cache_packages_087394cbb9aede56c3_17501f1763(state, local_t2p_l739_4aee615c49_0, local_t2p_l740_230f100a43_1, local_t2p_l741_e8080ec6eb_2, local_t2p_l742_10aee942ea_3, local_t2p_l743_aba8945b7f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_17501f1763"
    if not _by_value:
        local_t2p_l739_4aee615c49_0 = local_t2p_l739_4aee615c49_0._value if not local_t2p_l739_4aee615c49_0._state else local_t2p_l739_4aee615c49_0.get()
        local_t2p_l740_230f100a43_1 = local_t2p_l740_230f100a43_1._value if not local_t2p_l740_230f100a43_1._state else local_t2p_l740_230f100a43_1.get()
        local_t2p_l741_e8080ec6eb_2 = local_t2p_l741_e8080ec6eb_2._value if not local_t2p_l741_e8080ec6eb_2._state else local_t2p_l741_e8080ec6eb_2.get()
        local_t2p_l743_aba8945b7f_4 = local_t2p_l743_aba8945b7f_4._value if not local_t2p_l743_aba8945b7f_4._state else local_t2p_l743_aba8945b7f_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_17501f1763, unit_51fda80c043a, unit_66cd12e18018
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_17501f1763:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_17501f1763 = True
    try:
        value_6 = local_t2p_l739_4aee615c49_0
        value_7 = local_t2p_l743_aba8945b7f_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l740_230f100a43_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l741_e8080ec6eb_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l743_aba8945b7f_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_4ac298d57b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_23d2b32ac9 = False
def fn____npm_cache_packages_087394cbb9aede56c3_23d2b32ac9(state, local_t2p_l803_d977491218_0, local_t2p_l804_35ac0914a3_1, local_t2p_l805_7b21692dbc_2, local_t2p_l806_16615175a1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_23d2b32ac9"
    if not _by_value:
        local_t2p_l806_16615175a1_3 = local_t2p_l806_16615175a1_3._value if not local_t2p_l806_16615175a1_3._state else local_t2p_l806_16615175a1_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_23d2b32ac9, unit_5e1635a7b8e7, unit_ac2a4879f67a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_23d2b32ac9:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_23d2b32ac9 = True
    try:
        value_5 = local_t2p_l806_16615175a1_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_1b89848fd2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_1b89848fd2, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_1b89848fd2), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_887c527237 = False
def fn____npm_cache_packages_087394cbb9aede56c3_887c527237(state, local_t2p_l822_2e65f76d5d_0, local_t2p_l823_f61a35aebc_1, local_t2p_l824_24222d541b_2, local_t2p_l825_ee2860b1a6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_887c527237"
    if not _by_value:
        local_t2p_l822_2e65f76d5d_0 = local_t2p_l822_2e65f76d5d_0._value if not local_t2p_l822_2e65f76d5d_0._state else local_t2p_l822_2e65f76d5d_0.get()
        local_t2p_l823_f61a35aebc_1 = local_t2p_l823_f61a35aebc_1._value if not local_t2p_l823_f61a35aebc_1._state else local_t2p_l823_f61a35aebc_1.get()
        local_t2p_l825_ee2860b1a6_3 = local_t2p_l825_ee2860b1a6_3._value if not local_t2p_l825_ee2860b1a6_3._state else local_t2p_l825_ee2860b1a6_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_887c527237, unit_51fda80c043a, unit_5e1635a7b8e7
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_887c527237:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_887c527237 = True
    try:
        value_5 = local_t2p_l825_ee2860b1a6_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l822_2e65f76d5d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l823_f61a35aebc_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l825_ee2860b1a6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_acf3e1ba97(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_2f6f2fcacf = False
def fn____npm_cache_packages_087394cbb9aede56c3_2f6f2fcacf(state, local_t2p_l988_22dce53925_0, local_t2p_l989_7163d6439f_1, local_t2p_l990_71e5d6f3a1_2, local_t2p_l991_c63456b38a_3, local_t2p_l992_84ffb169fd_4, local_t2p_l993_41c02d6681_5, local_t2p_l994_e408dcbc06_6, local_t2p_l995_e0740b51c7_7, local_t2p_l996_fe74c5e2ac_8, local_t2p_l997_2b492acdb8_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_2f6f2fcacf"
    if not _by_value:
        local_t2p_l988_22dce53925_0 = local_t2p_l988_22dce53925_0._value if not local_t2p_l988_22dce53925_0._state else local_t2p_l988_22dce53925_0.get()
        local_t2p_l989_7163d6439f_1 = local_t2p_l989_7163d6439f_1._value if not local_t2p_l989_7163d6439f_1._state else local_t2p_l989_7163d6439f_1.get()
        local_t2p_l990_71e5d6f3a1_2 = local_t2p_l990_71e5d6f3a1_2._value if not local_t2p_l990_71e5d6f3a1_2._state else local_t2p_l990_71e5d6f3a1_2.get()
        local_t2p_l991_c63456b38a_3 = local_t2p_l991_c63456b38a_3._value if not local_t2p_l991_c63456b38a_3._state else local_t2p_l991_c63456b38a_3.get()
        local_t2p_l992_84ffb169fd_4 = local_t2p_l992_84ffb169fd_4._value if not local_t2p_l992_84ffb169fd_4._state else local_t2p_l992_84ffb169fd_4.get()
        local_t2p_l993_41c02d6681_5 = local_t2p_l993_41c02d6681_5._value if not local_t2p_l993_41c02d6681_5._state else local_t2p_l993_41c02d6681_5.get()
        local_t2p_l997_2b492acdb8_9 = local_t2p_l997_2b492acdb8_9._value if not local_t2p_l997_2b492acdb8_9._state else local_t2p_l997_2b492acdb8_9.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_2f6f2fcacf, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_2f6f2fcacf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_2f6f2fcacf = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a2", True, True)
        local_t2p_l998_cf72a4614e_11 = value_11
        value_13 = local_t2p_l998_cf72a4614e_11
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_14, True)
        value_16 = local_t2p_l990_71e5d6f3a1_2
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        local_t2p_l999_3cd42adecc_17 = value_17
        value_19 = local_t2p_l999_3cd42adecc_17
        value_20 = "merge"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l1000_690feb8b54_22 = value_22
        value_24 = local_t2p_l999_3cd42adecc_17
        value_25 = local_t2p_l1000_690feb8b54_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l1001_6a48753693_26 = value_26
        value_28 = local_t2p_l1001_6a48753693_26
        value_29 = local_t2p_l999_3cd42adecc_17
        value_30 = local_t2p_l1000_690feb8b54_22
        value_31 = local_t2p_l997_2b492acdb8_9
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l989_7163d6439f_1
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = _Vector([], 0)
        local_t2p_l1002_a29de88e82_35 = _Cell(value_35)
        value_37 = local_t2p_l1002_a29de88e82_35
        value_38 = value_37
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_38, "get", True, True)
        local_t2p_l1003_db9667e87b_39 = value_39
        value_41 = local_t2p_l998_cf72a4614e_11
        value_42 = local_t2p_l1003_db9667e87b_39
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_41, value_42, True)
        value_44 = local_t2p_l1003_db9667e87b_39
        value_45 = value_44
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_49 = _Cell(value_48)
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_47, value_49)
        value_51 = not (value_50)
        value_52 = value_51
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53, True)
        if value_54:
            value_56 = local_t2p_l998_cf72a4614e_11
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            value_55 = value_57
        else:
            value_58 = local_t2p_l992_84ffb169fd_4
            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
            value_55 = value_59
        value_60 = _Cell(value_55)
        value_61 = _Vector([value_32, value_60], 2)
        local_t2p_l1004_c427ada3bf_61 = _Cell(value_61)
        value_63 = local_t2p_l1004_c427ada3bf_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_64, True)
        value_66 = value_65
        local_t2p_l1005_b9cccd6e93_66 = value_66
        value_68 = local_t2p_l993_41c02d6681_5
        value_69 = local_t2p_l1005_b9cccd6e93_66
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_68, value_69, True)
        value_71 = local_t2p_l1005_b9cccd6e93_66
        value_72 = value_71
        value_73 = value_72
        value_74 = local_t2p_l988_22dce53925_0
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_76 = local_t2p_l993_41c02d6681_5
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
        value_78 = _Cell(value_77)
        value_79 = True
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_78, value_81], 2)
        local_t2p_l1006_14395d4aad_82 = _Cell(value_82)
        value_84 = local_t2p_l1006_14395d4aad_82
        value_85 = value_84
        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_75, value_85, "set", True, True)
        value_87 = local_t2p_l991_c63456b38a_3
        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_90 = _Vector([], 0)
        local_t2p_l1007_cf393ce8a8_90 = _Cell(value_90)
        value_92 = local_t2p_l1007_cf393ce8a8_90
        value_93 = value_92
        value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_88, value_89, value_93, "setItem", True, True)
        return value_94
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_95
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4 = False
def fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4(state, local_t2p_l1156_b2736ff5fa_0, local_t2p_l1157_6c11c070c5_1, local_t2p_l1158_8d21511e14_2, local_t2p_l1159_12f04476ea_3, local_t2p_l1160_6c8c034605_4, local_t2p_l1161_eed74e8b28_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4"
    if not _by_value:
        local_t2p_l1156_b2736ff5fa_0 = local_t2p_l1156_b2736ff5fa_0._value if not local_t2p_l1156_b2736ff5fa_0._state else local_t2p_l1156_b2736ff5fa_0.get()
        local_t2p_l1157_6c11c070c5_1 = local_t2p_l1157_6c11c070c5_1._value if not local_t2p_l1157_6c11c070c5_1._state else local_t2p_l1157_6c11c070c5_1.get()
        local_t2p_l1158_8d21511e14_2 = local_t2p_l1158_8d21511e14_2._value if not local_t2p_l1158_8d21511e14_2._state else local_t2p_l1158_8d21511e14_2.get()
        local_t2p_l1159_12f04476ea_3 = local_t2p_l1159_12f04476ea_3._value if not local_t2p_l1159_12f04476ea_3._state else local_t2p_l1159_12f04476ea_3.get()
        local_t2p_l1161_eed74e8b28_5 = local_t2p_l1161_eed74e8b28_5._value if not local_t2p_l1161_eed74e8b28_5._state else local_t2p_l1161_eed74e8b28_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4, unit_071eec8ac670
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4 = True
    try:
        value_7 = local_t2p_l1156_b2736ff5fa_0
        value_8 = local_t2p_l1157_6c11c070c5_1
        value_9 = local_t2p_l1161_eed74e8b28_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1158_8d21511e14_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1159_12f04476ea_3
        value_14 = _Cell(value_13)
        value_15 = unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113 = False
def fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113(state, local_t2p_l1185_7b73861719_0, local_t2p_l1186_950a6d2e5f_1, local_t2p_l1187_2a81d63ded_2, local_t2p_l1188_6e0034f751_3, local_t2p_l1189_3bb59b895a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113"
    if not _by_value:
        local_t2p_l1185_7b73861719_0 = local_t2p_l1185_7b73861719_0._value if not local_t2p_l1185_7b73861719_0._state else local_t2p_l1185_7b73861719_0.get()
        local_t2p_l1186_950a6d2e5f_1 = local_t2p_l1186_950a6d2e5f_1._value if not local_t2p_l1186_950a6d2e5f_1._state else local_t2p_l1186_950a6d2e5f_1.get()
        local_t2p_l1187_2a81d63ded_2 = local_t2p_l1187_2a81d63ded_2._value if not local_t2p_l1187_2a81d63ded_2._state else local_t2p_l1187_2a81d63ded_2.get()
        local_t2p_l1189_3bb59b895a_4 = local_t2p_l1189_3bb59b895a_4._value if not local_t2p_l1189_3bb59b895a_4._state else local_t2p_l1189_3bb59b895a_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113, unit_51912b912434
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_d as unit_51912b912434
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113 = True
    try:
        value_6 = local_t2p_l1185_7b73861719_0
        value_7 = local_t2p_l1189_3bb59b895a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1186_950a6d2e5f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1187_2a81d63ded_2
        value_12 = _Cell(value_11)
        value_13 = unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_cc44503cd1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0acb43c1de = False
def fn____npm_cache_packages_087394cbb9aede56c3_0acb43c1de(state, local_t2p_l1294_54ab7f0ac5_0, local_t2p_l1295_bfe53dcffb_1, local_t2p_l1296_9c730cf0af_2, local_t2p_l1297_92a6578337_3, local_t2p_l1298_908198bfe8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0acb43c1de"
    if not _by_value:
        local_t2p_l1297_92a6578337_3 = local_t2p_l1297_92a6578337_3._value if not local_t2p_l1297_92a6578337_3._state else local_t2p_l1297_92a6578337_3.get()
        local_t2p_l1298_908198bfe8_4 = local_t2p_l1298_908198bfe8_4._value if not local_t2p_l1298_908198bfe8_4._state else local_t2p_l1298_908198bfe8_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0acb43c1de, unit_958813c7e5b7, unit_ac2a4879f67a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0acb43c1de:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0acb43c1de = True
    try:
        value_6 = local_t2p_l1297_92a6578337_3
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1298_908198bfe8_4
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e547024cb7(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                return value_10(value_13, value_16)
            return _Function(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e547024cb7, invoke, clone, state._function_code(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e547024cb7), (state, capture0, capture1,))
        value_17 = value_10(value_7, value_9)
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "", False, True, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f328ee5d88 = False
def fn____npm_cache_packages_087394cbb9aede56c3_f328ee5d88(state, local_t2p_l1445_e3624a5e63_0, local_t2p_l1446_00fdbe6111_1, local_t2p_l1447_d40dc0db3a_2, local_t2p_l1448_57f6fbc394_3, local_t2p_l1449_bccc8241d6_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f328ee5d88"
    if not _by_value:
        local_t2p_l1445_e3624a5e63_0 = local_t2p_l1445_e3624a5e63_0._value if not local_t2p_l1445_e3624a5e63_0._state else local_t2p_l1445_e3624a5e63_0.get()
        local_t2p_l1446_00fdbe6111_1 = local_t2p_l1446_00fdbe6111_1._value if not local_t2p_l1446_00fdbe6111_1._state else local_t2p_l1446_00fdbe6111_1.get()
        local_t2p_l1447_d40dc0db3a_2 = local_t2p_l1447_d40dc0db3a_2._value if not local_t2p_l1447_d40dc0db3a_2._state else local_t2p_l1447_d40dc0db3a_2.get()
        local_t2p_l1449_bccc8241d6_4 = local_t2p_l1449_bccc8241d6_4._value if not local_t2p_l1449_bccc8241d6_4._state else local_t2p_l1449_bccc8241d6_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f328ee5d88, unit_071eec8ac670, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f328ee5d88:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f328ee5d88 = True
    try:
        value_6 = local_t2p_l1445_e3624a5e63_0
        value_7 = local_t2p_l1449_bccc8241d6_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1446_00fdbe6111_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1447_d40dc0db3a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1449_bccc8241d6_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f56d9e7d53 = False
def fn____npm_cache_packages_087394cbb9aede56c3_f56d9e7d53(state, local_t2p_l1637_e0c92e45a2_0, local_t2p_l1638_d4f7f28a68_1, local_t2p_l1639_87f990c5d2_2, local_t2p_l1640_8725a5edfe_3, local_t2p_l1641_809b853bb8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f56d9e7d53"
    if not _by_value:
        local_t2p_l1637_e0c92e45a2_0 = local_t2p_l1637_e0c92e45a2_0._value if not local_t2p_l1637_e0c92e45a2_0._state else local_t2p_l1637_e0c92e45a2_0.get()
        local_t2p_l1638_d4f7f28a68_1 = local_t2p_l1638_d4f7f28a68_1._value if not local_t2p_l1638_d4f7f28a68_1._state else local_t2p_l1638_d4f7f28a68_1.get()
        local_t2p_l1639_87f990c5d2_2 = local_t2p_l1639_87f990c5d2_2._value if not local_t2p_l1639_87f990c5d2_2._state else local_t2p_l1639_87f990c5d2_2.get()
        local_t2p_l1641_809b853bb8_4 = local_t2p_l1641_809b853bb8_4._value if not local_t2p_l1641_809b853bb8_4._state else local_t2p_l1641_809b853bb8_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f56d9e7d53, unit_958813c7e5b7
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f56d9e7d53:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f56d9e7d53 = True
    try:
        value_6 = local_t2p_l1637_e0c92e45a2_0
        value_7 = local_t2p_l1641_809b853bb8_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1638_d4f7f28a68_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1639_87f990c5d2_2
        value_12 = _Cell(value_11)
        value_13 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_bcca85fcc7(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_174f1dc151 = False
def fn____npm_cache_packages_087394cbb9aede56c3_174f1dc151(state, local_t2p_l1761_226bbb179e_0, local_t2p_l1762_7b5c061821_1, local_t2p_l1763_196a0fa073_2, local_t2p_l1764_761977bbe0_3, local_t2p_l1765_66a86edfd2_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_174f1dc151"
    if not _by_value:
        local_t2p_l1764_761977bbe0_3 = local_t2p_l1764_761977bbe0_3._value if not local_t2p_l1764_761977bbe0_3._state else local_t2p_l1764_761977bbe0_3.get()
        local_t2p_l1765_66a86edfd2_4 = local_t2p_l1765_66a86edfd2_4._value if not local_t2p_l1765_66a86edfd2_4._state else local_t2p_l1765_66a86edfd2_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_174f1dc151, unit_ac2a4879f67a, unit_b3812b289ee3
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_174f1dc151:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_174f1dc151 = True
    try:
        value_6 = local_t2p_l1764_761977bbe0_3
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1765_66a86edfd2_4
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_7502483e70(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                return value_10(value_13, value_16)
            return _Function(unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_7502483e70, invoke, clone, state._function_code(unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_7502483e70), (state, capture0, capture1,))
        value_17 = value_10(value_7, value_9)
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "", False, True, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_902dea70b4 = False
def fn____npm_cache_packages_087394cbb9aede56c3_902dea70b4(state, local_t2p_l1770_1bbe12fe52_0, local_t2p_l1771_dbf24c329b_1, local_t2p_l1772_72bdba7adb_2, local_t2p_l1773_d2f56b3abe_3, local_t2p_l1774_3bfeff7585_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_902dea70b4"
    if not _by_value:
        local_t2p_l1773_d2f56b3abe_3 = local_t2p_l1773_d2f56b3abe_3._value if not local_t2p_l1773_d2f56b3abe_3._state else local_t2p_l1773_d2f56b3abe_3.get()
        local_t2p_l1774_3bfeff7585_4 = local_t2p_l1774_3bfeff7585_4._value if not local_t2p_l1774_3bfeff7585_4._state else local_t2p_l1774_3bfeff7585_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_902dea70b4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_d8d0bbb06088, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_902dea70b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_902dea70b4 = True
    try:
        value_6 = local_t2p_l1774_3bfeff7585_4
        value_7 = "getStorage"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_6, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        local_t2p_l1775_97ccce7152_11 = _Cell(value_11)
        while True:
            value_13 = True
            if not value_13:
                break
            try:
                value_14 = local_t2p_l1775_97ccce7152_11._value if not local_t2p_l1775_97ccce7152_11._state else local_t2p_l1775_97ccce7152_11.get()
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
                value_16 = not (value_15)
                if value_16:
                    value_17 = local_t2p_l1774_3bfeff7585_4
                    value_18 = "serialize"
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                    value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_17, value_19, True)
                    value_21 = value_20
                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                    local_t2p_l1775_97ccce7152_11._value = value_22
                    local_t2p_l1775_97ccce7152_11._state = 0
                else:
                    raise _Break()
                value_23 = local_t2p_l1775_97ccce7152_11._value if not local_t2p_l1775_97ccce7152_11._state else local_t2p_l1775_97ccce7152_11.get()
                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
                value_25 = not (value_24)
                if value_25:
                    value_26 = local_t2p_l1774_3bfeff7585_4
                    value_27 = "deserialize"
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                    value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_26, value_28, True)
                    value_30 = value_29
                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                    local_t2p_l1775_97ccce7152_11._value = value_31
                    local_t2p_l1775_97ccce7152_11._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_32 = local_t2p_l1775_97ccce7152_11._value if not local_t2p_l1775_97ccce7152_11._state else local_t2p_l1775_97ccce7152_11.get()
        value_33 = value_32
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_35 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
            value_35 = value_35._value if not value_35._state else value_35.get()
            value_36 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_35, "node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/middleware.mjs", True)
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "env", True)
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
            if value_38:
                value_40 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
                value_40 = value_40._value if not value_40._state else value_40.get()
                value_41 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_40, "node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/middleware.mjs", True)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "env", True)
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "MODE", True)
                value_39 = value_43
            else:
                value_44 = 0.0
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_47 = value_46
                value_39 = value_47
            value_48 = "production"
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
            value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_39, value_49, True)
            value_51 = not (value_50)
            value_52 = value_51
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53, True)
            if value_54:
                value_55 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
                local_t2p_l1776_f2ca7f733e_55 = value_55
                value_57 = local_t2p_l1776_f2ca7f733e_55
                value_58 = "warn"
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_57, value_59, True)
                local_t2p_l1777_47f7a2cd25_60 = value_60
                value_62 = local_t2p_l1776_f2ca7f733e_55
                value_63 = local_t2p_l1777_47f7a2cd25_60
                value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_62, value_63, True)
                local_t2p_l1778_85a84d4ab1_64 = value_64
                value_66 = local_t2p_l1778_85a84d4ab1_64
                value_67 = local_t2p_l1776_f2ca7f733e_55
                value_68 = local_t2p_l1777_47f7a2cd25_60
                value_69 = "[DEPRECATED] `getStorage`, `serialize` and `deserialize` options are deprecated. Use `storage` option instead."
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                value_71 = _Cell(value_70)
                value_72 = _Vector([value_71], 1)
                local_t2p_l1779_f7c40e9cf6_72 = _Cell(value_72)
                value_74 = local_t2p_l1779_f7c40e9cf6_72
                value_75 = value_74
                value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_66, value_67, value_68, value_75, True)
                value_77 = value_76
            else:
                pass
            value_78 = state.global____npm_cache_packages_087394cbb9aede56c3_0313a76909
            value_78 = value_78._value if not value_78._state else value_78.get()
            value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_78, "oldImpl", True)
            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_81 = local_t2p_l1773_d2f56b3abe_3
            value_82 = _Cell(value_81)
            value_83 = local_t2p_l1774_3bfeff7585_4
            value_84 = _Cell(value_83)
            value_85 = _Vector([value_82, value_84], 2)
            local_t2p_l1780_ea4bdc3f08_85 = _Cell(value_85)
            value_87 = local_t2p_l1780_ea4bdc3f08_85
            value_88 = value_87
            value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_79, value_80, value_88, "oldImpl", True, True)
            return value_89
        else:
            pass
        value_90 = state.global____npm_cache_packages_087394cbb9aede56c3_0096e51c9c
        value_90 = value_90._value if not value_90._state else value_90.get()
        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_90, "newImpl", True)
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_93 = local_t2p_l1773_d2f56b3abe_3
        value_94 = _Cell(value_93)
        value_95 = local_t2p_l1774_3bfeff7585_4
        value_96 = _Cell(value_95)
        value_97 = _Vector([value_94, value_96], 2)
        local_t2p_l1781_1b4cc8ff69_97 = _Cell(value_97)
        value_99 = local_t2p_l1781_1b4cc8ff69_97
        value_100 = value_99
        value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_91, value_92, value_100, "newImpl", True, True)
        return value_101
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_102
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_354ae0f3cc = False
def fn____npm_cache_packages_087394cbb9aede56c3_354ae0f3cc(state) -> None:
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_354ae0f3cc"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_354ae0f3cc, unit_5f1acd6a945c, unit_88a0b801dd28, unit_958813c7e5b7, unit_b37e5fdd30c9, unit_cd8f1bf3f4c0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_354ae0f3cc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_354ae0f3cc = True
    try:
        value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_a91a3e0fdd(state)
            def clone():
                return value_2()
            return _Function(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_a91a3e0fdd, invoke, clone, state._function_code(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_a91a3e0fdd), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_0f1652d7c4(state)
            def clone():
                return value_4()
            return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_0f1652d7c4, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_0f1652d7c4), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e07041c477(state)
            def clone():
                return value_8()
            return _Function(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e07041c477, invoke, clone, state._function_code(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e07041c477), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_69b2929636(state)
            def clone():
                return value_10()
            return _Function(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_69b2929636, invoke, clone, state._function_code(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_69b2929636), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_11329f04be = False
def fn____npm_cache_packages_087394cbb9aede56c3_11329f04be(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_11329f04be"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_11329f04be, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_11329f04be:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_11329f04be = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "redux", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_dbbc850f73 = False
def fn____npm_cache_packages_087394cbb9aede56c3_dbbc850f73(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_dbbc850f73"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_dbbc850f73, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_dbbc850f73:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_dbbc850f73 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getTrackedConnectionState", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_94e57b3ae6 = False
def fn____npm_cache_packages_087394cbb9aede56c3_94e57b3ae6(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_94e57b3ae6"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_94e57b3ae6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_94e57b3ae6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_94e57b3ae6 = True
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
