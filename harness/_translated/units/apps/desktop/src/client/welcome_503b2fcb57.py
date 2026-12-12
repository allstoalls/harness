# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_apps_desktop_src_client_welcome_tsx_cont_39e0daefd9.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell("container")
                _roots.operands[-1].append(value_3)
                value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_2, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_5, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_9,))
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_11)
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("Error")
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(True)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_13, value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        with _roots.heap.scope_context:
                            try:
                                value_17 = "desktop welcome: missing React root"
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_17,))
                                value_19 = _Cell(value_18)
                                value_20 = _Vector([value_19], 1)
                                local_t2p_l19422_09d20df0a9_20 = _roots.bind(_Cell(value_20))
                            finally:
                                _roots.heap.poll()
                            value_22 = _roots.keep(local_t2p_l19422_09d20df0a9_20)
                            value_23 = _roots.keep(value_22)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_16, value_24)
                        _roots.operands[-1].append(value_25)
                        raise _Thrown("_exception_37f69ecb266d05", value_25, True)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886, unit_232313f05355, unit_5f1acd6a945c, unit_8bbb157562b1, unit_9da36fc45090, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_react_dom.units import index_908de47456 as unit_9da36fc45090
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = state.global____tagcompiler_target_npm_catalog_eviden_8b6bd7ec3c.get()
                        _roots.operands[-1].append(value_1)
                        value_2 = _Cell(value_1)
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell("__moduleExports")
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("__moduleExports")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_2, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l19423_b4f547af97_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l19423_b4f547af97_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "flushSync"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l19424_edcce6f4e1_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l19423_b4f547af97_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l19424_edcce6f4e1_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l19425_c60f3fbb49_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l19425_c60f3fbb49_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l19423_b4f547af97_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l19424_edcce6f4e1_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = _Cell("")
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(0.0)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(False)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(True)
                            _roots.operands[-1].append(value_36)
                            def value_37():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_apps_desktop_src_client_welcome_tsx_t2p__0d65164996(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_37()
                                return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__0d65164996, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__0d65164996), (state, ))
                            value_38 = _roots.keep(value_37())
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_32, value_33, value_34, value_35, value_36, value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l19426_b34438fc79_42 = _roots.bind(_Cell(value_42))
                        value_44 = _roots.keep(local_t2p_l19426_b34438fc79_42)
                        value_45 = _roots.keep(value_44)
                    value_46 = _Cell(value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_46)
                    _roots.operands[-1].append(value_47)
                    value_48 = _roots.keep(value_47)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("window")
                        _roots.operands[-1].append(value_1)
                        value_2 = _Cell(True)
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_1, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l19427_f1086fd88d_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l19427_f1086fd88d_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = "addEventListener"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_8,))
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_7, value_10)
                        _roots.operands[-1].append(value_11)
                        local_t2p_l19428_1dbc18fba9_11 = _roots.bind(_Cell(value_11))
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l19427_f1086fd88d_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l19428_1dbc18fba9_11.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_15, value_18)
                        _roots.operands[-1].append(value_19)
                        local_t2p_l19429_c74d1d7073_19 = _roots.bind(_Cell(value_19))
                    value_21 = local_t2p_l19429_c74d1d7073_19.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = local_t2p_l19427_f1086fd88d_3.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l19428_1dbc18fba9_11.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_30 = "pagehide"
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_30,))
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("")
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(0.0)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(False)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(True)
                            _roots.operands[-1].append(value_37)
                            def value_38():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_apps_desktop_src_client_welcome_tsx_t2p__8b23dde27b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_38()
                                return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__8b23dde27b, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__8b23dde27b), (state, ))
                            value_39 = _roots.keep(value_38())
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_33, value_34, value_35, value_36, value_37, value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_43)
                                    local_t2p_l19430_f7cff5d9bf_43 = _roots.bind(_Cell(value_43))
                                with _roots.heap.statement_context:
                                    value_45 = local_t2p_l19430_f7cff5d9bf_43.get()
                                    _roots.operands[-1].append(value_45)
                                    value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell("once")
                                    _roots.operands[-1].append(value_48)
                                    value_49 = True
                                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_49,))
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_47, value_48, value_51)
                                value_53 = local_t2p_l19430_f7cff5d9bf_43.get()
                                _roots.operands[-1].append(value_53)
                                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                _roots.operands[-1].append(value_54)
                                value_55 = _roots.keep(value_54)
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = _roots.keep(_Vector([value_32, value_42, value_56], 3))
                            local_t2p_l19431_ea83686305_57 = _roots.bind(_Cell(value_57))
                        value_59 = _roots.keep(local_t2p_l19431_ea83686305_57)
                        value_60 = _roots.keep(value_59)
                    value_61 = _Cell(value_60)
                    _roots.operands[-1].append(value_61)
                    value_62 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_23, value_26, value_29, value_61)
                    _roots.operands[-1].append(value_62)
                    value_63 = _roots.keep(value_62)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8, unit_13f76788c06e, unit_232313f05355, unit_5f1acd6a945c, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8:
        from pcc_npm_react_dom.units import client_9a27efcd6e as unit_13f76788c06e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_apps_desktop_src_client_welcome_tsx_cont_39e0daefd9.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("document")
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(True)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l19432_67a5c3605b_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l19432_67a5c3605b_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "getElementById"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l19433_e95bdbf41b_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l19432_67a5c3605b_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l19433_e95bdbf41b_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l19434_4d0cfee1af_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l19434_4d0cfee1af_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l19432_67a5c3605b_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l19433_e95bdbf41b_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = "root"
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_32,))
                            value_34 = _Cell(value_33)
                            value_35 = _Vector([value_34], 1)
                            local_t2p_l19435_bcf1dbefc2_35 = _roots.bind(_Cell(value_35))
                        finally:
                            _roots.heap.poll()
                        value_37 = _roots.keep(local_t2p_l19435_bcf1dbefc2_35)
                        value_38 = _roots.keep(value_37)
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_39)
                    _roots.operands[-1].append(value_40)
                    value_41 = _roots.keep(value_40)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2, value_42)
            with _roots.heap.statement_context:
                value_44 = fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c(state)
                local_t2p_l19436_75eeb79668_44 = value_44
            with _roots.heap.statement_context:
                value_46 = state.global_apps_desktop_src_client_welcome_tsx_root_9722dd7344.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_48 = state.global____tagcompiler_target_npm_catalog_eviden_a8ebcf09b0.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell("__moduleExports")
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell("__moduleExports")
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_49, value_50, value_51)
                        _roots.operands[-1].append(value_52)
                        local_t2p_l19437_099e93e455_52 = _roots.bind(_Cell(value_52))
                    with _roots.heap.statement_context:
                        value_54 = local_t2p_l19437_099e93e455_52.get()
                        _roots.operands[-1].append(value_54)
                        value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = "createRoot"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_57,))
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_56, value_59)
                        _roots.operands[-1].append(value_60)
                        local_t2p_l19438_49c9645984_60 = _roots.bind(_Cell(value_60))
                    with _roots.heap.statement_context:
                        value_62 = local_t2p_l19437_099e93e455_52.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l19438_49c9645984_60.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_64, value_67)
                        _roots.operands[-1].append(value_68)
                        local_t2p_l19439_d0547975dd_68 = _roots.bind(_Cell(value_68))
                    value_70 = local_t2p_l19439_d0547975dd_68.get()
                    _roots.operands[-1].append(value_70)
                    value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                    _roots.operands[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _roots.operands[-1].append(value_72)
                    value_73 = local_t2p_l19437_099e93e455_52.get()
                    _roots.operands[-1].append(value_73)
                    value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                    _roots.operands[-1].append(value_74)
                    value_75 = _Cell(value_74)
                    _roots.operands[-1].append(value_75)
                    value_76 = local_t2p_l19438_49c9645984_60.get()
                    _roots.operands[-1].append(value_76)
                    value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                    _roots.operands[-1].append(value_77)
                    value_78 = _Cell(value_77)
                    _roots.operands[-1].append(value_78)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_79 = state.global_apps_desktop_src_client_welcome_tsx_cont_39e0daefd9.get()
                            _roots.operands[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = _Cell("container")
                            _roots.operands[-1].append(value_81)
                            value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_80, value_81)
                            _roots.operands[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _roots.operands[-1].append(value_83)
                            value_84 = _roots.keep(_Vector([value_83], 1))
                            local_t2p_l19440_1d79f29272_84 = _roots.bind(_Cell(value_84))
                        value_86 = _roots.keep(local_t2p_l19440_1d79f29272_84)
                        value_87 = _roots.keep(value_86)
                    value_88 = _Cell(value_87)
                    _roots.operands[-1].append(value_88)
                    value_89 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_72, value_75, value_78, value_88)
                    _roots.operands[-1].append(value_89)
                    value_90 = _roots.keep(value_89)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_47, value_91)
            with _roots.heap.statement_context:
                value_93 = fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886(state)
                local_t2p_l19441_0c401ce2f2_93 = value_93
            with _roots.heap.statement_context:
                value_95 = fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0(state)
                local_t2p_l19442_f97ffdcf2e_95 = value_95
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35, unit_054bbff41b18, unit_13f76788c06e, unit_50eada227e89, unit_829bb147c568, unit_9da36fc45090, unit_d4e95d6e4c29
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35:
        from pcc_npm_react.units import jsx_runtime_1d47d8bc14 as unit_054bbff41b18
        from pcc_npm_react_dom.units import client_9a27efcd6e as unit_13f76788c06e
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        from harness._translated.units.packages.client.ui_theme.src.styles import gradient_shadow_text_a956c7e00b as unit_829bb147c568
        from pcc_npm_react_dom.units import index_908de47456 as unit_9da36fc45090
        from harness._translated.units.packages.client.ui_theme.src.styles import design_platform_c1ea88817d as unit_d4e95d6e4c29
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_t2p_css_6e1c27d49ddac429509474c92f69398c_5fd9a1f690.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_304a69081e.get()
                value_6 = _Cell(value_5)
                value_7 = state.global____tagcompiler_target_npm_catalog_eviden_a8ebcf09b0.get()
                value_8 = _Cell(value_7)
                value_9 = state.global____tagcompiler_target_npm_catalog_eviden_8b6bd7ec3c.get()
                value_10 = _Cell(value_9)
                value_11 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                value_12 = _Cell(value_11)
                value_13 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12], 6)
                local_t2p_l19443_6398bbe18d_13 = _roots.bind(_Cell(value_13))
            finally:
                _roots.heap.poll()
            try:
                value_15 = local_t2p_l19443_6398bbe18d_13
                _roots.operands[0].append(value_15)
                return value_15
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_welcome_tsx_t2p__ca902c01c6(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__ca902c01c6"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l19444_d84f2e2cbc_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l19444_d84f2e2cbc_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d, unit_5f1acd6a945c
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("jsx")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("react/jsx-runtime")
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__6984cbd1ca(state)
                    def clone():
                        return value_3()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__6984cbd1ca, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__6984cbd1ca), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_1, value_2, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("createRoot")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("react-dom/client")
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__bfd2739953(state)
                    def clone():
                        return value_10()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__bfd2739953, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__bfd2739953), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_8, value_9, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("flushSync")
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("react-dom")
                _roots.operands[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__f5eafd20ab(state)
                    def clone():
                        return value_17()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__f5eafd20ab, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__f5eafd20ab), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_15, value_16, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("Welcome")
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("./WelcomePage.tsx")
                _roots.operands[-1].append(value_23)
                def value_24():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77(state)
                    def clone():
                        return value_24()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_22, value_23, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _roots.keep(_Vector([value_7, value_14, value_21, value_28], 4))
                local_t2p_l19445_667e5f2852_29 = _roots.bind(_Cell(value_29))
            try:
                value_31 = local_t2p_l19445_667e5f2852_29
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6984cbd1ca = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__6984cbd1ca(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__6984cbd1ca"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6984cbd1ca, unit_054bbff41b18
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6984cbd1ca:
        from pcc_npm_react.units import jsx_runtime_1d47d8bc14 as unit_054bbff41b18
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6984cbd1ca = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__bfd2739953 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__bfd2739953(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__bfd2739953"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__bfd2739953, unit_13f76788c06e
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__bfd2739953:
        from pcc_npm_react_dom.units import client_9a27efcd6e as unit_13f76788c06e
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__bfd2739953 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____tagcompiler_target_npm_catalog_eviden_a8ebcf09b0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__f5eafd20ab = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__f5eafd20ab(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__f5eafd20ab"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__f5eafd20ab, unit_9da36fc45090
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__f5eafd20ab:
        from pcc_npm_react_dom.units import index_908de47456 as unit_9da36fc45090
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__f5eafd20ab = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____tagcompiler_target_npm_catalog_eviden_8b6bd7ec3c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77, unit_50eada227e89
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77:
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b(state, local_t2p_l19446_4461dace37_0, local_t2p_l19447_018a7a776f_1, local_t2p_l19448_558a2acab0_2):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b, unit_054bbff41b18, unit_232313f05355, unit_50eada227e89, unit_51fda80c043a, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b:
        from pcc_npm_react.units import jsx_runtime_1d47d8bc14 as unit_054bbff41b18
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b = True
    with state._heap.frame(state, (local_t2p_l19446_4461dace37_0, local_t2p_l19447_018a7a776f_1, local_t2p_l19448_558a2acab0_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = state.global_apps_desktop_src_client_welcome_tsx_root_9722dd7344.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("root")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l19449_329e0cc0c2_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l19449_329e0cc0c2_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "render"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l19450_c5c93181ad_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l19449_329e0cc0c2_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l19450_c5c93181ad_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l19451_50b946fd73_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l19451_50b946fd73_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l19449_329e0cc0c2_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l19450_c5c93181ad_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_34 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                    _roots.operands[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _roots.operands[-1].append(value_35)
                                    value_36 = _Cell("__moduleExports")
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _Cell("__moduleExports")
                                    _roots.operands[-1].append(value_37)
                                    value_38 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_35, value_36, value_37)
                                    _roots.operands[-1].append(value_38)
                                    local_t2p_l19452_1bf07f8dc0_38 = _roots.bind(_Cell(value_38))
                                with _roots.heap.statement_context:
                                    value_40 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                    _roots.operands[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _Cell("jsx")
                                    _roots.operands[-1].append(value_42)
                                    value_43 = _Cell("react/jsx-runtime")
                                    _roots.operands[-1].append(value_43)
                                    value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_41, value_42, value_43)
                                    _roots.operands[-1].append(value_44)
                                    local_t2p_l19453_a990ff763b_44 = _roots.bind(_Cell(value_44))
                                with _roots.heap.statement_context:
                                    value_46 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell("Welcome")
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _Cell("Welcome")
                                    _roots.operands[-1].append(value_49)
                                    value_50 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_47, value_48, value_49)
                                    _roots.operands[-1].append(value_50)
                                    local_t2p_l19454_23c228d56f_50 = _roots.bind(_Cell(value_50))
                                with _roots.heap.statement_context:
                                    value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_52)
                                    local_t2p_l19455_fea1455d97_52 = _roots.bind(_Cell(value_52))
                                with _roots.heap.statement_context:
                                    value_54 = local_t2p_l19455_fea1455d97_52.get()
                                    _roots.operands[-1].append(value_54)
                                    value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = _Cell("api")
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _Cell("window")
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _Cell(True)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_58, value_59)
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell("dshWelcome")
                                    _roots.operands[-1].append(value_62)
                                    value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_61, value_62)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_56, value_57, value_64)
                                try:
                                    value_66 = _Vector([], 0)
                                    local_t2p_l19456_856431d47c_66 = _roots.bind(_Cell(value_66))
                                finally:
                                    _roots.heap.poll()
                                value_68 = local_t2p_l19453_a990ff763b_44.get()
                                _roots.operands[-1].append(value_68)
                                value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                _roots.operands[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _roots.operands[-1].append(value_70)
                                value_71 = local_t2p_l19452_1bf07f8dc0_38.get()
                                _roots.operands[-1].append(value_71)
                                value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                _roots.operands[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                with _roots.heap.scope_context:
                                    try:
                                        value_74 = local_t2p_l19454_23c228d56f_50.get()
                                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                        value_76 = _Cell(value_75)
                                        value_77 = local_t2p_l19455_fea1455d97_52.get()
                                        value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                        value_79 = _Cell(value_78)
                                        value_80 = _Vector([value_76, value_79], 2)
                                        local_t2p_l19457_55c1bc32f3_80 = _roots.bind(_Cell(value_80))
                                    finally:
                                        _roots.heap.poll()
                                    value_82 = _roots.keep(local_t2p_l19457_55c1bc32f3_80)
                                    value_83 = _roots.keep(value_82)
                                value_84 = _Cell(value_83)
                                _roots.operands[-1].append(value_84)
                                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_70, value_73, value_84)
                                _roots.operands[-1].append(value_85)
                                value_86 = _roots.keep(value_85)
                            value_87 = _Cell(value_86)
                            _roots.operands[-1].append(value_87)
                            value_88 = _roots.keep(_Vector([value_87], 1))
                            local_t2p_l19458_cfaa3fcbd7_88 = _roots.bind(_Cell(value_88))
                        value_90 = _roots.keep(local_t2p_l19458_cfaa3fcbd7_88)
                        value_91 = _roots.keep(value_90)
                    value_92 = _Cell(value_91)
                    _roots.operands[-1].append(value_92)
                    value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_92)
                    _roots.operands[-1].append(value_93)
                    value_94 = _roots.keep(value_93)
            try:
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_95)
                return value_95
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_welcome_tsx_t2p__0d65164996(state, local_t2p_l19459_6e2fb41c86_0, local_t2p_l19460_94020f3f0c_1, local_t2p_l19461_534bed5398_2, local_t2p_l19462_f6465c9f66_3):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__0d65164996"
    with state._heap.frame(state, (local_t2p_l19459_6e2fb41c86_0, local_t2p_l19460_94020f3f0c_1, local_t2p_l19461_534bed5398_2, local_t2p_l19462_f6465c9f66_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19462_f6465c9f66_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19459_6e2fb41c86_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19460_94020f3f0c_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b(state, value_6, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa(state, local_t2p_l19463_28e7607478_0, local_t2p_l19464_1afcc9bfe2_1, local_t2p_l19465_5697111804_2):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa, unit_232313f05355, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa = True
    with state._heap.frame(state, (local_t2p_l19463_28e7607478_0, local_t2p_l19464_1afcc9bfe2_1, local_t2p_l19465_5697111804_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = state.global_apps_desktop_src_client_welcome_tsx_root_9722dd7344.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("root")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l19466_1e6c65aa0c_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l19466_1e6c65aa0c_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "unmount"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l19467_65f4e27932_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l19466_1e6c65aa0c_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l19467_65f4e27932_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l19468_83ab228f9c_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l19468_83ab228f9c_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l19466_1e6c65aa0c_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l19467_65f4e27932_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = _Vector([], 0)
                            local_t2p_l19469_f946630925_34 = _roots.bind(_Cell(value_34))
                        finally:
                            _roots.heap.poll()
                        value_36 = _roots.keep(local_t2p_l19469_f946630925_34)
                        value_37 = _roots.keep(value_36)
                    value_38 = _Cell(value_37)
                    _roots.operands[-1].append(value_38)
                    value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = _roots.keep(value_39)
            try:
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_41)
                return value_41
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_welcome_tsx_t2p__8b23dde27b(state, local_t2p_l19470_9fe697d787_0, local_t2p_l19471_5abc31e278_1, local_t2p_l19472_1c31ba3431_2, local_t2p_l19473_a774420f90_3):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__8b23dde27b"
    with state._heap.frame(state, (local_t2p_l19470_9fe697d787_0, local_t2p_l19471_5abc31e278_1, local_t2p_l19472_1c31ba3431_2, local_t2p_l19473_a774420f90_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19473_a774420f90_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19470_9fe697d787_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19471_5abc31e278_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa(state, value_6, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_welcome_tsx_t2p__de07906799(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__de07906799"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18 = False
def fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18"
    global _linked_fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35(state)
                    def clone():
                        return value_3()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8(state)
                    def clone():
                        return value_6()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__ca902c01c6(state)
                    def clone():
                        return value_12()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__ca902c01c6, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__ca902c01c6), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d(state)
                    def clone():
                        return value_15()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b = False
def fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("container")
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

_linked_fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2 = False
def fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("root")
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

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46323_8a38c131e0_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46323_8a38c131e0_1)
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

def fn_apps_desktop_src_client_welcome_tsx__ini_54f0f471be(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx__ini_54f0f471be"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_welcome_tsx_t2p__9abedf9520(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__9abedf9520"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_welcome_tsx_t2p__f02481d259(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__f02481d259"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_welcome_tsx_t2p__bacfff6be0(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__bacfff6be0"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_welcome_tsx_t2p__6deb105091(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__6deb105091"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_apps_desktop_src_client_welcome_tsx__ini_54f0f471be(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
