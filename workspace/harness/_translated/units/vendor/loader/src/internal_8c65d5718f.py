# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_internal_ts_t2p_module_0175f6d4aa = False
def fn_vendor_loader_src_internal_ts_t2p_module_0175f6d4aa(state) -> None:
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_module_0175f6d4aa"
    global _linked_fn_vendor_loader_src_internal_ts_t2p_module_0175f6d4aa, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_module_0175f6d4aa:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_internal_ts_t2p_module_0175f6d4aa = True
    try:
        value_1 = state.global_vendor_loader_src_internal_ts_ModuleLoad_cff1e4d5cd
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe(state, value_1, True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "requireInternal", True, True)
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = local_t2p_l2_2f5406a576_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_7, True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_cachedLoader", True, True)
        local_t2p_l3_4724bf89c3_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fromInternal", True, True)
        local_t2p_l4_683efe3e44_11 = value_11
        value_13 = local_t2p_l4_683efe3e44_11
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_14, True)
        value_16 = local_t2p_l2_2f5406a576_4
        def value_17():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_loader_src_internal_ts_t2p_call_4_2d29ea1bd9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_17()
            return _Function(fn_vendor_loader_src_internal_ts_t2p_call_4_2d29ea1bd9, invoke, clone, state._function_code(fn_vendor_loader_src_internal_ts_t2p_call_4_2d29ea1bd9), (state, ))
        value_18 = value_17()
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "requireInternal", 1.0, "", True, True, value_18, True)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_16, value_19, True)
        value_21 = local_t2p_l4_683efe3e44_11
        value_22 = local_t2p_l3_4724bf89c3_9
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l2_2f5406a576_4
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_loader_src_internal_ts_t2p_call_5_ef97e30a6b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _Cell(value_29)
                return value_26(value_28, value_30)
            return _Function(fn_vendor_loader_src_internal_ts_t2p_call_5_ef97e30a6b, invoke, clone, state._function_code(fn_vendor_loader_src_internal_ts_t2p_call_5_ef97e30a6b), (state, capture0, capture1,))
        value_31 = value_26(value_23, value_25)
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "fromInternal", 0.0, "", True, True, value_31, True)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_21, value_32, True)
        value_34 = local_t2p_l3_4724bf89c3_9
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_35, True)
        value_37 = local_t2p_l1_135d58562b_2
        value_38 = local_t2p_l4_683efe3e44_11
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_37, "fromInternal", value_39, True)
        value_41 = local_t2p_l1_135d58562b_2
        value_42 = value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_internal_ts_t2p_module_461daa5ef6 = False
def fn_vendor_loader_src_internal_ts_t2p_module_461daa5ef6(state):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_module_461daa5ef6"
    global _linked_fn_vendor_loader_src_internal_ts_t2p_module_461daa5ef6, unit_1f76fb9e9aca
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_module_461daa5ef6:
        from harness._translated.units.apps.web.src import node_module_stub_5666e52859 as unit_1f76fb9e9aca
        _linked_fn_vendor_loader_src_internal_ts_t2p_module_461daa5ef6 = True
    try:
        value_1 = state.global_apps_web_src_node_module_stub_ts_t2p_mod_23aab808b9
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l5_b0cb50bf84_3 = _Cell(value_3)
        value_5 = local_t2p_l5_b0cb50bf84_3
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_internal_ts_t2p_module_63d56c3a82 = False
def fn_vendor_loader_src_internal_ts_t2p_module_63d56c3a82(state) -> None:
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_module_63d56c3a82"
    global _linked_fn_vendor_loader_src_internal_ts_t2p_module_63d56c3a82, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_module_63d56c3a82:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_internal_ts_t2p_module_63d56c3a82 = True
    try:
        value_1 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_internal_ts_t2p_module_41e177bc92 = False
