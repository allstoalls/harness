# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_preload_apps_desktop_src_welcome_api_75aed84a16 = False
def fn_t2p_preload_apps_desktop_src_welcome_api_75aed84a16(state, local_t2p_l19768_55202b5025_0, local_t2p_l19769_c1e07d77e0_1, local_t2p_l19770_fef3f89586_2, local_t2p_l19771_56a8d04023_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_75aed84a16"
    global _linked_fn_t2p_preload_apps_desktop_src_welcome_api_75aed84a16, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_preload_apps_desktop_src_welcome_api_75aed84a16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_preload_apps_desktop_src_welcome_api_75aed84a16 = True
    with state._heap.frame(state, (local_t2p_l19768_55202b5025_0, local_t2p_l19769_c1e07d77e0_1, local_t2p_l19770_fef3f89586_2, local_t2p_l19771_56a8d04023_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l19771_56a8d04023_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("loggedIn")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_10)
                        value_12 = _roots.keep(not (value_11))
                        value_13 = value_12
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_13,))
                        _roots.operands[-1].append(value_14)
                        local_t2p_l19772_1621d4d915_14 = _roots.bind(_Cell(value_14))
                    value_16 = local_t2p_l19772_1621d4d915_14.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l19771_56a8d04023_3.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("hasApiKey")
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_23, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_26)
                        value_28 = _roots.keep(not (value_27))
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_29,))
                        _roots.operands[-1].append(value_30)
                        value_20 = value_30
                    else:
                        value_31 = local_t2p_l19772_1621d4d915_14.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _roots.operands[-1].append(value_32)
                        value_20 = value_32
                    value_33 = _roots.keep(value_20)
                _roots.operands[0].append(value_33)
                return value_33
            try:
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_welcome_api_ac27c59d95 = False
def fn_t2p_preload_apps_desktop_src_welcome_api_ac27c59d95(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_ac27c59d95"
    global _linked_fn_t2p_preload_apps_desktop_src_welcome_api_ac27c59d95, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_welcome_api_ac27c59d95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_welcome_api_ac27c59d95 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_preload_apps_desktop_src_welcome_api_bff1097578.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l19773_dc65c62a4d_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l19773_dc65c62a4d_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("saveApiKey")
                        _roots.operands[-1].append(value_8)
                        value_9 = "dsh-welcome:save-api-key"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_9,))
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_7, value_8, value_11)
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l19773_dc65c62a4d_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell("analytics")
                        _roots.operands[-1].append(value_16)
                        value_17 = "dsh-welcome:analytics"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_17,))
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_15, value_16, value_19)
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l19773_dc65c62a4d_3.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("analyticsEnabled")
                        _roots.operands[-1].append(value_24)
                        value_25 = "dsh-welcome:analytics-enabled"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_25,))
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_23, value_24, value_27)
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l19773_dc65c62a4d_3.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell("skip")
                        _roots.operands[-1].append(value_32)
                        value_33 = "dsh-welcome:skip"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_33,))
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_31, value_32, value_35)
                    with _roots.heap.statement_context:
                        value_37 = local_t2p_l19773_dc65c62a4d_3.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell("start")
                        _roots.operands[-1].append(value_40)
                        value_41 = "dsh-welcome:start"
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_41,))
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_39, value_40, value_43)
                    with _roots.heap.statement_context:
                        value_45 = local_t2p_l19773_dc65c62a4d_3.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell("cancel")
                        _roots.operands[-1].append(value_48)
                        value_49 = "dsh-welcome:cancel"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_49,))
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_47, value_48, value_51)
                    with _roots.heap.statement_context:
                        value_53 = local_t2p_l19773_dc65c62a4d_3.get()
                        _roots.operands[-1].append(value_53)
                        value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell("copyLink")
                        _roots.operands[-1].append(value_56)
                        value_57 = "dsh-welcome:copy-link"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_57,))
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_55, value_56, value_59)
                    with _roots.heap.statement_context:
                        value_61 = local_t2p_l19773_dc65c62a4d_3.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell("state")
                        _roots.operands[-1].append(value_64)
                        value_65 = "dsh-welcome:state"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_65,))
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_63, value_64, value_67)
                    with _roots.heap.statement_context:
                        value_69 = local_t2p_l19773_dc65c62a4d_3.get()
                        _roots.operands[-1].append(value_69)
                        value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell("takeNotice")
                        _roots.operands[-1].append(value_72)
                        value_73 = "dsh-welcome:take-notice"
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_73,))
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_71, value_72, value_75)
                    value_77 = local_t2p_l19773_dc65c62a4d_3.get()
                    _roots.operands[-1].append(value_77)
                    value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                    _roots.operands[-1].append(value_78)
                    value_79 = _roots.keep(value_78)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2, value_80)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_welcome_api_a3720e14ce(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_a3720e14ce"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l19774_2e04f54243_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l19774_2e04f54243_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_welcome_api_633155991e = False
def fn_t2p_preload_apps_desktop_src_welcome_api_633155991e(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_633155991e"
    global _linked_fn_t2p_preload_apps_desktop_src_welcome_api_633155991e, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_welcome_api_633155991e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_welcome_api_633155991e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_welcome_api_fa7af0afe4 = False
def fn_t2p_preload_apps_desktop_src_welcome_api_fa7af0afe4(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_fa7af0afe4"
    global _linked_fn_t2p_preload_apps_desktop_src_welcome_api_fa7af0afe4, unit_5f1acd6a945c
    if not _linked_fn_t2p_preload_apps_desktop_src_welcome_api_fa7af0afe4:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_preload_apps_desktop_src_welcome_api_fa7af0afe4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("WELCOME_IPC")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("WELCOME_IPC_392")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_welcome_api_9c14f0bff8(state)
                    def clone():
                        return value_5()
                    return _Function(fn_t2p_preload_apps_desktop_src_welcome_api_9c14f0bff8, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_welcome_api_9c14f0bff8), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_6a3577135a(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("needsWelcome")
                _roots.operands[-1].append(value_10)
                value_11 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("needsWelcome_3247")
                _roots.operands[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_welcome_api_8ee9129405(state)
                    def clone():
                        return value_14()
                    return _Function(fn_t2p_preload_apps_desktop_src_welcome_api_8ee9129405, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_welcome_api_8ee9129405), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_10, value_12, value_13, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _roots.keep(_Vector([value_9, value_18], 2))
                local_t2p_l19775_6a460dc067_19 = _roots.bind(_Cell(value_19))
            try:
                value_21 = local_t2p_l19775_6a460dc067_19
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_welcome_api_018f9591b6(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_018f9591b6"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l19776_ceb86eb617_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l19776_ceb86eb617_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_welcome_api_5689d3044e(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_5689d3044e"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_preload_apps_desktop_src_welcome_api_9c14f0bff8(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_9c14f0bff8"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_preload_apps_desktop_src_welcome_api_bff1097578.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_preload_apps_desktop_src_welcome_api_2236fac40b = False
def fn_t2p_preload_apps_desktop_src_welcome_api_2236fac40b(state, local_t2p_l19777_0a7c4dfa94_0, local_t2p_l19778_a785abbba0_1, local_t2p_l19779_a046691ba1_2, local_t2p_l19780_21f000a5a4_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_2236fac40b"
    global _linked_fn_t2p_preload_apps_desktop_src_welcome_api_2236fac40b, unit_978244ecfe9e
    if not _linked_fn_t2p_preload_apps_desktop_src_welcome_api_2236fac40b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_preload_apps_desktop_src_welcome_api_2236fac40b = True
    with state._heap.frame(state, (local_t2p_l19777_0a7c4dfa94_0, local_t2p_l19778_a785abbba0_1, local_t2p_l19779_a046691ba1_2, local_t2p_l19780_21f000a5a4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19778_a785abbba0_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19780_21f000a5a4_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19777_0a7c4dfa94_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19780_21f000a5a4_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_preload_apps_desktop_src_welcome_api_75aed84a16(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_welcome_api_8ee9129405 = False
def fn_t2p_preload_apps_desktop_src_welcome_api_8ee9129405(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_8ee9129405"
    global _linked_fn_t2p_preload_apps_desktop_src_welcome_api_8ee9129405, unit_232313f05355
    if not _linked_fn_t2p_preload_apps_desktop_src_welcome_api_8ee9129405:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_preload_apps_desktop_src_welcome_api_8ee9129405 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_preload_apps_desktop_src_welcome_api_ts:3247")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("needsWelcome")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_preload_apps_desktop_src_welcome_api_2236fac40b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_preload_apps_desktop_src_welcome_api_2236fac40b, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_welcome_api_2236fac40b), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_welcome_api_060db49f03 = False
def fn_t2p_preload_apps_desktop_src_welcome_api_060db49f03(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_060db49f03"
    global _linked_fn_t2p_preload_apps_desktop_src_welcome_api_060db49f03, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_welcome_api_060db49f03:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_welcome_api_060db49f03 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_welcome_api_a3720e14ce(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_preload_apps_desktop_src_welcome_api_a3720e14ce, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_welcome_api_a3720e14ce), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_welcome_api_ac27c59d95(state)
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_preload_apps_desktop_src_welcome_api_ac27c59d95, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_welcome_api_ac27c59d95), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_welcome_api_fa7af0afe4(state)
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_preload_apps_desktop_src_welcome_api_fa7af0afe4, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_welcome_api_fa7af0afe4), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_welcome_api_018f9591b6(state)
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_preload_apps_desktop_src_welcome_api_018f9591b6, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_welcome_api_018f9591b6), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_welcome_api_d0af2e3c87 = False
def fn_t2p_preload_apps_desktop_src_welcome_api_d0af2e3c87(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_d0af2e3c87"
    global _linked_fn_t2p_preload_apps_desktop_src_welcome_api_d0af2e3c87, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_welcome_api_d0af2e3c87:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_welcome_api_d0af2e3c87 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("WELCOME_IPC")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_welcome_api_441e4b72f9 = False
def fn_t2p_preload_apps_desktop_src_welcome_api_441e4b72f9(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_441e4b72f9"
    global _linked_fn_t2p_preload_apps_desktop_src_welcome_api_441e4b72f9, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_welcome_api_441e4b72f9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_welcome_api_441e4b72f9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46325_65ed62ee66_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46325_65ed62ee66_1)
                    value_4 = _roots.keep(value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_welcome_api_9660cbd9e5(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_9660cbd9e5"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_preload_apps_desktop_src_welcome_api_060db49f03(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_welcome_api_36ce1d702b(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_36ce1d702b"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_preload_apps_desktop_src_welcome_api_d0af2e3c87(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_welcome_api_7665b8e68e(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_7665b8e68e"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_preload_apps_desktop_src_welcome_api_441e4b72f9(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_welcome_api_0a496db82d(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_welcome_api_0a496db82d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_preload_apps_desktop_src_welcome_api_9660cbd9e5(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
