# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a = False
def fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a(state) -> None:
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a"
    global _linked_fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a = True
    try:
        value_1 = state.global_packages_client_web_src_platform_ts_PLAT_ce1c69a325
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = "react"
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2,))
        value_4 = _Cell(value_3)
        value_5 = "react/jsx-runtime"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = _Cell(value_6)
        value_8 = "react-dom"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = _Cell(value_9)
        value_11 = "react-dom/client"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = _Cell(value_12)
        value_14 = "@deepseek-ai/cordis"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = _Cell(value_15)
        value_17 = "cordis"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = _Cell(value_18)
        value_20 = "zod"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = _Cell(value_21)
        value_23 = "@tanstack/react-virtual"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = _Cell(value_24)
        value_26 = "@deepseek-ai/dsh-client-store"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = _Cell(value_27)
        value_29 = "@deepseek-ai/dsh-client-ui-slots"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = _Cell(value_30)
        value_32 = "@deepseek-ai/dsh-client-ui-primitives"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = _Cell(value_33)
        value_35 = "@deepseek-ai/dsh-client-ui-dockkit"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_4, value_7, value_10, value_13, value_16, value_19, value_22, value_25, value_28, value_31, value_34, value_37], 12)
        local_t2p_l1_135d58562b_38 = _Cell(value_38)
        value_40 = local_t2p_l1_135d58562b_38
        value_41 = value_40
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_41, True)
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_42, True)
        value_44 = state.global_packages_client_web_src_platform_ts_STAT_b6aac517fb
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = "__$dsh_client_module_manifest"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_46, True)
        value_48 = state.global_packages_client_web_src_platform_ts_PREL_f9b5fb20de
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = _Vector([], 0)
        local_t2p_l2_2f5406a576_49 = _Cell(value_49)
        value_51 = local_t2p_l2_2f5406a576_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_52, True)
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_53, True)
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_platform_ts_t2p__87105e9e1c(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__87105e9e1c"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2 = False
def fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2(state) -> None:
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2"
    global _linked_fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2 = True
    try:
        value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_platform_ts_t2p__ac0874b723 = False
def fn_packages_client_web_src_platform_ts_t2p__ac0874b723(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__ac0874b723"
    global _linked_fn_packages_client_web_src_platform_ts_t2p__ac0874b723, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_platform_ts_t2p__ac0874b723:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_platform_ts_t2p__ac0874b723 = True
    try:
        value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_platform_ts_t2p__b023525055(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_platform_ts_t2p__b023525055, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__b023525055), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "PLATFORM_MODULES", value_1, "PLATFORM_MODULES_765", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn_packages_client_web_src_platform_ts_t2p__2969ebce92(state)
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_platform_ts_t2p__2969ebce92, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__2969ebce92), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "STATIC_MODULE_MANIFEST_EXPORT", value_6, "STATIC_MODULE_MANIFEST_EXPORT_1354", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return fn_packages_client_web_src_platform_ts_t2p__da11d54b48(state)
            def clone():
                return value_12()
            return _Function(fn_packages_client_web_src_platform_ts_t2p__da11d54b48, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__da11d54b48), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "PRELOADED_CLIENT_EXTERNALS", value_11, "PRELOADED_CLIENT_EXTERNALS_1525", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_5, value_10, value_15], 3)
        local_t2p_l4_683efe3e44_16 = _Cell(value_16)
        value_18 = local_t2p_l4_683efe3e44_16
        return value_18
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_platform_ts_t2p__4dc719b259(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__4dc719b259"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l5_b0cb50bf84_1 = _Cell(value_1)
        value_3 = local_t2p_l5_b0cb50bf84_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_platform_ts_t2p__3218333f19(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__3218333f19"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_packages_client_web_src_platform_ts_t2p__b023525055(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__b023525055"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_platform_ts_PLAT_ce1c69a325
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_packages_client_web_src_platform_ts_t2p__2969ebce92(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__2969ebce92"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_platform_ts_STAT_b6aac517fb
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_packages_client_web_src_platform_ts_t2p__da11d54b48(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__da11d54b48"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_platform_ts_PREL_f9b5fb20de
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d = False
def fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d(state) -> None:
    "Generated function: fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d"
    global _linked_fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d = True
    try:
        value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_platform_ts_t2p__87105e9e1c(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_platform_ts_t2p__87105e9e1c, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__87105e9e1c), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a(state)
            def clone():
                return value_4()
            return _Function(fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_packages_client_web_src_platform_ts_t2p__ac0874b723(state)
            def clone():
                return value_8()
            return _Function(fn_packages_client_web_src_platform_ts_t2p__ac0874b723, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__ac0874b723), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_packages_client_web_src_platform_ts_t2p__4dc719b259(state)
            def clone():
                return value_10()
            return _Function(fn_packages_client_web_src_platform_ts_t2p__4dc719b259, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__4dc719b259), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "packages/client/web/src/platform.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_platform_ts_PLAT_e52f8948de = False
def fn_packages_client_web_src_platform_ts_PLAT_e52f8948de(state):
    "Generated function: fn_packages_client_web_src_platform_ts_PLAT_e52f8948de"
    global _linked_fn_packages_client_web_src_platform_ts_PLAT_e52f8948de, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_PLAT_e52f8948de:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_PLAT_e52f8948de = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "PLATFORM_MODULES", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37 = False
def fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37(state):
    "Generated function: fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37"
    global _linked_fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "STATIC_MODULE_MANIFEST_EXPORT", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_platform_ts_PREL_6979f522af = False
def fn_packages_client_web_src_platform_ts_PREL_6979f522af(state):
    "Generated function: fn_packages_client_web_src_platform_ts_PREL_6979f522af"
    global _linked_fn_packages_client_web_src_platform_ts_PREL_6979f522af, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_PREL_6979f522af:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_PREL_6979f522af = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "PRELOADED_CLIENT_EXTERNALS", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_platform_ts_t2p__48ad138162 = False
def fn_packages_client_web_src_platform_ts_t2p__48ad138162(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__48ad138162"
    global _linked_fn_packages_client_web_src_platform_ts_t2p__48ad138162, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_t2p__48ad138162:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_t2p__48ad138162 = True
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

def fn_packages_client_web_src_platform_ts__ini_f39e570753(state) -> None:
    "Generated function: fn_packages_client_web_src_platform_ts__ini_f39e570753"
    try:
        value_1 = fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