def fn_vendor_loader_src_internal_ts_t2p_module_41e177bc92(state):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_module_41e177bc92"
    global _linked_fn_vendor_loader_src_internal_ts_t2p_module_41e177bc92, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_module_41e177bc92:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_internal_ts_t2p_module_41e177bc92 = True
    try:
        value_1 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_loader_src_internal_ts_t2p_export_fea413e9ab(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_loader_src_internal_ts_t2p_export_fea413e9ab, invoke, clone, state._function_code(fn_vendor_loader_src_internal_ts_t2p_export_fea413e9ab), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "ModuleLoader", value_1, "ModuleLoader_4172", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l6_67104717c4_6 = _Cell(value_6)
        value_8 = local_t2p_l6_67104717c4_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_internal_ts_t2p_module_afe86c1c4b = False
def fn_vendor_loader_src_internal_ts_t2p_module_afe86c1c4b(state):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_module_afe86c1c4b"
    global _linked_fn_vendor_loader_src_internal_ts_t2p_module_afe86c1c4b, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_module_afe86c1c4b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_internal_ts_t2p_module_afe86c1c4b = True
    try:
        def value_1():
            def invoke():
                return fn_vendor_loader_src_internal_ts_t2p_module_fbaee9be46(state)
            def clone():
                return value_1()
            return _Function(fn_vendor_loader_src_internal_ts_t2p_module_fbaee9be46, invoke, clone, state._function_code(fn_vendor_loader_src_internal_ts_t2p_module_fbaee9be46), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "createRequire", "node:module", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l7_cf2c831fd4_5 = _Cell(value_5)
        value_7 = local_t2p_l7_cf2c831fd4_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_internal_ts_t2p_module_fbaee9be46 = False
def fn_vendor_loader_src_internal_ts_t2p_module_fbaee9be46(state):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_module_fbaee9be46"
    global _linked_fn_vendor_loader_src_internal_ts_t2p_module_fbaee9be46, unit_1f76fb9e9aca
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_module_fbaee9be46:
        from harness._translated.units.apps.web.src import node_module_stub_5666e52859 as unit_1f76fb9e9aca
        _linked_fn_vendor_loader_src_internal_ts_t2p_module_fbaee9be46 = True
    _leaf_result = None
    value_1 = state.global_apps_web_src_node_module_stub_ts_t2p_mod_23aab808b9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_vendor_loader_src_internal_ts_t2p_module_394a6d91fb(state):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_module_394a6d91fb"
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_internal_ts_t2p_fn_423_9580fa0e85 = False
def fn_vendor_loader_src_internal_ts_t2p_fn_423_9580fa0e85(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_fn_423_9580fa0e85"
    if not _by_value:
        local_t2p_l12_ce5cecb714_4 = local_t2p_l12_ce5cecb714_4._value if not local_t2p_l12_ce5cecb714_4._state else local_t2p_l12_ce5cecb714_4.get()
    global _linked_fn_vendor_loader_src_internal_ts_t2p_fn_423_9580fa0e85, unit_1f76fb9e9aca, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_fn_423_9580fa0e85:
        from harness._translated.units.apps.web.src import node_module_stub_5666e52859 as unit_1f76fb9e9aca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_internal_ts_t2p_fn_423_9580fa0e85 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "require", False, True)
        local_t2p_l13_7c5e0b83ce_6 = value_6
        value_8 = local_t2p_l13_7c5e0b83ce_6
        value_9 = state.global_apps_web_src_node_module_stub_ts_t2p_mod_23aab808b9
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, "createRequire", "createRequire", True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_12, "vendor/loader/src/internal.ts", True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "url", True)
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_15], 1)
        local_t2p_l14_1e0578a88a_16 = _Cell(value_16)
        value_18 = local_t2p_l14_1e0578a88a_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_19, "createRequire", True, True)
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_20, True)
        value_22 = state.global_vendor_loader_src_internal_ts_t2p_build__8b679327fa
        value_22 = value_22._value if not value_22._state else value_22.get()
        local_t2p_l15_c11a0aeb31_22 = value_22
        value_24 = local_t2p_l15_c11a0aeb31_22
        value_25 = "includes"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_24, value_26, True)
        local_t2p_l16_0ee134e0ea_27 = value_27
        value_29 = local_t2p_l15_c11a0aeb31_22
        value_30 = local_t2p_l16_0ee134e0ea_27
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_29, value_30, True)
        local_t2p_l17_abcbcd630c_31 = value_31
        value_33 = local_t2p_l17_abcbcd630c_31
        value_34 = local_t2p_l15_c11a0aeb31_22
        value_35 = local_t2p_l16_0ee134e0ea_27
        value_36 = "--expose-internals"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l18_8601e4b9fd_39 = _Cell(value_39)
        value_41 = local_t2p_l18_8601e4b9fd_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_34, value_35, value_42, True)
        value_44 = value_43
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
        if value_45:
            value_46 = None
            try:
                try:
                    value_48 = local_t2p_l13_7c5e0b83ce_6
                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_51 = local_t2p_l12_ce5cecb714_4
                    value_52 = _Cell(value_51)
                    value_53 = _Vector([value_52], 1)
                    local_t2p_l19_4c1a73dcb3_53 = _Cell(value_53)
                    value_55 = local_t2p_l19_4c1a73dcb3_53
                    value_56 = value_55
                    value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_50, value_56, "require", True, True)
                    raise _Return(value_57)
                except _Thrown as value_47:
                    if value_47.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l20_414de710bd_57 = _Cell(value_47.value)
                    else:
                        raise
            except BaseException as value_47:
                value_46 = value_47
            if not isinstance(value_46, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_46):
                        pass
                except BaseException as value_47:
                    value_46 = value_47
            if value_46 is not None:
                raise value_46
        else:
            pass
        value_59 = None
        try:
            try:
                value_61 = local_t2p_l13_7c5e0b83ce_6
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_64 = "node-addon-require-builtin"
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                value_66 = _Cell(value_65)
                value_67 = _Vector([value_66], 1)
                local_t2p_l21_5df930dc86_67 = _Cell(value_67)
                value_69 = local_t2p_l21_5df930dc86_67
                value_70 = value_69
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_62, value_63, value_70, "require", True, True)
                local_t2p_l22_ac72df1520_71 = value_71
                value_73 = local_t2p_l22_ac72df1520_71
                value_74 = "requireBuiltin"
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_73, value_75, True)
                local_t2p_l23_70c7383ef8_76 = value_76
                value_78 = local_t2p_l22_ac72df1520_71
                value_79 = local_t2p_l23_70c7383ef8_76
                value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_78, value_79, True)
                local_t2p_l24_80c640f929_80 = value_80
                value_82 = local_t2p_l24_80c640f929_80
                value_83 = local_t2p_l22_ac72df1520_71
                value_84 = local_t2p_l23_70c7383ef8_76
                value_85 = local_t2p_l12_ce5cecb714_4
                value_86 = _Cell(value_85)
                value_87 = _Vector([value_86], 1)
                local_t2p_l25_e68f9c066f_87 = _Cell(value_87)
                value_89 = local_t2p_l25_e68f9c066f_87
                value_90 = value_89
                value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_82, value_83, value_84, value_90, True)
                value_92 = value_91
                raise _Return(value_92)
            except _Thrown as value_60:
                if value_60.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l26_3953cfda15_92 = _Cell(value_60.value)
                else:
                    raise
        except BaseException as value_60:
            value_59 = value_60
        if not isinstance(value_59, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_59):
                    pass
            except BaseException as value_60:
                value_59 = value_60
        if value_59 is not None:
            raise value_59
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_94)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_internal_ts_t2p_call_4_2d29ea1bd9 = False
def fn_vendor_loader_src_internal_ts_t2p_call_4_2d29ea1bd9(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_call_4_2d29ea1bd9"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
        local_t2p_l28_fa5f01525c_1 = local_t2p_l28_fa5f01525c_1._value if not local_t2p_l28_fa5f01525c_1._state else local_t2p_l28_fa5f01525c_1.get()
        local_t2p_l29_4c5d1997b2_2 = local_t2p_l29_4c5d1997b2_2._value if not local_t2p_l29_4c5d1997b2_2._state else local_t2p_l29_4c5d1997b2_2.get()
        local_t2p_l30_f4b3324412_3 = local_t2p_l30_f4b3324412_3._value if not local_t2p_l30_f4b3324412_3._state else local_t2p_l30_f4b3324412_3.get()
    global _linked_fn_vendor_loader_src_internal_ts_t2p_call_4_2d29ea1bd9, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_call_4_2d29ea1bd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_internal_ts_t2p_call_4_2d29ea1bd9 = True
    try:
        value_5 = local_t2p_l30_f4b3324412_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l27_bbe1d21ecf_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l28_fa5f01525c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l29_4c5d1997b2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l30_f4b3324412_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_vendor_loader_src_internal_ts_t2p_fn_423_9580fa0e85(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_internal_ts_t2p_fn_521_46ed009a01 = False
def fn_vendor_loader_src_internal_ts_t2p_fn_521_46ed009a01(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, local_t2p_l36_817f2a98e4_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_fn_521_46ed009a01"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
    global _linked_fn_vendor_loader_src_internal_ts_t2p_fn_521_46ed009a01, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_fn_521_46ed009a01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_internal_ts_t2p_fn_521_46ed009a01 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "major", False, True)
        local_t2p_l37_91a9f6584d_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "raw", False, True)
        local_t2p_l38_1ba6fabe56_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "version", False, True)
        local_t2p_l39_f5e4bdac94_11 = value_11
        value_13 = local_t2p_l31_c45a39a612_0
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = local_t2p_l31_c45a39a612_0
            value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
            raise _Return(value_17)
        else:
            pass
        value_18 = "0.0.0"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        local_t2p_l40_8779ef86a9_19 = value_19
        value_21 = local_t2p_l40_8779ef86a9_19
        value_22 = "split"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l41_2e65edf862_24 = value_24
        value_26 = local_t2p_l40_8779ef86a9_19
        value_27 = local_t2p_l41_2e65edf862_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l42_cf6373f4d7_28 = value_28
        value_30 = local_t2p_l42_cf6373f4d7_28
        value_31 = local_t2p_l40_8779ef86a9_19
        value_32 = local_t2p_l41_2e65edf862_24
        value_33 = "."
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l43_afdf41e8b9_36 = _Cell(value_36)
        value_38 = local_t2p_l43_afdf41e8b9_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_39, True)
        value_41 = value_40
        local_t2p_l44_98e87f3811_41 = value_41
        value_43 = local_t2p_l44_98e87f3811_41
        value_44 = "map"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
        local_t2p_l45_43479e4ff3_46 = value_46
        value_48 = local_t2p_l44_98e87f3811_41
        value_49 = local_t2p_l45_43479e4ff3_46
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
        local_t2p_l46_1d7e83e9bb_50 = value_50
        value_52 = local_t2p_l46_1d7e83e9bb_50
        value_53 = local_t2p_l44_98e87f3811_41
        value_54 = local_t2p_l45_43479e4ff3_46
        value_55 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_56], 1)
        local_t2p_l47_e24738c294_57 = _Cell(value_57)
        value_59 = local_t2p_l47_e24738c294_57
        value_60 = value_59
        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_60, True)
        value_62 = value_61
        value_63 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_62, True)
        local_t2p_l48_6e13c3f6c3_63 = value_63
        value_65 = local_t2p_l37_91a9f6584d_7
        local_t2p_l49_dfa465f779_65 = _Cell(None, False)
        value_67 = None
        try:
            try:
                value_69 = local_t2p_l48_6e13c3f6c3_63
                value_70 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_69, 0.0, True)
                local_t2p_l49_dfa465f779_65._value = value_70
                local_t2p_l49_dfa465f779_65._state = 0
            except _Thrown as value_68:
                if value_68.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l50_a93244f920_70 = _Cell(value_68.value)
                    value_72 = None
                    try:
                        try:
                            def value_74():
                                nonlocal local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1
                                value_75 = None
                                try:
                                    try:
                                        value_77 = local_t2p_l48_6e13c3f6c3_63
                                        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_77, True)
                                    except _Thrown as value_76:
                                        if value_76.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l51_495981ac44_78 = _Cell(value_76.value)
                                        else:
                                            raise
                                except BaseException as value_76:
                                    value_75 = value_76
                                if not isinstance(value_75, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_75):
                                            pass
                                    except BaseException as value_76:
                                        value_75 = value_76
                                if value_75 is not None:
                                    raise value_75
                            value_74()
                        except _Thrown as value_73:
                            if value_73.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l52_4223434bf1_79 = _Cell(value_73.value)
                            else:
                                raise
                    except BaseException as value_73:
                        value_72 = value_73
                    if not isinstance(value_72, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_72):
                                pass
                        except BaseException as value_73:
                            value_72 = value_73
                    if value_72 is not None:
                        raise value_72
                    value_81 = local_t2p_l50_a93244f920_70._value if not local_t2p_l50_a93244f920_70._state else local_t2p_l50_a93244f920_70.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_81, True)
                else:
                    raise
        except BaseException as value_68:
            value_67 = value_68
        if not isinstance(value_67, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_67):
                    pass
            except BaseException as value_68:
                value_67 = value_68
        if value_67 is not None:
            raise value_67
        value_82 = local_t2p_l49_dfa465f779_65._value if not local_t2p_l49_dfa465f779_65._state else local_t2p_l49_dfa465f779_65.get()
        value_83 = value_82
        value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_83, True)
        value_85 = local_t2p_l48_6e13c3f6c3_63
        value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_85, 1.0, True)
        value_87 = local_t2p_l37_91a9f6584d_7
        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
        value_89 = 22.0
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_89,))
        value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_88, value_90, "Lt", True)
        value_92 = value_91
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_93, True)
        if value_94:
            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_95)
        else:
            pass
        value_96 = local_t2p_l38_1ba6fabe56_9
        value_97 = local_t2p_l32_adacdc6612_1
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_100 = "internal/modules/esm/loader"
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        value_102 = _Cell(value_101)
        value_103 = _Vector([value_102], 1)
        local_t2p_l53_5fc9cb59f5_103 = _Cell(value_103)
        value_105 = local_t2p_l53_5fc9cb59f5_103
        value_106 = value_105
        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_98, value_99, value_106, "requireInternal", True, True)
        local_t2p_l54_0591951947_107 = value_107
        value_109 = local_t2p_l54_0591951947_107
        value_110 = value_109.tag
        value_111 = value_110 == 0
        value_112 = value_111
        if not value_111:
            value_113 = local_t2p_l54_0591951947_107
            value_114 = value_113.tag
            value_115 = value_114 == 1
            value_112 = value_115
        if value_112:
            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_116 = value_117
        else:
            value_118 = local_t2p_l54_0591951947_107
            local_t2p_l55_88de113ff7_118 = value_118
            value_120 = local_t2p_l55_88de113ff7_118
            value_121 = "getOrInitializeCascadedLoader"
            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
            value_123 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_120, value_122, True)
            local_t2p_l56_3eec12e389_123 = value_123
            value_125 = local_t2p_l55_88de113ff7_118
            value_126 = local_t2p_l56_3eec12e389_123
            value_127 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_125, value_126, True)
            local_t2p_l57_b6d032597d_127 = value_127
            value_129 = local_t2p_l57_b6d032597d_127
            value_130 = local_t2p_l55_88de113ff7_118
            value_131 = local_t2p_l56_3eec12e389_123
            value_132 = _Vector([], 0)
            local_t2p_l58_6c79e4146d_132 = _Cell(value_132)
            value_134 = local_t2p_l58_6c79e4146d_132
            value_135 = value_134
            value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_129, value_130, value_131, value_135, True)
            value_137 = value_136
            value_116 = value_137
        value_138 = value_116
        value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_138, True)
        value_140 = local_t2p_l38_1ba6fabe56_9
        value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140, True)
        value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_141, True)
        value_143 = not (value_142)
        value_144 = value_143
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
        value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_145, True)
        if value_146:
            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_147)
        else:
            pass
        value_148 = local_t2p_l39_f5e4bdac94_11
        value_149 = local_t2p_l38_1ba6fabe56_9
        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, "getOrCreateModuleJob", True)
        value_152 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_151, True)
        value_153 = value_152
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        value_155 = "function"
        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
        value_157 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_154, value_156, True)
        value_158 = value_157
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_158,))
        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_159, True)
        if value_160:
            value_162 = "v2"
            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
            value_161 = value_163
        else:
            value_164 = local_t2p_l38_1ba6fabe56_9
            value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
            value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_165, "getModuleJobForImport", True)
            value_167 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_166, True)
            value_168 = value_167
            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
            value_170 = "function"
            value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
            value_172 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_169, value_171, True)
            value_173 = value_172
            value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_173,))
            value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_174, True)
            if value_175:
                value_177 = "v1"
                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                value_176 = value_178
            else:
                value_179 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                value_176 = value_179
            value_161 = value_176
        value_180 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_148, value_161, True)
        value_181 = local_t2p_l39_f5e4bdac94_11
        value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181, True)
        value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_182, True)
        value_184 = not (value_183)
        value_185 = value_184
        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_185,))
        value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_186, True)
        if value_187:
            value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_188)
        else:
            pass
        value_189 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l59_1390630493_189 = value_189
        value_191 = local_t2p_l59_1390630493_189
        value_192 = "assign"
        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
        value_194 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_191, value_193, True)
        local_t2p_l60_9f8a8b22eb_194 = value_194
        value_196 = local_t2p_l59_1390630493_189
        value_197 = local_t2p_l60_9f8a8b22eb_194
        value_198 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_196, value_197, True)
        local_t2p_l61_2f58a2b6a6_198 = value_198
        value_200 = local_t2p_l61_2f58a2b6a6_198
        value_201 = local_t2p_l59_1390630493_189
        value_202 = local_t2p_l60_9f8a8b22eb_194
        value_203 = local_t2p_l38_1ba6fabe56_9
        value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203, True)
        value_205 = _Cell(value_204)
        def value_206():
            nonlocal local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1
            value_207 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l62_b3013a9588_207 = value_207
            value_209 = local_t2p_l62_b3013a9588_207
            value_210 = local_t2p_l39_f5e4bdac94_11
            value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210, True)
            value_212 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_209, "version", value_211, True)
            value_213 = local_t2p_l62_b3013a9588_207
            value_214 = value_213
            return value_214
        value_215 = value_206()
        value_216 = _Cell(value_215)
        value_217 = _Vector([value_205, value_216], 2)
        local_t2p_l63_db453540ac_217 = _Cell(value_217)
        value_219 = local_t2p_l63_db453540ac_217
        value_220 = value_219
        value_221 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_200, value_201, value_202, value_220, True)
        value_222 = value_221
        local_t2p_l64_adcd6ff785_222 = value_222
        value_224 = local_t2p_l31_c45a39a612_0
        value_225 = local_t2p_l64_adcd6ff785_222
        value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_224, value_225, True)
        value_227 = local_t2p_l64_adcd6ff785_222
        value_228 = value_227
        value_229 = value_228
        raise _Return(value_229)
        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_230)
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_loader_src_internal_ts_t2p_call_5_ef97e30a6b(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4, local_t2p_l70_df915044d4_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_call_5_ef97e30a6b"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
        local_t2p_l67_c324e1f797_2 = local_t2p_l67_c324e1f797_2._value if not local_t2p_l67_c324e1f797_2._state else local_t2p_l67_c324e1f797_2.get()
        local_t2p_l68_7c1e8a52bd_3 = local_t2p_l68_7c1e8a52bd_3._value if not local_t2p_l68_7c1e8a52bd_3._state else local_t2p_l68_7c1e8a52bd_3.get()
        local_t2p_l69_b7c6e616fa_4 = local_t2p_l69_b7c6e616fa_4._value if not local_t2p_l69_b7c6e616fa_4._state else local_t2p_l69_b7c6e616fa_4.get()
        local_t2p_l70_df915044d4_5 = local_t2p_l70_df915044d4_5._value if not local_t2p_l70_df915044d4_5._state else local_t2p_l70_df915044d4_5.get()
    try:
        value_7 = local_t2p_l65_f9c133897b_0
        value_8 = local_t2p_l66_5e235f308e_1
        value_9 = local_t2p_l70_df915044d4_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l67_c324e1f797_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l68_7c1e8a52bd_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l69_b7c6e616fa_4
        value_16 = _Cell(value_15)
        value_17 = fn_vendor_loader_src_internal_ts_t2p_fn_521_46ed009a01(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_loader_src_internal_ts_t2p_export_fea413e9ab(state):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_export_fea413e9ab"
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_internal_ts_ModuleLoad_cff1e4d5cd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_internal_ts__initializ_61180686ee = False
def fn_vendor_loader_src_internal_ts__initializ_61180686ee(state) -> None:
    "Generated function: fn_vendor_loader_src_internal_ts__initializ_61180686ee"
    global _linked_fn_vendor_loader_src_internal_ts__initializ_61180686ee, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_internal_ts__initializ_61180686ee:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_internal_ts__initializ_61180686ee = True
    try:
        value_1 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_loader_src_internal_ts_t2p_module_461daa5ef6(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_loader_src_internal_ts_t2p_module_461daa5ef6, invoke, clone, state._function_code(fn_vendor_loader_src_internal_ts_t2p_module_461daa5ef6), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_loader_src_internal_ts_t2p_module_0175f6d4aa(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_loader_src_internal_ts_t2p_module_0175f6d4aa, invoke, clone, state._function_code(fn_vendor_loader_src_internal_ts_t2p_module_0175f6d4aa), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_loader_src_internal_ts_t2p_module_41e177bc92(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_loader_src_internal_ts_t2p_module_41e177bc92, invoke, clone, state._function_code(fn_vendor_loader_src_internal_ts_t2p_module_41e177bc92), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_loader_src_internal_ts_t2p_module_afe86c1c4b(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_loader_src_internal_ts_t2p_module_afe86c1c4b, invoke, clone, state._function_code(fn_vendor_loader_src_internal_ts_t2p_module_afe86c1c4b), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/loader/src/internal.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_internal_ts_t2p_build__eb4b72afd3 = False
def fn_vendor_loader_src_internal_ts_t2p_build__eb4b72afd3(state):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_build__eb4b72afd3"
    global _linked_fn_vendor_loader_src_internal_ts_t2p_build__eb4b72afd3, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_build__eb4b72afd3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_internal_ts_t2p_build__eb4b72afd3 = True
    try:
        value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayLiteralNew_65133___985f9b002d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_internal_ts_ModuleLoad_f4e0d944ea = False
def fn_vendor_loader_src_internal_ts_ModuleLoad_f4e0d944ea(state):
    "Generated function: fn_vendor_loader_src_internal_ts_ModuleLoad_f4e0d944ea"
    global _linked_fn_vendor_loader_src_internal_ts_ModuleLoad_f4e0d944ea, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_internal_ts_ModuleLoad_f4e0d944ea:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_internal_ts_ModuleLoad_f4e0d944ea = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "ModuleLoader", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_internal_ts_t2p_module_5e9e882bd0 = False
def fn_vendor_loader_src_internal_ts_t2p_module_5e9e882bd0(state):
    "Generated function: fn_vendor_loader_src_internal_ts_t2p_module_5e9e882bd0"
    global _linked_fn_vendor_loader_src_internal_ts_t2p_module_5e9e882bd0, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_internal_ts_t2p_module_5e9e882bd0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_internal_ts_t2p_module_5e9e882bd0 = True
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

def fn_vendor_loader_src_internal_ts__initializ_e9bdaff3a0(state) -> None:
    "Generated function: fn_vendor_loader_src_internal_ts__initializ_e9bdaff3a0"
    try:
        value_1 = fn_vendor_loader_src_internal_ts__initializ_61180686ee(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
