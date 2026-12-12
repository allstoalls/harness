# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_5e2eede0ed = False
def fn_t2p_main_apps_desktop_src_welcome_window_5e2eede0ed(state, local_t2p_l20536_60a0d1def5_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_5e2eede0ed"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_5e2eede0ed, unit_14f30558c94e, unit_803c31a50557, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_5e2eede0ed:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_6 as unit_14f30558c94e
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_3 as unit_803c31a50557
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_5e2eede0ed = True
    with state._heap.frame(state, (local_t2p_l20536_60a0d1def5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20536_60a0d1def5_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_5)
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l20536_60a0d1def5_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_1b5d37d88f(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_1b5d37d88f, invoke, clone, state._function_code(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_1b5d37d88f), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l20536_60a0d1def5_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5, invoke, clone, state._function_code(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_08cfb13e0a = False
def fn_t2p_main_apps_desktop_src_welcome_window_08cfb13e0a(state, local_t2p_l20544_e962ed9dd5_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_08cfb13e0a"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_08cfb13e0a, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_08cfb13e0a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_08cfb13e0a = True
    with state._heap.frame(state, (local_t2p_l20544_e962ed9dd5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20544_e962ed9dd5_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l20544_e962ed9dd5_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_3, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_e916be7e93 = False
def fn_t2p_main_apps_desktop_src_welcome_window_e916be7e93(state, local_t2p_l20596_072abd3bcf_0, local_t2p_l20597_795bb1bcbf_1, local_t2p_l20598_d6276882ef_2, local_t2p_l20599_ef27d89ec6_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_e916be7e93"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_e916be7e93, unit_69df59563998
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_e916be7e93:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_a as unit_69df59563998
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_e916be7e93 = True
    with state._heap.frame(state, (local_t2p_l20596_072abd3bcf_0, local_t2p_l20597_795bb1bcbf_1, local_t2p_l20598_d6276882ef_2, local_t2p_l20599_ef27d89ec6_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20599_ef27d89ec6_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20596_072abd3bcf_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20597_795bb1bcbf_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_642fb624d1(state, value_6, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_433e9c32d1 = False
def fn_t2p_main_apps_desktop_src_welcome_window_433e9c32d1(state, local_t2p_l20679_9543fa3d69_0, local_t2p_l20680_dbf66db0b7_1, local_t2p_l20681_d126e3123d_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_433e9c32d1"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_433e9c32d1, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_433e9c32d1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_433e9c32d1 = True
    with state._heap.frame(state, (local_t2p_l20679_9543fa3d69_0, local_t2p_l20680_dbf66db0b7_1, local_t2p_l20681_d126e3123d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20681_d126e3123d_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20681_d126e3123d_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_b5f5db85e0 = False
def fn_t2p_main_apps_desktop_src_welcome_window_b5f5db85e0(state, local_t2p_l20696_1406f30ee6_0, local_t2p_l20697_47bb435557_1, local_t2p_l20698_37819013df_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_b5f5db85e0"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_b5f5db85e0, unit_a28d0c353178, unit_f1a2a2acaf48
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_b5f5db85e0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_b5f5db85e0 = True
    with state._heap.frame(state, (local_t2p_l20696_1406f30ee6_0, local_t2p_l20697_47bb435557_1, local_t2p_l20698_37819013df_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20698_37819013df_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20696_1406f30ee6_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20697_47bb435557_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_254cc6c69a(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_254cc6c69a, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_254cc6c69a), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_fc5f79ddb8 = False
def fn_t2p_main_apps_desktop_src_welcome_window_fc5f79ddb8(state, local_t2p_l20791_23e1486056_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_fc5f79ddb8"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_fc5f79ddb8, unit_232313f05355, unit_27b754acc311, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_724c510fddfa, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_fc5f79ddb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src import welcome_api_25c3099369 as unit_27b754acc311
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_fc5f79ddb8 = True
    with state._heap.frame(state, (local_t2p_l20791_23e1486056_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("ipcMain")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l20792_037c0004bd_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l20792_037c0004bd_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = "handle"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_8,))
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_7, value_10)
                        _roots.operands[-1].append(value_11)
                        local_t2p_l20793_cc4580b20c_11 = _roots.bind(_Cell(value_11))
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l20792_037c0004bd_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l20793_cc4580b20c_11.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_15, value_18)
                        _roots.operands[-1].append(value_19)
                        local_t2p_l20794_928753f96a_19 = _roots.bind(_Cell(value_19))
                    value_21 = local_t2p_l20794_928753f96a_19.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = local_t2p_l20792_037c0004bd_3.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l20793_cc4580b20c_11.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_30 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_33)
                            value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_31, value_32, value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("skip")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(1.0)
                            _roots.operands[-1].append(value_40)
                            value_41 = local_t2p_l20791_23e1486056_0.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell("operations_2309")
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_42, value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l20791_23e1486056_0.get()
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell("assertSender_2970")
                            _roots.operands[-1].append(value_48)
                            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_47, value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _roots.operands[-1].append(value_50)
                            def value_51(capture0, capture1):
                                def invoke(argument2, argument3):
                                    return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_aa9f581678(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                def clone():
                                    value_52 = capture0.get()
                                    value_53 = _Cell(value_52)
                                    value_54 = capture1.get()
                                    value_55 = _Cell(value_54)
                                    return value_51(value_53, value_55)
                                return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_aa9f581678, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_aa9f581678), (state, capture0, capture1,))
                            value_56 = _roots.keep(value_51(value_45, value_50))
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_39, value_40, value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_38, value_59], 2))
                            local_t2p_l20795_32028ccc68_60 = _roots.bind(_Cell(value_60))
                        value_62 = _roots.keep(local_t2p_l20795_32028ccc68_60)
                        value_63 = _roots.keep(value_62)
                    value_64 = _Cell(value_63)
                    _roots.operands[-1].append(value_64)
                    value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_23, value_26, value_29, value_64)
                    _roots.operands[-1].append(value_65)
                    value_66 = _roots.keep(value_65)
            with _roots.heap.statement_context:
                value_67 = local_t2p_l20791_23e1486056_0.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                def value_69():
                    def invoke(argument0):
                        return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_5935c094c3(state, _Cell(argument0))
                    def clone():
                        return value_69()
                    return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_5935c094c3, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_5935c094c3), (state, ))
                value_70 = _roots.keep(value_69())
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_68, value_71)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_05329f3951 = False
def fn_t2p_main_apps_desktop_src_welcome_window_05329f3951(state, local_t2p_l20816_31ef77ace1_0, local_t2p_l20817_c067ba49c1_1, local_t2p_l20818_da10854d59_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_05329f3951"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_05329f3951, unit_724c510fddfa, unit_978244ecfe9e, unit_a28d0c353178, unit_f1a2a2acaf48
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_05329f3951:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_05329f3951 = True
    with state._heap.frame(state, (local_t2p_l20816_31ef77ace1_0, local_t2p_l20817_c067ba49c1_1, local_t2p_l20818_da10854d59_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20818_da10854d59_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_7)
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l20818_da10854d59_2.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l20816_31ef77ace1_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l20817_c067ba49c1_1.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_4f6610b922(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_4f6610b922, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_4f6610b922), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_21)
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l20818_da10854d59_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l20816_31ef77ace1_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l20817_c067ba49c1_1.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_e091148506(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_e091148506, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_e091148506), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_3ebcf0a31c = False
def fn_t2p_main_apps_desktop_src_welcome_window_3ebcf0a31c(state, local_t2p_l20831_1a920c0a01_0, local_t2p_l20832_c6cb6b3925_1, local_t2p_l20833_63cee9feec_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_3ebcf0a31c"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_3ebcf0a31c, unit_0df8c66bf139, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_3ebcf0a31c:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_4 as unit_0df8c66bf139
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_3ebcf0a31c = True
    with state._heap.frame(state, (local_t2p_l20831_1a920c0a01_0, local_t2p_l20832_c6cb6b3925_1, local_t2p_l20833_63cee9feec_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20833_63cee9feec_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20831_1a920c0a01_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20832_c6cb6b3925_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_4dc7411ed2(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_4dc7411ed2, invoke, clone, state._function_code(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_4dc7411ed2), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_65d7db4be7 = False
def fn_t2p_main_apps_desktop_src_welcome_window_65d7db4be7(state, local_t2p_l20914_156b1e4061_0, local_t2p_l20915_851ba1fd34_1, local_t2p_l20916_257f1899be_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_65d7db4be7"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_65d7db4be7, unit_232313f05355, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e67739e3bc52, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_65d7db4be7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_c as unit_e67739e3bc52
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_65d7db4be7 = True
    with state._heap.frame(state, (local_t2p_l20914_156b1e4061_0, local_t2p_l20915_851ba1fd34_1, local_t2p_l20916_257f1899be_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20916_257f1899be_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l20914_156b1e4061_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l20917_2910fc80d4_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20917_2910fc80d4_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "analytics"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l20918_0c13fd5f66_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20917_2910fc80d4_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l20918_0c13fd5f66_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l20919_fddae197d7_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l20919_fddae197d7_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                    value_28 = value_27 == 0
                    value_29 = value_28
                    if not value_28:
                        value_30 = local_t2p_l20919_fddae197d7_24.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._read_tag_37f69ecb266d05(value_30, _roots.operands[-1])
                        value_32 = value_31 == 1
                        value_29 = value_32
                    if value_29:
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_34)
                        value_33 = value_34
                    else:
                        value_35 = local_t2p_l20919_fddae197d7_24.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = local_t2p_l20917_2910fc80d4_8.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = local_t2p_l20918_0c13fd5f66_16.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_44 = local_t2p_l20916_257f1899be_2.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell("eventName_3410")
                                _roots.operands[-1].append(value_46)
                                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_45, value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_49)
                                        local_t2p_l20920_791cb049a1_49 = _roots.bind(_Cell(value_49))
                                    value_51 = local_t2p_l20920_791cb049a1_49.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _roots.keep(value_52)
                                value_54 = _Cell(value_53)
                                _roots.operands[-1].append(value_54)
                                value_55 = _roots.keep(_Vector([value_48, value_54], 2))
                                local_t2p_l20921_3c95052c01_55 = _roots.bind(_Cell(value_55))
                            value_57 = _roots.keep(local_t2p_l20921_3c95052c01_55)
                            value_58 = _roots.keep(value_57)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_37, value_40, value_43, value_59)
                        _roots.operands[-1].append(value_60)
                        value_33 = value_60
                    value_61 = _roots.keep(value_33)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_62)
            with _roots.heap.statement_context:
                value_64 = local_t2p_l20916_257f1899be_2.get()
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l20914_156b1e4061_0.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l20915_851ba1fd34_1.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                def value_70(capture0, capture1):
                    def invoke(argument2):
                        return unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_e369278377(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_71 = capture0.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture1.get()
                        value_74 = _Cell(value_73)
                        return value_70(value_72, value_74)
                    return _Function(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_e369278377, invoke, clone, state._function_code(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_e369278377), (state, capture0, capture1,))
                value_75 = _roots.keep(value_70(value_67, value_69))
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_65, value_76)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_9ff2420e21 = False
def fn_t2p_main_apps_desktop_src_welcome_window_9ff2420e21(state, local_t2p_l20935_dfc7679696_0, local_t2p_l20936_dee6f239a6_1, local_t2p_l20937_9ec3dc01fe_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_9ff2420e21"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_9ff2420e21, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_e67739e3bc52, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_9ff2420e21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_c as unit_e67739e3bc52
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_9ff2420e21 = True
    with state._heap.frame(state, (local_t2p_l20935_dfc7679696_0, local_t2p_l20936_dee6f239a6_1, local_t2p_l20937_9ec3dc01fe_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20937_9ec3dc01fe_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_6 = local_t2p_l20937_9ec3dc01fe_2.get()
                                _roots.operands[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell("eventName_3410")
                                _roots.operands[-1].append(value_8)
                                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                                _roots.operands[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _roots.operands[-1].append(value_10)
                                value_11 = "auth_page_view"
                                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                                _roots.operands[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _roots.operands[-1].append(value_13)
                                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_10, value_13)
                                value_15 = value_14
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_15,))
                                _roots.operands[-1].append(value_16)
                                local_t2p_l20938_c059849d9e_16 = _roots.bind(_Cell(value_16))
                            value_18 = local_t2p_l20938_c059849d9e_16.get()
                            _roots.operands[-1].append(value_18)
                            value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_20)
                            if value_21:
                                value_23 = local_t2p_l20938_c059849d9e_16.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_22 = value_24
                            else:
                                value_25 = local_t2p_l20937_9ec3dc01fe_2.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = _Cell("eventName_3410")
                                _roots.operands[-1].append(value_27)
                                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_26, value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = "api_key_save_click"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_30,))
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_29, value_32)
                                value_34 = value_33
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_34,))
                                _roots.operands[-1].append(value_35)
                                value_22 = value_35
                            value_36 = _roots.keep(value_22)
                        local_t2p_l20939_4bad63cb1e_36 = _roots.bind(_Cell(value_36))
                    value_38 = local_t2p_l20939_4bad63cb1e_36.get()
                    _roots.operands[-1].append(value_38)
                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                    _roots.operands[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _roots.operands[-1].append(value_40)
                    value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_40)
                    if value_41:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_43 = _Cell("Object")
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(True)
                                _roots.operands[-1].append(value_44)
                                value_45 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_43, value_44)
                                _roots.operands[-1].append(value_45)
                                local_t2p_l20940_c487e88d19_45 = _roots.bind(_Cell(value_45))
                            with _roots.heap.statement_context:
                                value_47 = local_t2p_l20940_c487e88d19_45.get()
                                _roots.operands[-1].append(value_47)
                                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                value_50 = "keys"
                                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_50,))
                                _roots.operands[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _roots.operands[-1].append(value_52)
                                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_49, value_52)
                                _roots.operands[-1].append(value_53)
                                local_t2p_l20941_dbbe6b961e_53 = _roots.bind(_Cell(value_53))
                            with _roots.heap.statement_context:
                                value_55 = local_t2p_l20940_c487e88d19_45.get()
                                _roots.operands[-1].append(value_55)
                                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _roots.operands[-1].append(value_57)
                                value_58 = local_t2p_l20941_dbbe6b961e_53.get()
                                _roots.operands[-1].append(value_58)
                                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                                _roots.operands[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _roots.operands[-1].append(value_60)
                                value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_57, value_60)
                                _roots.operands[-1].append(value_61)
                                local_t2p_l20942_1511a44cc0_61 = _roots.bind(_Cell(value_61))
                            value_63 = local_t2p_l20942_1511a44cc0_61.get()
                            _roots.operands[-1].append(value_63)
                            value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                            _roots.operands[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _roots.operands[-1].append(value_65)
                            value_66 = local_t2p_l20940_c487e88d19_45.get()
                            _roots.operands[-1].append(value_66)
                            value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                            _roots.operands[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _roots.operands[-1].append(value_68)
                            value_69 = local_t2p_l20941_dbbe6b961e_53.get()
                            _roots.operands[-1].append(value_69)
                            value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                            _roots.operands[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _roots.operands[-1].append(value_71)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_72 = local_t2p_l20937_9ec3dc01fe_2.get()
                                    _roots.operands[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _roots.operands[-1].append(value_73)
                                    value_74 = _Cell("attributes_3430")
                                    _roots.operands[-1].append(value_74)
                                    value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_73, value_74)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = _roots.keep(_Vector([value_76], 1))
                                    local_t2p_l20943_33781bd1c7_77 = _roots.bind(_Cell(value_77))
                                value_79 = _roots.keep(local_t2p_l20943_33781bd1c7_77)
                                value_80 = _roots.keep(value_79)
                            value_81 = _Cell(value_80)
                            _roots.operands[-1].append(value_81)
                            value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_65, value_68, value_71, value_81)
                            _roots.operands[-1].append(value_82)
                            value_83 = _roots.keep(value_82)
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = _Cell("length")
                        _roots.operands[-1].append(value_85)
                        value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_84, value_85)
                        _roots.operands[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _roots.operands[-1].append(value_87)
                        value_88 = 0.0
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_88,))
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_87, value_90)
                        value_92 = value_91
                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_92,))
                        _roots.operands[-1].append(value_93)
                        value_42 = value_93
                    else:
                        value_94 = local_t2p_l20939_4bad63cb1e_36.get()
                        _roots.operands[-1].append(value_94)
                        value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                        _roots.operands[-1].append(value_95)
                        value_42 = value_95
                    value_96 = _roots.keep(value_42)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_97)
            with _roots.heap.statement_context:
                value_99 = local_t2p_l20937_9ec3dc01fe_2.get()
                _roots.operands[-1].append(value_99)
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                value_101 = local_t2p_l20935_dfc7679696_0.get()
                _roots.operands[-1].append(value_101)
                value_102 = _Cell(value_101)
                _roots.operands[-1].append(value_102)
                value_103 = local_t2p_l20936_dee6f239a6_1.get()
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                def value_105(capture0, capture1):
                    def invoke(argument2):
                        return unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_3165b35d71(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_106 = capture0.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture1.get()
                        value_109 = _Cell(value_108)
                        return value_105(value_107, value_109)
                    return _Function(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_3165b35d71, invoke, clone, state._function_code(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_3165b35d71), (state, capture0, capture1,))
                value_110 = _roots.keep(value_105(value_102, value_104))
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_100, value_111)
            return None
        except _Return as returned:
            return returned.value
