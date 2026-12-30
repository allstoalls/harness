# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_4_ready_mjs_t2p_top_0____718fb758d4 = False
def fn_boot_4_ready_mjs_t2p_top_0____718fb758d4(state) -> None:
    "Generated function: fn_boot_4_ready_mjs_t2p_top_0____718fb758d4"
    global _linked_fn_boot_4_ready_mjs_t2p_top_0____718fb758d4, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_boot_4_ready_mjs_t2p_top_0____718fb758d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_4_ready_mjs_t2p_top_0____718fb758d4 = True
    try:
        value_1 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "globalThis", True, True)
        local_t2p_l1_135d58562b_1 = value_1
        value_3 = "__DSH_BOOT_READY__"
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = local_t2p_l1_135d58562b_1
        value_7 = local_t2p_l2_2f5406a576_4
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_6, value_7, True)
        local_t2p_l3_4724bf89c3_8 = value_8
        value_10 = local_t2p_l3_4724bf89c3_8
        value_11 = value_10.tag
        value_12 = value_11 == 0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l3_4724bf89c3_8
            value_15 = value_14.tag
            value_16 = value_15 == 1
            value_13 = value_16
        if value_13:
            value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
            local_t2p_l4_683efe3e44_18 = value_18
            value_20 = local_t2p_l4_683efe3e44_18
            value_21 = "withResolvers"
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
            value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_20, value_22, True)
            local_t2p_l5_b0cb50bf84_23 = value_23
            value_25 = local_t2p_l4_683efe3e44_18
            value_26 = local_t2p_l5_b0cb50bf84_23
            value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_26, True)
            local_t2p_l6_67104717c4_27 = value_27
            value_29 = local_t2p_l6_67104717c4_27
            value_30 = local_t2p_l4_683efe3e44_18
            value_31 = local_t2p_l5_b0cb50bf84_23
            value_32 = _Vector([], 0)
            local_t2p_l7_cf2c831fd4_32 = _Cell(value_32)
            value_34 = local_t2p_l7_cf2c831fd4_32
            value_35 = value_34
            value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_30, value_31, value_35, True)
            value_37 = value_36
            local_t2p_l8_73d7c64049_37 = value_37
            value_39 = local_t2p_l1_135d58562b_1
            value_40 = local_t2p_l2_2f5406a576_4
            value_41 = local_t2p_l8_73d7c64049_37
            value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_39, value_40, value_41, True, True)
            value_43 = local_t2p_l8_73d7c64049_37
            value_44 = value_43
            value_17 = value_44
        else:
            value_45 = local_t2p_l3_4724bf89c3_8
            value_17 = value_45
        value_46 = value_17
        value_47 = value_46
        local_t2p_l9_48b1474cb7_47 = value_47
        value_49 = local_t2p_l9_48b1474cb7_47
        value_50 = "resolve"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_49, value_51, True)
        local_t2p_l10_bfb1783f2d_52 = value_52
        value_54 = local_t2p_l9_48b1474cb7_47
        value_55 = local_t2p_l10_bfb1783f2d_52
        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_54, value_55, True)
        local_t2p_l11_3de17e38ad_56 = value_56
        value_58 = local_t2p_l11_3de17e38ad_56
        value_59 = local_t2p_l9_48b1474cb7_47
        value_60 = local_t2p_l10_bfb1783f2d_52
        value_61 = _Vector([], 0)
        local_t2p_l12_ce5cecb714_61 = _Cell(value_61)
        value_63 = local_t2p_l12_ce5cecb714_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_58, value_59, value_60, value_64, True)
        value_66 = value_65
        return None
    except _Return as returned:
        return returned.value

def fn_boot_4_ready_mjs_t2p_module_body____baa83c5082(state) -> None:
    "Generated function: fn_boot_4_ready_mjs_t2p_module_body____baa83c5082"
    try:
        value_1 = fn_boot_4_ready_mjs_t2p_top_0____718fb758d4(state)
        local_t2p_l13_7c5e0b83ce_1 = value_1
        return None
    except _Return as returned:
        return returned.value

def fn_boot_4_ready_mjs_t2p_module_dependencies_e7e7594471(state):
    "Generated function: fn_boot_4_ready_mjs_t2p_module_dependencies_e7e7594471"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l14_1e0578a88a_1 = _Cell(value_1)
        value_3 = local_t2p_l14_1e0578a88a_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d = False
def fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d(state) -> None:
    "Generated function: fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d"
    global _linked_fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d = True
    try:
        value_1 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

def fn_boot_4_ready_mjs_t2p_module_exports____8b23b68c41(state):
    "Generated function: fn_boot_4_ready_mjs_t2p_module_exports____8b23b68c41"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l15_c11a0aeb31_1 = _Cell(value_1)
        value_3 = local_t2p_l15_c11a0aeb31_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_boot_4_ready_mjs_t2p_module_imports____3ad037ebd2(state):
    "Generated function: fn_boot_4_ready_mjs_t2p_module_imports____3ad037ebd2"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l16_0ee134e0ea_1 = _Cell(value_1)
        value_3 = local_t2p_l16_0ee134e0ea_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_boot_4_ready_mjs_t2p_module_reference_bo_8d77dba533(state):
    "Generated function: fn_boot_4_ready_mjs_t2p_module_reference_bo_8d77dba533"
    _leaf_result = None
    value_1 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_boot_4_ready_mjs__initialization_____f831ad5f74 = False
def fn_boot_4_ready_mjs__initialization_____f831ad5f74(state) -> None:
    "Generated function: fn_boot_4_ready_mjs__initialization_____f831ad5f74"
    global _linked_fn_boot_4_ready_mjs__initialization_____f831ad5f74, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_4_ready_mjs__initialization_____f831ad5f74:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_4_ready_mjs__initialization_____f831ad5f74 = True
    try:
        value_1 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_boot_4_ready_mjs_t2p_module_dependencies_e7e7594471(state)
            def clone():
                return value_2()
            return _Function(fn_boot_4_ready_mjs_t2p_module_dependencies_e7e7594471, invoke, clone, state._function_code(fn_boot_4_ready_mjs_t2p_module_dependencies_e7e7594471), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_boot_4_ready_mjs_t2p_module_body____baa83c5082(state)
            def clone():
                return value_4()
            return _Function(fn_boot_4_ready_mjs_t2p_module_body____baa83c5082, invoke, clone, state._function_code(fn_boot_4_ready_mjs_t2p_module_body____baa83c5082), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_boot_4_ready_mjs_t2p_module_exports____8b23b68c41(state)
            def clone():
                return value_8()
            return _Function(fn_boot_4_ready_mjs_t2p_module_exports____8b23b68c41, invoke, clone, state._function_code(fn_boot_4_ready_mjs_t2p_module_exports____8b23b68c41), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_boot_4_ready_mjs_t2p_module_imports____3ad037ebd2(state)
            def clone():
                return value_10()
            return _Function(fn_boot_4_ready_mjs_t2p_module_imports____3ad037ebd2, invoke, clone, state._function_code(fn_boot_4_ready_mjs_t2p_module_imports____3ad037ebd2), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb = False
def fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb(state):
    "Generated function: fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb"
    global _linked_fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb, unit_fa6768f26563
    if not _linked_fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb = True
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

def fn_boot_4_ready_mjs__initialization_cell____a1672a5765(state) -> None:
    "Generated function: fn_boot_4_ready_mjs__initialization_cell____a1672a5765"
    try:
        value_1 = fn_boot_4_ready_mjs__initialization_____f831ad5f74(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
