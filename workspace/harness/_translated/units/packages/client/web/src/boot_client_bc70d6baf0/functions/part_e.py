# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_18126a3981 = False
def fn_packages_client_web_src_boot_client_ts_t_18126a3981(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_18126a3981"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_18126a3981, unit_5f1acd6a945c, unit_b302c8ce0eaa, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_18126a3981:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_18126a3981 = True
    try:
        value_1 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_413b96212d(state)
            def clone():
                return value_2()
            return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_413b96212d, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_413b96212d), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "bootClient", value_1, "bootClient_2422", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn_packages_client_web_src_boot_client_ts_t_cc4922e6c2(state)
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_boot_client_ts_t_cc4922e6c2, invoke, clone, state._function_code(fn_packages_client_web_src_boot_client_ts_t_cc4922e6c2), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "assertEntriesActive", value_6, "assertEntriesActive_4291", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_10], 2)
        local_t2p_l20_414de710bd_11 = _Cell(value_11)
        value_13 = local_t2p_l20_414de710bd_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_5fb6b32942 = False
def fn_packages_client_web_src_boot_client_ts_t_5fb6b32942(state, local_t2p_l48_6e13c3f6c3_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_5fb6b32942"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_5fb6b32942, unit_6c5cccf173a0, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_5fb6b32942:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_5fb6b32942 = True
    try:
        value_2 = local_t2p_l48_6e13c3f6c3_0
        value_3 = local_t2p_l48_6e13c3f6c3_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_91897a4321(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_91897a4321, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_91897a4321), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_09c1a218e6 = False
def fn_packages_client_web_src_boot_client_ts_t_09c1a218e6(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_09c1a218e6"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
        local_t2p_l81_ac80d6242e_4 = local_t2p_l81_ac80d6242e_4._value if not local_t2p_l81_ac80d6242e_4._state else local_t2p_l81_ac80d6242e_4.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_09c1a218e6, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_680ca2b4839a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_09c1a218e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import loader_status_0425777b31 as unit_680ca2b4839a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_client_ts_t_09c1a218e6 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l82_620cd159b2_6 = value_6
        value_8 = local_t2p_l82_620cd159b2_6
        value_9 = local_t2p_l81_ac80d6242e_4
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "entry", True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_10, True)
        value_12 = local_t2p_l82_620cd159b2_6
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_14, True)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
        local_t2p_l83_8862fa430a_17 = value_17
        value_19 = local_t2p_l83_8862fa430a_17
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_22 = local_t2p_l83_8862fa430a_17
            value_21 = value_22
        else:
            value_23 = local_t2p_l82_620cd159b2_6
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "fiber", True)
            value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_25, value_26, True)
            value_28 = value_27
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
            value_21 = value_29
        value_30 = value_21
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_32
        else:
            pass
        value_33 = local_t2p_l77_93acd82ba8_0
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        local_t2p_l84_b80febd6a6_34 = value_34
        value_36 = local_t2p_l84_b80febd6a6_34
        value_37 = value_36.tag
        value_38 = value_37 == 0
        value_39 = value_38
        if not value_38:
            value_40 = local_t2p_l84_b80febd6a6_34
            value_41 = value_40.tag
            value_42 = value_41 == 1
            value_39 = value_42
        if value_39:
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_43 = value_44
        else:
            value_45 = local_t2p_l84_b80febd6a6_34
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_47 = local_t2p_l82_620cd159b2_6
            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "options", True)
            value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "name", True)
            value_51 = _Cell(value_50)
            value_52 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
            value_52 = value_52._value if not value_52._state else value_52.get()
            value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_52, "STATE_LABELS", "STATE_LABELS", True)
            value_54 = local_t2p_l82_620cd159b2_6
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "fiber", True)
            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "state", True)
            value_58 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_53, value_57, True)
            value_59 = _Cell(value_58)
            value_60 = _Vector([value_51, value_59], 2)
            local_t2p_l85_d19e62c43f_60 = _Cell(value_60)
            value_62 = local_t2p_l85_d19e62c43f_60
            value_63 = value_62
            value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_45, value_46, value_63, "onEntryState", True, True)
            value_43 = value_64
        value_65 = value_43
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_66
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_13aa569a66 = False
def fn_packages_client_web_src_boot_client_ts_t_13aa569a66(state, local_t2p_l91_73f9084c56_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_13aa569a66"
    if not _by_value:
        local_t2p_l91_73f9084c56_0 = local_t2p_l91_73f9084c56_0._value if not local_t2p_l91_73f9084c56_0._state else local_t2p_l91_73f9084c56_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_13aa569a66, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_cab6e4404491, unit_cd5b24ca1017, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_13aa569a66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_13aa569a66 = True
    try:
        value_2 = local_t2p_l91_73f9084c56_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "ctx_2488", True)
        local_t2p_l92_887e886a3b_3 = value_3
        value_5 = local_t2p_l92_887e886a3b_3
        value_6 = "on"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l93_bae8f70828_8 = value_8
        value_10 = local_t2p_l92_887e886a3b_3
        value_11 = local_t2p_l93_bae8f70828_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l94_457d2acd90_12 = value_12
        value_14 = local_t2p_l94_457d2acd90_12
        value_15 = local_t2p_l92_887e886a3b_3
        value_16 = local_t2p_l93_bae8f70828_8
        value_17 = "internal/status"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l91_73f9084c56_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_20, "onEntryState_2503", True)
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_1f635a22b3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_1f635a22b3, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_1f635a22b3), (state, capture0,))
        value_26 = value_23(value_22)
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_19, value_28], 2)
        local_t2p_l95_83189293b8_29 = _Cell(value_29)
        value_31 = local_t2p_l95_83189293b8_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_32, True)
        value_34 = value_33
        value_35 = local_t2p_l91_73f9084c56_0
        def value_36():
            def invoke(argument0):
                return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_8f20f24913(state, _Cell(argument0))
            def clone():
                return value_36()
            return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_8f20f24913, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_8f20f24913), (state, ))
        value_37 = value_36()
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_c9e44d4225 = False
def fn_packages_client_web_src_boot_client_ts_t_c9e44d4225(state, local_t2p_l100_b145b592de_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_c9e44d4225"
    if not _by_value:
        local_t2p_l100_b145b592de_0 = local_t2p_l100_b145b592de_0._value if not local_t2p_l100_b145b592de_0._state else local_t2p_l100_b145b592de_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_c9e44d4225, unit_a28d0c353178, unit_cd5b24ca1017
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_c9e44d4225:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        _linked_fn_packages_client_web_src_boot_client_ts_t_c9e44d4225 = True
    try:
        value_2 = local_t2p_l100_b145b592de_0
        value_3 = local_t2p_l100_b145b592de_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "loader_2560", value_4, True)
        value_6 = local_t2p_l100_b145b592de_0
        def value_7():
            def invoke(argument0):
                return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_abefe82ab4(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_abefe82ab4, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_abefe82ab4), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8ad4d41877 = False
