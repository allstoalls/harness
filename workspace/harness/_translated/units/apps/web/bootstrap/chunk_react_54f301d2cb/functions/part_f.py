# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_module_body____8454c83000 = False
def fn_chunk_react_mjs_t2p_module_body____8454c83000(state) -> None:
    "Generated function: fn_chunk_react_mjs_t2p_module_body____8454c83000"
    global _linked_fn_chunk_react_mjs_t2p_module_body____8454c83000, unit_89aeb181ab20, unit_c6ab4ad0ba78
    if not _linked_fn_chunk_react_mjs_t2p_module_body____8454c83000:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_b as unit_89aeb181ab20
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        _linked_fn_chunk_react_mjs_t2p_module_body____8454c83000 = True
    try:
        value_1 = unit_89aeb181ab20.fn_chunk_react_mjs_t2p_top_1____dff999696c(state)
        local_t2p_l7_cf2c831fd4_1 = value_1
        value_3 = unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_top_14359____cb1997ddea(state)
        local_t2p_l8_73d7c64049_3 = value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_2819____0a1ab4d9af = False
def fn_chunk_react_mjs_t2p_call_2819____0a1ab4d9af(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_2819____0a1ab4d9af"
    if not _by_value:
        local_t2p_l95_83189293b8_0 = local_t2p_l95_83189293b8_0._value if not local_t2p_l95_83189293b8_0._state else local_t2p_l95_83189293b8_0.get()
        local_t2p_l96_15cb31a92e_1 = local_t2p_l96_15cb31a92e_1._value if not local_t2p_l96_15cb31a92e_1._state else local_t2p_l96_15cb31a92e_1.get()
        local_t2p_l97_710aa6b62f_2 = local_t2p_l97_710aa6b62f_2._value if not local_t2p_l97_710aa6b62f_2._state else local_t2p_l97_710aa6b62f_2.get()
        local_t2p_l98_fb80d8a83a_3 = local_t2p_l98_fb80d8a83a_3._value if not local_t2p_l98_fb80d8a83a_3._state else local_t2p_l98_fb80d8a83a_3.get()
    global _linked_fn_chunk_react_mjs_t2p_call_2819____0a1ab4d9af, unit_e7882a700f67
    if not _linked_fn_chunk_react_mjs_t2p_call_2819____0a1ab4d9af:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_8 as unit_e7882a700f67
        _linked_fn_chunk_react_mjs_t2p_call_2819____0a1ab4d9af = True
    try:
        value_5 = local_t2p_l98_fb80d8a83a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l95_83189293b8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l96_15cb31a92e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l97_710aa6b62f_2
        value_12 = _Cell(value_11)
        value_13 = unit_e7882a700f67.fn_chunk_react_mjs_t2p_fn_2819____5c04d985a6(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_8688____8eca0f2f1c = False
def fn_chunk_react_mjs_t2p_fn_8688____8eca0f2f1c(state, local_t2p_l681_68a5fc9c41_0, local_t2p_l682_ba80ab6d2f_1, local_t2p_l683_80b808841d_2, local_t2p_l684_6b13b4dad6_3, local_t2p_l685_bed57af6b0_4, local_t2p_l686_92366ffb5a_5, local_t2p_l687_bc56bf406b_6, local_t2p_l688_493fa9e565_7, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_8688____8eca0f2f1c"
    if not _by_value:
        local_t2p_l681_68a5fc9c41_0 = local_t2p_l681_68a5fc9c41_0._value if not local_t2p_l681_68a5fc9c41_0._state else local_t2p_l681_68a5fc9c41_0.get()
        local_t2p_l686_92366ffb5a_5 = local_t2p_l686_92366ffb5a_5._value if not local_t2p_l686_92366ffb5a_5._state else local_t2p_l686_92366ffb5a_5.get()
        local_t2p_l687_bc56bf406b_6 = local_t2p_l687_bc56bf406b_6._value if not local_t2p_l687_bc56bf406b_6._state else local_t2p_l687_bc56bf406b_6.get()
        local_t2p_l688_493fa9e565_7 = local_t2p_l688_493fa9e565_7._value if not local_t2p_l688_493fa9e565_7._state else local_t2p_l688_493fa9e565_7.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_8688____8eca0f2f1c, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_b52cec155b0d, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_8688____8eca0f2f1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_c as unit_b52cec155b0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_8688____8eca0f2f1c = True
    try:
        value_9 = local_t2p_l681_68a5fc9c41_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = local_t2p_l686_92366ffb5a_5
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l687_bc56bf406b_6
        value_15 = _Cell(value_14)
        def value_16(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_8755____63f7191098(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                return value_16(value_19)
            return _Function(unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_8755____63f7191098, invoke, clone, state._function_code(unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_8755____63f7191098), (state, capture0,))
        value_20 = value_16(value_15)
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "function(){forEachFunc.apply(this,arguments)}", True, True, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l688_493fa9e565_7
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_13, value_22, value_24], 3)
        local_t2p_l689_b1b645e8d3_25 = _Cell(value_25)
        value_27 = local_t2p_l689_b1b645e8d3_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_28, "mapChildren", True, True)
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_11920____ea8f6d64aa = False
def fn_chunk_react_mjs_t2p_fn_11920____ea8f6d64aa(state, local_t2p_l970_28eefd140d_0, local_t2p_l971_7d5ffef7e2_1, local_t2p_l972_aad8dd7193_2, local_t2p_l973_88efa1536a_3, local_t2p_l974_6c445a6902_4, local_t2p_l975_343ca477a0_5, local_t2p_l976_f1addb610b_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_11920____ea8f6d64aa"
    if not _by_value:
        local_t2p_l970_28eefd140d_0 = local_t2p_l970_28eefd140d_0._value if not local_t2p_l970_28eefd140d_0._state else local_t2p_l970_28eefd140d_0.get()
        local_t2p_l975_343ca477a0_5 = local_t2p_l975_343ca477a0_5._value if not local_t2p_l975_343ca477a0_5._state else local_t2p_l975_343ca477a0_5.get()
        local_t2p_l976_f1addb610b_6 = local_t2p_l976_f1addb610b_6._value if not local_t2p_l976_f1addb610b_6._state else local_t2p_l976_f1addb610b_6.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_11920____ea8f6d64aa, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_11920____ea8f6d64aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_11920____ea8f6d64aa = True
    try:
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l977_5ddcbbd744_8 = value_8
        value_10 = local_t2p_l977_5ddcbbd744_8
        value_11 = local_t2p_l970_28eefd140d_0
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "$$typeof", value_12, True)
        value_14 = local_t2p_l977_5ddcbbd744_8
        value_15 = local_t2p_l975_343ca477a0_5
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "type", value_15, True)
        value_17 = local_t2p_l977_5ddcbbd744_8
        value_18 = 0.0
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_21 = value_20
        value_22 = local_t2p_l976_f1addb610b_6
        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_21, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_27 = value_28
        else:
            value_29 = local_t2p_l976_f1addb610b_6
            value_27 = value_29
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "compare", value_27, True)
        value_31 = local_t2p_l977_5ddcbbd744_8
        value_32 = value_31
        return value_32
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_12730____e6549667d9 = False
def fn_chunk_react_mjs_t2p_call_12730____e6549667d9(state, local_t2p_l1095_baf5403672_0, local_t2p_l1096_5d05e007d6_1, local_t2p_l1097_e0f447ecb2_2, local_t2p_l1098_5d247c8d0c_3, local_t2p_l1099_8ad209721c_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_12730____e6549667d9"
    if not _by_value:
        local_t2p_l1095_baf5403672_0 = local_t2p_l1095_baf5403672_0._value if not local_t2p_l1095_baf5403672_0._state else local_t2p_l1095_baf5403672_0.get()
        local_t2p_l1096_5d05e007d6_1 = local_t2p_l1096_5d05e007d6_1._value if not local_t2p_l1096_5d05e007d6_1._state else local_t2p_l1096_5d05e007d6_1.get()
        local_t2p_l1097_e0f447ecb2_2 = local_t2p_l1097_e0f447ecb2_2._value if not local_t2p_l1097_e0f447ecb2_2._state else local_t2p_l1097_e0f447ecb2_2.get()
        local_t2p_l1098_5d247c8d0c_3 = local_t2p_l1098_5d247c8d0c_3._value if not local_t2p_l1098_5d247c8d0c_3._state else local_t2p_l1098_5d247c8d0c_3.get()
        local_t2p_l1099_8ad209721c_4 = local_t2p_l1099_8ad209721c_4._value if not local_t2p_l1099_8ad209721c_4._state else local_t2p_l1099_8ad209721c_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_12730____e6549667d9, unit_51fda80c043a, unit_89aeb181ab20
    if not _linked_fn_chunk_react_mjs_t2p_call_12730____e6549667d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_b as unit_89aeb181ab20
        _linked_fn_chunk_react_mjs_t2p_call_12730____e6549667d9 = True
    try:
        value_6 = local_t2p_l1095_baf5403672_0
        value_7 = local_t2p_l1099_8ad209721c_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1096_5d05e007d6_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1097_e0f447ecb2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1098_5d247c8d0c_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1099_8ad209721c_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l1099_8ad209721c_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_89aeb181ab20.fn_chunk_react_mjs_t2p_fn_12730____72cd20aac0(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_13420____274f24d54d = False
def fn_chunk_react_mjs_t2p_fn_13420____274f24d54d(state, local_t2p_l1194_eb8a6869ea_0, local_t2p_l1195_3eea0226e0_1, local_t2p_l1196_a0afc2fcaa_2, local_t2p_l1197_7d28133d04_3, local_t2p_l1198_5d4ea10ee2_4, local_t2p_l1199_490996e109_5, local_t2p_l1200_450631a926_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_13420____274f24d54d"
    if not _by_value:
        local_t2p_l1194_eb8a6869ea_0 = local_t2p_l1194_eb8a6869ea_0._value if not local_t2p_l1194_eb8a6869ea_0._state else local_t2p_l1194_eb8a6869ea_0.get()
        local_t2p_l1199_490996e109_5 = local_t2p_l1199_490996e109_5._value if not local_t2p_l1199_490996e109_5._state else local_t2p_l1199_490996e109_5.get()
        local_t2p_l1200_450631a926_6 = local_t2p_l1200_450631a926_6._value if not local_t2p_l1200_450631a926_6._state else local_t2p_l1200_450631a926_6.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_13420____274f24d54d, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_13420____274f24d54d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_13420____274f24d54d = True
    try:
        value_8 = local_t2p_l1194_eb8a6869ea_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "H", True)
        local_t2p_l1201_bfcf2f5176_10 = value_10
        value_12 = local_t2p_l1201_bfcf2f5176_10
        value_13 = "useOptimistic"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l1202_1dbed34ea7_15 = value_15
        value_17 = local_t2p_l1201_bfcf2f5176_10
        value_18 = local_t2p_l1202_1dbed34ea7_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l1203_39f90e2dc3_19 = value_19
        value_21 = local_t2p_l1203_39f90e2dc3_19
        value_22 = local_t2p_l1201_bfcf2f5176_10
        value_23 = local_t2p_l1202_1dbed34ea7_15
        value_24 = local_t2p_l1199_490996e109_5
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1200_450631a926_6
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_25, value_27], 2)
        local_t2p_l1204_5d71d4aaad_28 = _Cell(value_28)
        value_30 = local_t2p_l1204_5d71d4aaad_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_31, True)
        value_33 = value_32
        return value_33
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_13651____36eb1aae6c = False
def fn_chunk_react_mjs_t2p_call_13651____36eb1aae6c(state, local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, local_t2p_l1239_e2d518f83b_2, local_t2p_l1240_56958605a0_3, local_t2p_l1241_07ee27cf61_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_13651____36eb1aae6c"
    if not _by_value:
        local_t2p_l1237_51684aa8a9_0 = local_t2p_l1237_51684aa8a9_0._value if not local_t2p_l1237_51684aa8a9_0._state else local_t2p_l1237_51684aa8a9_0.get()
        local_t2p_l1238_cfe46f1cdd_1 = local_t2p_l1238_cfe46f1cdd_1._value if not local_t2p_l1238_cfe46f1cdd_1._state else local_t2p_l1238_cfe46f1cdd_1.get()
        local_t2p_l1239_e2d518f83b_2 = local_t2p_l1239_e2d518f83b_2._value if not local_t2p_l1239_e2d518f83b_2._state else local_t2p_l1239_e2d518f83b_2.get()
        local_t2p_l1240_56958605a0_3 = local_t2p_l1240_56958605a0_3._value if not local_t2p_l1240_56958605a0_3._state else local_t2p_l1240_56958605a0_3.get()
        local_t2p_l1241_07ee27cf61_4 = local_t2p_l1241_07ee27cf61_4._value if not local_t2p_l1241_07ee27cf61_4._state else local_t2p_l1241_07ee27cf61_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_13651____36eb1aae6c, unit_51fda80c043a, unit_f7fbc2355203
    if not _linked_fn_chunk_react_mjs_t2p_call_13651____36eb1aae6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_7 as unit_f7fbc2355203
        _linked_fn_chunk_react_mjs_t2p_call_13651____36eb1aae6c = True
    try:
        value_6 = local_t2p_l1237_51684aa8a9_0
        value_7 = local_t2p_l1241_07ee27cf61_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1238_cfe46f1cdd_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1239_e2d518f83b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1240_56958605a0_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1241_07ee27cf61_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_f7fbc2355203.fn_chunk_react_mjs_t2p_fn_13651____92102c5219(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value
