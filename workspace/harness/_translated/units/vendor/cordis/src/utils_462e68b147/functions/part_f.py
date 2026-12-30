# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3 = False
def fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3"
    if not _by_value:
        local_t2p_l41_2e65edf862_3 = local_t2p_l41_2e65edf862_3._value if not local_t2p_l41_2e65edf862_3._state else local_t2p_l41_2e65edf862_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3 = True
    try:
        value_5 = local_t2p_l41_2e65edf862_3
        local_t2p_l42_cf6373f4d7_5 = value_5
        value_7 = local_t2p_l42_cf6373f4d7_5
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        if value_8:
            value_10 = local_t2p_l41_2e65edf862_3
            value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_10, True)
            value_12 = value_11
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
            value_14 = "object"
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_15, True)
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
            local_t2p_l43_afdf41e8b9_18 = value_18
            value_20 = local_t2p_l43_afdf41e8b9_18
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
            if value_21:
                value_23 = local_t2p_l43_afdf41e8b9_18
                value_22 = value_23
            else:
                value_24 = local_t2p_l41_2e65edf862_3
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_24, True)
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                value_28 = "function"
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_27, value_29, True)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                value_22 = value_32
            value_33 = value_22
            value_9 = value_33
        else:
            value_34 = local_t2p_l42_cf6373f4d7_5
            value_9 = value_34
        value_35 = value_9
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_createCallabl_f541691759 = False
def fn_vendor_cordis_src_utils_ts_createCallabl_f541691759(state, local_t2p_l157_50fb04dc1b_0, local_t2p_l158_d72a5b5a82_1, local_t2p_l159_6525af1b89_2, local_t2p_l160_dba3228c45_3, local_t2p_l161_56399994a4_4, local_t2p_l162_8080691cd2_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_createCallabl_f541691759"
    if not _by_value:
        local_t2p_l160_dba3228c45_3 = local_t2p_l160_dba3228c45_3._value if not local_t2p_l160_dba3228c45_3._state else local_t2p_l160_dba3228c45_3.get()
        local_t2p_l161_56399994a4_4 = local_t2p_l161_56399994a4_4._value if not local_t2p_l161_56399994a4_4._state else local_t2p_l161_56399994a4_4.get()
        local_t2p_l162_8080691cd2_5 = local_t2p_l162_8080691cd2_5._value if not local_t2p_l162_8080691cd2_5._state else local_t2p_l162_8080691cd2_5.get()
    global _linked_fn_vendor_cordis_src_utils_ts_createCallabl_f541691759, unit_51fda80c043a, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f0446fde00dd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_createCallabl_f541691759:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_6 as unit_f0446fde00dd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_createCallabl_f541691759 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", False, True)
        local_t2p_l163_2b47db7f96_7 = value_7
        value_9 = local_t2p_l163_2b47db7f96_7
        value_10 = local_t2p_l162_8080691cd2_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l163_2b47db7f96_7
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                return value_14(value_17, value_19)
            return _Function(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9, invoke, clone, state._function_code(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9), (state, capture0, capture1,))
        value_20 = value_14(value_11, value_13)
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "self", 0.0, "", True, True, value_20, True)
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_21, True)
        value_23 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_23, "defineProperty", "defineProperty", True)
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = local_t2p_l163_2b47db7f96_7
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = "name"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l160_dba3228c45_3
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_28, value_31, value_33], 3)
        local_t2p_l164_eedf7b2887_34 = _Cell(value_34)
        value_36 = local_t2p_l164_eedf7b2887_34
        value_37 = value_36
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_24, value_25, value_37, "defineProperty", True, True)
        value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l165_e9f40e69ab_39 = value_39
        value_41 = local_t2p_l165_e9f40e69ab_39
        value_42 = "setPrototypeOf"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
        local_t2p_l166_17780fbaaa_44 = value_44
        value_46 = local_t2p_l165_e9f40e69ab_39
        value_47 = local_t2p_l166_17780fbaaa_44
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
        local_t2p_l167_539316a31d_48 = value_48
        value_50 = local_t2p_l167_539316a31d_48
        value_51 = local_t2p_l165_e9f40e69ab_39
        value_52 = local_t2p_l166_17780fbaaa_44
        value_53 = local_t2p_l163_2b47db7f96_7
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l161_56399994a4_4
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_55, value_57], 2)
        local_t2p_l168_b0cb593167_58 = _Cell(value_58)
        value_60 = local_t2p_l168_b0cb593167_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_61, True)
        value_63 = value_62
        return value_63
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_64
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816 = False
def fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816(state) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816, unit_232313f05355, unit_2f7f16dcf2c4, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5b26a7a07153, unit_647b88bc90c4, unit_73e301235121, unit_7b3fe7ddb961, unit_80b983c76c91, unit_978244ecfe9e, unit_9c1b629d12e9, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e747652a7159, unit_f286ad9b615e, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_7 as unit_80b983c76c91
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_8 as unit_f286ad9b615e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816 = True
    try:
        value_1 = state.global_vendor_cordis_src_utils_ts_DisposableLis_39fe568ea7
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "DisposableList", False, True)
        local_t2p_l271_bf8de92c10_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l272_de3e04135b_4 = value_4
        value_6 = local_t2p_l271_bf8de92c10_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l272_de3e04135b_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "DisposableList", value_11, value_12, True)
        local_t2p_l273_599ca134c8_13 = value_13
        value_15 = local_t2p_l273_599ca134c8_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l274_814c01004e_16 = value_16
        value_18 = local_t2p_l274_814c01004e_16
        value_19 = local_t2p_l271_bf8de92c10_2
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_call_368__01c964f8cd(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_call_368__01c964f8cd, invoke, clone, state._function_code(unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_call_368__01c964f8cd), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_24, True)
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_18, "length", value_25, value_26, False, True)
        value_28 = local_t2p_l274_814c01004e_16
        value_29 = local_t2p_l271_bf8de92c10_2
        value_30 = _Cell(value_29)
        def value_31(capture0):
            def invoke(argument1, argument2):
                return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                return value_31(value_33)
            return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246), (state, capture0,))
        value_34 = value_31(value_30)
        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "push", 1.0, value_34, True)
        value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_28, "push", value_35, True)
        value_37 = local_t2p_l274_814c01004e_16
        value_38 = local_t2p_l271_bf8de92c10_2
        value_39 = _Cell(value_38)
        def value_40(capture0):
            def invoke(argument1, argument2):
                return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                return value_40(value_42)
            return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c), (state, capture0,))
        value_43 = value_40(value_39)
        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "delete", 1.0, value_43, True)
        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_37, "delete", value_44, True)
        value_46 = local_t2p_l274_814c01004e_16
        value_47 = local_t2p_l271_bf8de92c10_2
        value_48 = _Cell(value_47)
        def value_49(capture0):
            def invoke(argument1, argument2):
                return unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                return value_49(value_51)
            return _Function(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1, invoke, clone, state._function_code(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1), (state, capture0,))
        value_52 = value_49(value_48)
        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "clear", 0.0, value_52, True)
        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_46, "clear", value_53, True)
        value_55 = local_t2p_l274_814c01004e_16
        value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "iterator", True)
        value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_57, True)
        value_59 = local_t2p_l271_bf8de92c10_2
        value_60 = _Cell(value_59)
        def value_61(capture0):
            def invoke(argument1, argument2):
                return unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_62 = capture0._value if not capture0._state else capture0.get()
                value_63 = _Cell(value_62)
                return value_61(value_63)
            return _Function(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6, invoke, clone, state._function_code(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6), (state, capture0,))
        value_64 = value_61(value_60)
        value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 0.0, value_64, True)
        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_55, value_58, value_65, "method", True)
        value_67 = local_t2p_l274_814c01004e_16
        value_68 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l275_13f950b6f8_68 = value_68
        value_70 = local_t2p_l275_13f950b6f8_68
        value_71 = "for"
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
        value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_70, value_72, True)
        local_t2p_l276_55f02fefb6_73 = value_73
        value_75 = local_t2p_l275_13f950b6f8_68
        value_76 = local_t2p_l276_55f02fefb6_73
        value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_75, value_76, True)
        local_t2p_l277_0aa4415d08_77 = value_77
        value_79 = local_t2p_l277_0aa4415d08_77
        value_80 = local_t2p_l275_13f950b6f8_68
        value_81 = local_t2p_l276_55f02fefb6_73
        value_82 = "nodejs.util.inspect.custom"
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
        value_84 = _Cell(value_83)
        value_85 = _Vector([value_84], 1)
        local_t2p_l278_ed361bf816_85 = _Cell(value_85)
        value_87 = local_t2p_l278_ed361bf816_85
        value_88 = value_87
        value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_79, value_80, value_81, value_88, True)
        value_90 = value_89
        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_90, True)
        value_92 = local_t2p_l271_bf8de92c10_2
        value_93 = _Cell(value_92)
        def value_94(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_95 = capture0._value if not capture0._state else capture0.get()
                value_96 = _Cell(value_95)
                return value_94(value_96)
            return _Function(fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f, invoke, clone, state._function_code(fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f), (state, capture0,))
        value_97 = value_94(value_93)
        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 0.0, value_97, True)
        value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_67, value_91, value_98, "method", True)
        value_100 = local_t2p_l271_bf8de92c10_2
        value_101 = local_t2p_l273_599ca134c8_13
        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_101, True)
        value_103 = local_t2p_l273_599ca134c8_13
        value_104 = value_103
        value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_104, True)
        value_106 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_106 = value_106._value if not value_106._state else value_106.get()
        value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l279_6d31a1df08_107 = value_107
        value_109 = local_t2p_l279_6d31a1df08_107
        value_110 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l280_ccb2842d97_110 = value_110
        value_112 = local_t2p_l280_ccb2842d97_110
        value_113 = "for"
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_112, value_114, True)
        local_t2p_l281_864fd093f5_115 = value_115
        value_117 = local_t2p_l280_ccb2842d97_110
        value_118 = local_t2p_l281_864fd093f5_115
        value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_117, value_118, True)
        local_t2p_l282_eccd916f33_119 = value_119
        value_121 = local_t2p_l282_eccd916f33_119
        value_122 = local_t2p_l280_ccb2842d97_110
        value_123 = local_t2p_l281_864fd093f5_115
        value_124 = "cordis.shadow"
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
        value_126 = _Cell(value_125)
        value_127 = _Vector([value_126], 1)
        local_t2p_l283_a60f7df81f_127 = _Cell(value_127)
        value_129 = local_t2p_l283_a60f7df81f_127
        value_130 = value_129
        value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_121, value_122, value_123, value_130, True)
        value_132 = value_131
        value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_109, "shadow", value_132, True)
        value_134 = local_t2p_l279_6d31a1df08_107
        value_135 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l284_dfa7d30a39_135 = value_135
        value_137 = local_t2p_l284_dfa7d30a39_135
        value_138 = "for"
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
        value_140 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_137, value_139, True)
        local_t2p_l285_2425caa580_140 = value_140
        value_142 = local_t2p_l284_dfa7d30a39_135
        value_143 = local_t2p_l285_2425caa580_140
        value_144 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_142, value_143, True)
        local_t2p_l286_8dc26dbca8_144 = value_144
        value_146 = local_t2p_l286_8dc26dbca8_144
        value_147 = local_t2p_l284_dfa7d30a39_135
        value_148 = local_t2p_l285_2425caa580_140
        value_149 = "cordis.caller"
        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
        value_151 = _Cell(value_150)
        value_152 = _Vector([value_151], 1)
        local_t2p_l287_01dde00aec_152 = _Cell(value_152)
        value_154 = local_t2p_l287_01dde00aec_152
        value_155 = value_154
        value_156 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_146, value_147, value_148, value_155, True)
        value_157 = value_156
        value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_134, "caller", value_157, True)
        value_159 = local_t2p_l279_6d31a1df08_107
        value_160 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l288_8122bdc4d3_160 = value_160
        value_162 = local_t2p_l288_8122bdc4d3_160
        value_163 = "for"
        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
        value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_162, value_164, True)
        local_t2p_l289_4cb4af9464_165 = value_165
        value_167 = local_t2p_l288_8122bdc4d3_160
        value_168 = local_t2p_l289_4cb4af9464_165
        value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_167, value_168, True)
        local_t2p_l290_3751000242_169 = value_169
        value_171 = local_t2p_l290_3751000242_169
        value_172 = local_t2p_l288_8122bdc4d3_160
        value_173 = local_t2p_l289_4cb4af9464_165
        value_174 = "cordis.receiver"
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
        value_176 = _Cell(value_175)
        value_177 = _Vector([value_176], 1)
        local_t2p_l291_5809a249c8_177 = _Cell(value_177)
        value_179 = local_t2p_l291_5809a249c8_177
        value_180 = value_179
        value_181 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_171, value_172, value_173, value_180, True)
        value_182 = value_181
        value_183 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_159, "receiver", value_182, True)
        value_184 = local_t2p_l279_6d31a1df08_107
        value_185 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l292_88a9b18506_185 = value_185
        value_187 = local_t2p_l292_88a9b18506_185
        value_188 = "for"
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
        value_190 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_187, value_189, True)
        local_t2p_l293_f687b2b006_190 = value_190
        value_192 = local_t2p_l292_88a9b18506_185
        value_193 = local_t2p_l293_f687b2b006_190
        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_192, value_193, True)
        local_t2p_l294_45012bf809_194 = value_194
        value_196 = local_t2p_l294_45012bf809_194
        value_197 = local_t2p_l292_88a9b18506_185
        value_198 = local_t2p_l293_f687b2b006_190
        value_199 = "cordis.original"
        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
        value_201 = _Cell(value_200)
        value_202 = _Vector([value_201], 1)
        local_t2p_l295_2000fa4f39_202 = _Cell(value_202)
        value_204 = local_t2p_l295_2000fa4f39_202
        value_205 = value_204
        value_206 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_196, value_197, value_198, value_205, True)
        value_207 = value_206
        value_208 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_184, "original", value_207, True)
        value_209 = local_t2p_l279_6d31a1df08_107
        value_210 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l296_e9b6d1fa5b_210 = value_210
        value_212 = local_t2p_l296_e9b6d1fa5b_210
        value_213 = "for"
        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
        value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_212, value_214, True)
        local_t2p_l297_2848b409cc_215 = value_215
        value_217 = local_t2p_l296_e9b6d1fa5b_210
        value_218 = local_t2p_l297_2848b409cc_215
        value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_217, value_218, True)
        local_t2p_l298_485020c907_219 = value_219
        value_221 = local_t2p_l298_485020c907_219
        value_222 = local_t2p_l296_e9b6d1fa5b_210
        value_223 = local_t2p_l297_2848b409cc_215
        value_224 = "cordis.decorator"
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
        value_226 = _Cell(value_225)
        value_227 = _Vector([value_226], 1)
        local_t2p_l299_75376850f1_227 = _Cell(value_227)
        value_229 = local_t2p_l299_75376850f1_227
        value_230 = value_229
        value_231 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_221, value_222, value_223, value_230, True)
        value_232 = value_231
        value_233 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_209, "decorator", value_232, True)
        value_234 = local_t2p_l279_6d31a1df08_107
        value_235 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l300_5837fcac6d_235 = value_235
        value_237 = local_t2p_l300_5837fcac6d_235
        value_238 = "for"
        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
        value_240 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_237, value_239, True)
        local_t2p_l301_ffbfeb1fe0_240 = value_240
        value_242 = local_t2p_l300_5837fcac6d_235
        value_243 = local_t2p_l301_ffbfeb1fe0_240
        value_244 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_242, value_243, True)
        local_t2p_l302_10e8864d93_244 = value_244
        value_246 = local_t2p_l302_10e8864d93_244
        value_247 = local_t2p_l300_5837fcac6d_235
        value_248 = local_t2p_l301_ffbfeb1fe0_240
        value_249 = "cordis.initHooks"
        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
        value_251 = _Cell(value_250)
        value_252 = _Vector([value_251], 1)
        local_t2p_l303_3e82642130_252 = _Cell(value_252)
        value_254 = local_t2p_l303_3e82642130_252
        value_255 = value_254
        value_256 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_246, value_247, value_248, value_255, True)
        value_257 = value_256
        value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_234, "initHooks", value_257, True)
        value_259 = local_t2p_l279_6d31a1df08_107
        value_260 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l304_f7bf752b09_260 = value_260
        value_262 = local_t2p_l304_f7bf752b09_260
        value_263 = "for"
        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
        value_265 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_262, value_264, True)
        local_t2p_l305_b60955803d_265 = value_265
        value_267 = local_t2p_l304_f7bf752b09_260
        value_268 = local_t2p_l305_b60955803d_265
        value_269 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_267, value_268, True)
        local_t2p_l306_e215249c92_269 = value_269
        value_271 = local_t2p_l306_e215249c92_269
        value_272 = local_t2p_l304_f7bf752b09_260
        value_273 = local_t2p_l305_b60955803d_265
        value_274 = "cordis.checkProto"
        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
        value_276 = _Cell(value_275)
        value_277 = _Vector([value_276], 1)
        local_t2p_l307_165bfd6498_277 = _Cell(value_277)
        value_279 = local_t2p_l307_165bfd6498_277
        value_280 = value_279
        value_281 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_271, value_272, value_273, value_280, True)
        value_282 = value_281
        value_283 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_259, "checkProto", value_282, True)
        value_284 = local_t2p_l279_6d31a1df08_107
        value_285 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l308_3e54626ab3_285 = value_285
        value_287 = local_t2p_l308_3e54626ab3_285
        value_288 = "for"
        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
        value_290 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_287, value_289, True)
        local_t2p_l309_1a90556cb8_290 = value_290
        value_292 = local_t2p_l308_3e54626ab3_285
        value_293 = local_t2p_l309_1a90556cb8_290
        value_294 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_292, value_293, True)
        local_t2p_l310_3975a271aa_294 = value_294
        value_296 = local_t2p_l310_3975a271aa_294
        value_297 = local_t2p_l308_3e54626ab3_285
        value_298 = local_t2p_l309_1a90556cb8_290
        value_299 = "cordis.root"
        value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
        value_301 = _Cell(value_300)
        value_302 = _Vector([value_301], 1)
        local_t2p_l311_53ad2dc0e0_302 = _Cell(value_302)
        value_304 = local_t2p_l311_53ad2dc0e0_302
        value_305 = value_304
        value_306 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_296, value_297, value_298, value_305, True)
        value_307 = value_306
        value_308 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_284, "root", value_307, True)
        value_309 = local_t2p_l279_6d31a1df08_107
        value_310 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l312_ab6f8b126c_310 = value_310
        value_312 = local_t2p_l312_ab6f8b126c_310
        value_313 = "for"
        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
        value_315 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_312, value_314, True)
        local_t2p_l313_f74b5ddcdd_315 = value_315
        value_317 = local_t2p_l312_ab6f8b126c_310
        value_318 = local_t2p_l313_f74b5ddcdd_315
        value_319 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_317, value_318, True)
        local_t2p_l314_1c638b37ab_319 = value_319
        value_321 = local_t2p_l314_1c638b37ab_319
        value_322 = local_t2p_l312_ab6f8b126c_310
        value_323 = local_t2p_l313_f74b5ddcdd_315
        value_324 = "cordis.effect"
        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
        value_326 = _Cell(value_325)
        value_327 = _Vector([value_326], 1)
        local_t2p_l315_124c45f2b1_327 = _Cell(value_327)
        value_329 = local_t2p_l315_124c45f2b1_327
        value_330 = value_329
        value_331 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_321, value_322, value_323, value_330, True)
        value_332 = value_331
        value_333 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_309, "effect", value_332, True)
        value_334 = local_t2p_l279_6d31a1df08_107
        value_335 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l316_152145f1e3_335 = value_335
        value_337 = local_t2p_l316_152145f1e3_335
        value_338 = "for"
        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_338,))
        value_340 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_337, value_339, True)
        local_t2p_l317_421895d534_340 = value_340
        value_342 = local_t2p_l316_152145f1e3_335
        value_343 = local_t2p_l317_421895d534_340
        value_344 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_342, value_343, True)
        local_t2p_l318_9016ab678c_344 = value_344
        value_346 = local_t2p_l318_9016ab678c_344
        value_347 = local_t2p_l316_152145f1e3_335
        value_348 = local_t2p_l317_421895d534_340
        value_349 = "cordis.filter"
        value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_349,))
        value_351 = _Cell(value_350)
        value_352 = _Vector([value_351], 1)
        local_t2p_l319_55f9447d0a_352 = _Cell(value_352)
        value_354 = local_t2p_l319_55f9447d0a_352
        value_355 = value_354
        value_356 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_346, value_347, value_348, value_355, True)
        value_357 = value_356
        value_358 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_334, "filter", value_357, True)
        value_359 = local_t2p_l279_6d31a1df08_107
        value_360 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l320_011cf9de93_360 = value_360
        value_362 = local_t2p_l320_011cf9de93_360
        value_363 = "for"
        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_363,))
        value_365 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_362, value_364, True)
        local_t2p_l321_fbd27d887b_365 = value_365
        value_367 = local_t2p_l320_011cf9de93_360
        value_368 = local_t2p_l321_fbd27d887b_365
        value_369 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_367, value_368, True)
        local_t2p_l322_de35ee4485_369 = value_369
        value_371 = local_t2p_l322_de35ee4485_369
        value_372 = local_t2p_l320_011cf9de93_360
        value_373 = local_t2p_l321_fbd27d887b_365
        value_374 = "cordis.isolate"
        value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_374,))
        value_376 = _Cell(value_375)
        value_377 = _Vector([value_376], 1)
        local_t2p_l323_ed570822ba_377 = _Cell(value_377)
        value_379 = local_t2p_l323_ed570822ba_377
        value_380 = value_379
        value_381 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_371, value_372, value_373, value_380, True)
        value_382 = value_381
        value_383 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_359, "isolate", value_382, True)
        value_384 = local_t2p_l279_6d31a1df08_107
        value_385 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l324_b4cf9a5979_385 = value_385
        value_387 = local_t2p_l324_b4cf9a5979_385
        value_388 = "for"
        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_388,))
        value_390 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_387, value_389, True)
        local_t2p_l325_70cef00322_390 = value_390
        value_392 = local_t2p_l324_b4cf9a5979_385
        value_393 = local_t2p_l325_70cef00322_390
        value_394 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_392, value_393, True)
        local_t2p_l326_c078a6d1d4_394 = value_394
        value_396 = local_t2p_l326_c078a6d1d4_394
        value_397 = local_t2p_l324_b4cf9a5979_385
        value_398 = local_t2p_l325_70cef00322_390
        value_399 = "cordis.intercept"
        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_399,))
        value_401 = _Cell(value_400)
        value_402 = _Vector([value_401], 1)
        local_t2p_l327_e6eb69a503_402 = _Cell(value_402)
        value_404 = local_t2p_l327_e6eb69a503_402
        value_405 = value_404
        value_406 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_396, value_397, value_398, value_405, True)
        value_407 = value_406
        value_408 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_384, "intercept", value_407, True)
        value_409 = local_t2p_l279_6d31a1df08_107
        value_410 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l328_670452ffce_410 = value_410
        value_412 = local_t2p_l328_670452ffce_410
        value_413 = "for"
        value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
        value_415 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_412, value_414, True)
        local_t2p_l329_66e44cccec_415 = value_415
        value_417 = local_t2p_l328_670452ffce_410
        value_418 = local_t2p_l329_66e44cccec_415
        value_419 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_417, value_418, True)
        local_t2p_l330_a7a556d2e6_419 = value_419
        value_421 = local_t2p_l330_a7a556d2e6_419
        value_422 = local_t2p_l328_670452ffce_410
        value_423 = local_t2p_l329_66e44cccec_415
        value_424 = "cordis.init"
        value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_424,))
        value_426 = _Cell(value_425)
        value_427 = _Vector([value_426], 1)
        local_t2p_l331_04a0b96ad3_427 = _Cell(value_427)
        value_429 = local_t2p_l331_04a0b96ad3_427
        value_430 = value_429
        value_431 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_421, value_422, value_423, value_430, True)
        value_432 = value_431
        value_433 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_409, "init", value_432, True)
        value_434 = local_t2p_l279_6d31a1df08_107
        value_435 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l332_2e8e5cea2c_435 = value_435
        value_437 = local_t2p_l332_2e8e5cea2c_435
        value_438 = "for"
        value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_438,))
        value_440 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_437, value_439, True)
        local_t2p_l333_c4a0bbdee7_440 = value_440
        value_442 = local_t2p_l332_2e8e5cea2c_435
        value_443 = local_t2p_l333_c4a0bbdee7_440
        value_444 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_442, value_443, True)
        local_t2p_l334_b526001ead_444 = value_444
        value_446 = local_t2p_l334_b526001ead_444
        value_447 = local_t2p_l332_2e8e5cea2c_435
        value_448 = local_t2p_l333_c4a0bbdee7_440
        value_449 = "cordis.check"
        value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
        value_451 = _Cell(value_450)
        value_452 = _Vector([value_451], 1)
        local_t2p_l335_a902c26e78_452 = _Cell(value_452)
        value_454 = local_t2p_l335_a902c26e78_452
        value_455 = value_454
        value_456 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_446, value_447, value_448, value_455, True)
        value_457 = value_456
        value_458 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_434, "check", value_457, True)
        value_459 = local_t2p_l279_6d31a1df08_107
        value_460 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l336_38fbb941ca_460 = value_460
        value_462 = local_t2p_l336_38fbb941ca_460
        value_463 = "for"
        value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_463,))
        value_465 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_462, value_464, True)
        local_t2p_l337_e2a8cb9c5b_465 = value_465
        value_467 = local_t2p_l336_38fbb941ca_460
        value_468 = local_t2p_l337_e2a8cb9c5b_465
        value_469 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_467, value_468, True)
        local_t2p_l338_73e917c1d2_469 = value_469
        value_471 = local_t2p_l338_73e917c1d2_469
        value_472 = local_t2p_l336_38fbb941ca_460
        value_473 = local_t2p_l337_e2a8cb9c5b_465
        value_474 = "cordis.invoke"
        value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_474,))
        value_476 = _Cell(value_475)
        value_477 = _Vector([value_476], 1)
        local_t2p_l339_697156627f_477 = _Cell(value_477)
        value_479 = local_t2p_l339_697156627f_477
        value_480 = value_479
        value_481 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_471, value_472, value_473, value_480, True)
        value_482 = value_481
        value_483 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_459, "invoke", value_482, True)
        value_484 = local_t2p_l279_6d31a1df08_107
        value_485 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l340_8671252379_485 = value_485
        value_487 = local_t2p_l340_8671252379_485
        value_488 = "for"
        value_489 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_488,))
        value_490 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_487, value_489, True)
        local_t2p_l341_e05c5baa67_490 = value_490
        value_492 = local_t2p_l340_8671252379_485
        value_493 = local_t2p_l341_e05c5baa67_490
        value_494 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_492, value_493, True)
        local_t2p_l342_b343c6b969_494 = value_494
        value_496 = local_t2p_l342_b343c6b969_494
        value_497 = local_t2p_l340_8671252379_485
        value_498 = local_t2p_l341_e05c5baa67_490
        value_499 = "cordis.metadata"
        value_500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_499,))
        value_501 = _Cell(value_500)
        value_502 = _Vector([value_501], 1)
        local_t2p_l343_a5205c3b57_502 = _Cell(value_502)
        value_504 = local_t2p_l343_a5205c3b57_502
        value_505 = value_504
        value_506 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_496, value_497, value_498, value_505, True)
        value_507 = value_506
        value_508 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_484, "metadata", value_507, True)
        value_509 = local_t2p_l279_6d31a1df08_107
        value_510 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l344_14dfc5db96_510 = value_510
        value_512 = local_t2p_l344_14dfc5db96_510
        value_513 = "for"
        value_514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_513,))
        value_515 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_512, value_514, True)
        local_t2p_l345_3f7dd99a61_515 = value_515
        value_517 = local_t2p_l344_14dfc5db96_510
        value_518 = local_t2p_l345_3f7dd99a61_515
        value_519 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_517, value_518, True)
        local_t2p_l346_6915abd1f2_519 = value_519
        value_521 = local_t2p_l346_6915abd1f2_519
        value_522 = local_t2p_l344_14dfc5db96_510
        value_523 = local_t2p_l345_3f7dd99a61_515
        value_524 = "cordis.extend"
        value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_524,))
        value_526 = _Cell(value_525)
        value_527 = _Vector([value_526], 1)
        local_t2p_l347_8684e3be51_527 = _Cell(value_527)
        value_529 = local_t2p_l347_8684e3be51_527
        value_530 = value_529
        value_531 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_521, value_522, value_523, value_530, True)
        value_532 = value_531
        value_533 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_509, "extend", value_532, True)
        value_534 = local_t2p_l279_6d31a1df08_107
        value_535 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l348_5ae7dcd2e8_535 = value_535
        value_537 = local_t2p_l348_5ae7dcd2e8_535
        value_538 = "for"
        value_539 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_538,))
        value_540 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_537, value_539, True)
        local_t2p_l349_5e2d6d5316_540 = value_540
        value_542 = local_t2p_l348_5ae7dcd2e8_535
        value_543 = local_t2p_l349_5e2d6d5316_540
        value_544 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_542, value_543, True)
        local_t2p_l350_8dda48208b_544 = value_544
        value_546 = local_t2p_l350_8dda48208b_544
        value_547 = local_t2p_l348_5ae7dcd2e8_535
        value_548 = local_t2p_l349_5e2d6d5316_540
        value_549 = "cordis.tracker"
        value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_549,))
        value_551 = _Cell(value_550)
        value_552 = _Vector([value_551], 1)
        local_t2p_l351_b2d5fd1391_552 = _Cell(value_552)
        value_554 = local_t2p_l351_b2d5fd1391_552
        value_555 = value_554
        value_556 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_546, value_547, value_548, value_555, True)
        value_557 = value_556
        value_558 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_534, "tracker", value_557, True)
        value_559 = local_t2p_l279_6d31a1df08_107
        value_560 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l352_a99d0414e6_560 = value_560
        value_562 = local_t2p_l352_a99d0414e6_560
        value_563 = "for"
        value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_563,))
        value_565 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_562, value_564, True)
        local_t2p_l353_e7ab0aad91_565 = value_565
        value_567 = local_t2p_l352_a99d0414e6_560
        value_568 = local_t2p_l353_e7ab0aad91_565
        value_569 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_567, value_568, True)
        local_t2p_l354_3cc7795cc5_569 = value_569
        value_571 = local_t2p_l354_3cc7795cc5_569
        value_572 = local_t2p_l352_a99d0414e6_560
        value_573 = local_t2p_l353_e7ab0aad91_565
        value_574 = "cordis.mergeIntercept"
        value_575 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_574,))
        value_576 = _Cell(value_575)
        value_577 = _Vector([value_576], 1)
        local_t2p_l355_f589554cb5_577 = _Cell(value_577)
        value_579 = local_t2p_l355_f589554cb5_577
        value_580 = value_579
        value_581 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_571, value_572, value_573, value_580, True)
        value_582 = value_581
        value_583 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_559, "mergeIntercept", value_582, True)
        value_584 = local_t2p_l279_6d31a1df08_107
        value_585 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l356_bd67c8ae33_585 = value_585
        value_587 = local_t2p_l356_bd67c8ae33_585
        value_588 = "for"
        value_589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_588,))
        value_590 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_587, value_589, True)
        local_t2p_l357_942e417ea2_590 = value_590
        value_592 = local_t2p_l356_bd67c8ae33_585
        value_593 = local_t2p_l357_942e417ea2_590
        value_594 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_592, value_593, True)
        local_t2p_l358_0a0b7adb78_594 = value_594
        value_596 = local_t2p_l358_0a0b7adb78_594
        value_597 = local_t2p_l356_bd67c8ae33_585
        value_598 = local_t2p_l357_942e417ea2_590
        value_599 = "cordis.resolveIntercept"
        value_600 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_599,))
        value_601 = _Cell(value_600)
        value_602 = _Vector([value_601], 1)
        local_t2p_l359_4d42653e51_602 = _Cell(value_602)
        value_604 = local_t2p_l359_4d42653e51_602
        value_605 = value_604
        value_606 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_596, value_597, value_598, value_605, True)
        value_607 = value_606
        value_608 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_584, "resolveIntercept", value_607, True)
        value_609 = local_t2p_l279_6d31a1df08_107
        value_610 = value_609
        value_611 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_610, True)
        value_612 = state.global_vendor_cordis_src_utils_ts_GeneratorFunc_9f15a4c321
        value_612 = value_612._value if not value_612._state else value_612.get()
        def value_613():
            def invoke(argument0, argument1, argument2):
                return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
            def clone():
                return value_613()
            return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866), (state, ))
        value_614 = value_613()
        value_615 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, "", "", value_614, True)
        value_616 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_615, "constructor", True)
        value_617 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_612, value_616, True)
        value_618 = state.global_vendor_cordis_src_utils_ts_AsyncGenerato_56857a01f8
        value_618 = value_618._value if not value_618._state else value_618.get()
        value_619 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042(state, "", "", True, True)
        value_620 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_619, "constructor", True)
        value_621 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_618, value_620, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df = False
def fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, local_t2p_l406_d8306e591d_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df"
    if not _by_value:
        local_t2p_l405_1e5446f27f_1 = local_t2p_l405_1e5446f27f_1._value if not local_t2p_l405_1e5446f27f_1._state else local_t2p_l405_1e5446f27f_1.get()
        local_t2p_l406_d8306e591d_2 = local_t2p_l406_d8306e591d_2._value if not local_t2p_l406_d8306e591d_2._state else local_t2p_l406_d8306e591d_2.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sn", False, True)
        local_t2p_l407_abe4c55afc_4 = value_4
        value_6 = local_t2p_l407_abe4c55afc_4
        value_7 = local_t2p_l405_1e5446f27f_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "weak", True)
        local_t2p_l408_0278637f05_8 = value_8
        value_10 = local_t2p_l408_0278637f05_8
        value_11 = "get"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l409_9f61996219_13 = value_13
        value_15 = local_t2p_l408_0278637f05_8
        value_16 = local_t2p_l409_9f61996219_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l410_988862de5b_17 = value_17
        value_19 = local_t2p_l410_988862de5b_17
        value_20 = local_t2p_l408_0278637f05_8
        value_21 = local_t2p_l409_9f61996219_13
        value_22 = local_t2p_l406_d8306e591d_2
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l411_d1da75cbbd_24 = _Cell(value_24)
        value_26 = local_t2p_l411_d1da75cbbd_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_27, True)
        value_29 = value_28
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_29, True)
        value_31 = local_t2p_l407_abe4c55afc_4
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        value_34 = not (value_33)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_38 = False
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
            return value_39
        else:
            pass
        value_40 = local_t2p_l405_1e5446f27f_1
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "map", True)
        local_t2p_l412_d6f2a82f83_41 = value_41
        value_43 = local_t2p_l412_d6f2a82f83_41
        value_44 = "delete"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
        local_t2p_l413_db0194291d_46 = value_46
        value_48 = local_t2p_l412_d6f2a82f83_41
        value_49 = local_t2p_l413_db0194291d_46
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
        local_t2p_l414_2e85eb511f_50 = value_50
        value_52 = local_t2p_l414_2e85eb511f_50
        value_53 = local_t2p_l412_d6f2a82f83_41
        value_54 = local_t2p_l413_db0194291d_46
        value_55 = local_t2p_l407_abe4c55afc_4
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l415_301f0c8f2d_58 = _Cell(value_58)
        value_60 = local_t2p_l415_301f0c8f2d_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_61, True)
        value_63 = value_62
        return value_63
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_64
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f = False
def fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f(state, local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1, local_t2p_l452_bb5b1c697e_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f"
    if not _by_value:
        local_t2p_l450_ac16e4845a_0 = local_t2p_l450_ac16e4845a_0._value if not local_t2p_l450_ac16e4845a_0._state else local_t2p_l450_ac16e4845a_0.get()
        local_t2p_l451_be64301109_1 = local_t2p_l451_be64301109_1._value if not local_t2p_l451_be64301109_1._state else local_t2p_l451_be64301109_1.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f, unit_647b88bc90c4
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f = True
    try:
        value_4 = local_t2p_l450_ac16e4845a_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l451_be64301109_1
        value_7 = unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7 = False
def fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7(state, local_t2p_l462_8dbc4a143e_0, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7"
    if not _by_value:
        local_t2p_l462_8dbc4a143e_0 = local_t2p_l462_8dbc4a143e_0._value if not local_t2p_l462_8dbc4a143e_0._state else local_t2p_l462_8dbc4a143e_0.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7 = True
    try:
        value_2 = local_t2p_l462_8dbc4a143e_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9(state, local_t2p_l616_95e6760c10_0, local_t2p_l617_d121c3d9aa_1, local_t2p_l618_d76d2823e2_2, local_t2p_l619_1075a75d17_3, local_t2p_l620_e3a4465859_4, local_t2p_l621_978a7447ec_5, local_t2p_l622_45ac3b43a3_6, local_t2p_l623_9ee99d117b_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9"
    if not _by_value:
        local_t2p_l616_95e6760c10_0 = local_t2p_l616_95e6760c10_0._value if not local_t2p_l616_95e6760c10_0._state else local_t2p_l616_95e6760c10_0.get()
        local_t2p_l617_d121c3d9aa_1 = local_t2p_l617_d121c3d9aa_1._value if not local_t2p_l617_d121c3d9aa_1._state else local_t2p_l617_d121c3d9aa_1.get()
        local_t2p_l618_d76d2823e2_2 = local_t2p_l618_d76d2823e2_2._value if not local_t2p_l618_d76d2823e2_2._state else local_t2p_l618_d76d2823e2_2.get()
        local_t2p_l619_1075a75d17_3 = local_t2p_l619_1075a75d17_3._value if not local_t2p_l619_1075a75d17_3._state else local_t2p_l619_1075a75d17_3.get()
        local_t2p_l620_e3a4465859_4 = local_t2p_l620_e3a4465859_4._value if not local_t2p_l620_e3a4465859_4._state else local_t2p_l620_e3a4465859_4.get()
        local_t2p_l621_978a7447ec_5 = local_t2p_l621_978a7447ec_5._value if not local_t2p_l621_978a7447ec_5._state else local_t2p_l621_978a7447ec_5.get()
        local_t2p_l623_9ee99d117b_7 = local_t2p_l623_9ee99d117b_7._value if not local_t2p_l623_9ee99d117b_7._state else local_t2p_l623_9ee99d117b_7.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9, unit_51fda80c043a, unit_647b88bc90c4
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9 = True
    try:
        value_9 = local_t2p_l616_95e6760c10_0
        value_10 = local_t2p_l617_d121c3d9aa_1
        value_11 = local_t2p_l618_d76d2823e2_2
        value_12 = local_t2p_l619_1075a75d17_3
        value_13 = local_t2p_l623_9ee99d117b_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l620_e3a4465859_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l621_978a7447ec_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l623_9ee99d117b_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l623_9ee99d117b_7
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = local_t2p_l623_9ee99d117b_7
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 2.0, True)
        value_25 = unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value