def fn_packages_client_web_src_boot_client_ts_t_8ad4d41877(state, local_t2p_l278_ed361bf816_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8ad4d41877"
    if not _by_value:
        local_t2p_l278_ed361bf816_0 = local_t2p_l278_ed361bf816_0._value if not local_t2p_l278_ed361bf816_0._state else local_t2p_l278_ed361bf816_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8ad4d41877, unit_a28d0c353178, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8ad4d41877:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_8ad4d41877 = True
    try:
        value_2 = local_t2p_l278_ed361bf816_0
        def value_3():
            def invoke(argument0):
                return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_55db8211d1(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_55db8211d1, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_55db8211d1), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_7fd95ef324 = False
def fn_packages_client_web_src_boot_client_ts_t_7fd95ef324(state, local_t2p_l286_8dc26dbca8_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_7fd95ef324"
    if not _by_value:
        local_t2p_l286_8dc26dbca8_0 = local_t2p_l286_8dc26dbca8_0._value if not local_t2p_l286_8dc26dbca8_0._state else local_t2p_l286_8dc26dbca8_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_7fd95ef324, unit_a28d0c353178, unit_a3f5c78ce292, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_7fd95ef324:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_7fd95ef324 = True
    try:
        value_2 = local_t2p_l286_8dc26dbca8_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l286_8dc26dbca8_0
            def value_6():
                def invoke(argument0):
                    return fn_packages_client_web_src_boot_client_ts_t_8ad4d41877(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(fn_packages_client_web_src_boot_client_ts_t_8ad4d41877, invoke, clone, state._function_code(fn_packages_client_web_src_boot_client_ts_t_8ad4d41877), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l286_8dc26dbca8_0
            def value_10():
                def invoke(argument0):
                    return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_8f316ed29c(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_8f316ed29c, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_8f316ed29c), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_d0989a899a = False
def fn_packages_client_web_src_boot_client_ts_t_d0989a899a(state, local_t2p_l294_45012bf809_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_d0989a899a"
    if not _by_value:
        local_t2p_l294_45012bf809_0 = local_t2p_l294_45012bf809_0._value if not local_t2p_l294_45012bf809_0._state else local_t2p_l294_45012bf809_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_d0989a899a, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_680ca2b4839a, unit_a28d0c353178, unit_a3f5c78ce292, unit_cfff9b7372dd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_d0989a899a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import loader_status_0425777b31 as unit_680ca2b4839a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        _linked_fn_packages_client_web_src_boot_client_ts_t_d0989a899a = True
    try:
        value_2 = local_t2p_l294_45012bf809_0
        value_3 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_3, "STATE_LABELS", "STATE_LABELS", True)
        value_5 = local_t2p_l294_45012bf809_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "entry_4546", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "fiber", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "state", True)
        value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_4, value_8, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_9, True)
        value_11 = local_t2p_l294_45012bf809_0
        def value_12():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb(state, _Cell(argument0))
            def clone():
                return value_12()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb), (state, ))
        value_13 = value_12()
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_c0d112aefb = False
def fn_packages_client_web_src_boot_client_ts_t_c0d112aefb(state, local_t2p_l342_b343c6b969_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_c0d112aefb"
    if not _by_value:
        local_t2p_l342_b343c6b969_0 = local_t2p_l342_b343c6b969_0._value if not local_t2p_l342_b343c6b969_0._state else local_t2p_l342_b343c6b969_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_c0d112aefb, unit_4bfcc7e927f9, unit_93e4950c2289, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_c0d112aefb:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_c0d112aefb = True
    try:
        value_2 = local_t2p_l342_b343c6b969_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = _storage._equal_e18b50ad06c684(value_3, value_4)
        if value_5:
            value_6 = local_t2p_l342_b343c6b969_0
            def value_7():
                def invoke(argument0):
                    return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_c045ae36f1(state, _Cell(argument0))
                def clone():
                    return value_7()
                return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_c045ae36f1, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_c045ae36f1), (state, ))
            value_8 = value_7()
            value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        else:
            value_10 = local_t2p_l342_b343c6b969_0
            def value_11():
                def invoke(argument0):
                    return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c(state, _Cell(argument0))
                def clone():
                    return value_11()
                return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c), (state, ))
            value_12 = value_11()
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_99feab24c1 = False
def fn_packages_client_web_src_boot_client_ts_t_99feab24c1(state, local_t2p_l345_3f7dd99a61_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_99feab24c1"
    if not _by_value:
        local_t2p_l345_3f7dd99a61_0 = local_t2p_l345_3f7dd99a61_0._value if not local_t2p_l345_3f7dd99a61_0._state else local_t2p_l345_3f7dd99a61_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_99feab24c1, unit_71f191ac0b89, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_99feab24c1:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_99feab24c1 = True
    try:
        value_2 = local_t2p_l345_3f7dd99a61_0
        value_3 = local_t2p_l345_3f7dd99a61_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:4330:4378:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l345_3f7dd99a61_0
        def value_7():
            def invoke(argument0):
                return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_51a22290e9(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_51a22290e9, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_51a22290e9), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_c66bf81334 = False
def fn_packages_client_web_src_boot_client_ts_t_c66bf81334(state, local_t2p_l346_6915abd1f2_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_c66bf81334"
    if not _by_value:
        local_t2p_l346_6915abd1f2_0 = local_t2p_l346_6915abd1f2_0._value if not local_t2p_l346_6915abd1f2_0._state else local_t2p_l346_6915abd1f2_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_c66bf81334, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_c66bf81334:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_c66bf81334 = True
    try:
        value_2 = local_t2p_l346_6915abd1f2_0
        value_3 = local_t2p_l346_6915abd1f2_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "ctx_4314", value_4, True)
        value_6 = local_t2p_l346_6915abd1f2_0
        def value_7():
            def invoke(argument0):
                return fn_packages_client_web_src_boot_client_ts_t_99feab24c1(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_boot_client_ts_t_99feab24c1, invoke, clone, state._function_code(fn_packages_client_web_src_boot_client_ts_t_99feab24c1), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_cc4922e6c2 = False
def fn_packages_client_web_src_boot_client_ts_t_cc4922e6c2(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_cc4922e6c2"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_cc4922e6c2, unit_232313f05355, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_cc4922e6c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_cc4922e6c2 = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_a_d734f4853a(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_a_d734f4853a, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_a_d734f4853a), (state, ))
        value_2 = value_1()
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2(state, "packages_client_web_src_boot_client_ts:4291", "assertEntriesActive", 2.0, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
