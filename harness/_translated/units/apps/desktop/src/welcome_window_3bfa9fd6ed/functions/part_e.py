# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_1b1b086492 = False
def fn_t2p_main_apps_desktop_src_welcome_window_1b1b086492(state):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_1b1b086492"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_1b1b086492, unit_0471400225de, unit_5f1acd6a945c, unit_ca9fd11e9478, unit_f1a2a2acaf48
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_1b1b086492:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_1b1b086492 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("welcomeWindowOptions")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("welcomeWindowOptions_723")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_a64408bce4(state)
                    def clone():
                        return value_5()
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_a64408bce4, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_a64408bce4), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("openWelcomeWindow")
                _roots.operands[-1].append(value_10)
                value_11 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("openWelcomeWindow_2268")
                _roots.operands[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_96c0376396(state)
                    def clone():
                        return value_14()
                    return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_96c0376396, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_96c0376396), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_10, value_12, value_13, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _roots.keep(_Vector([value_9, value_18], 2))
                local_t2p_l20519_a284c42a82_19 = _roots.bind(_Cell(value_19))
            try:
                value_21 = local_t2p_l20519_a284c42a82_19
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_416a6a7b5d = False
def fn_t2p_main_apps_desktop_src_welcome_window_416a6a7b5d(state):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_416a6a7b5d"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_416a6a7b5d, unit_ca9fd11e9478
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_416a6a7b5d:
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_416a6a7b5d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_welcome_window_aa9d377e0d = False
def fn_t2p_main_apps_desktop_src_welcome_window_aa9d377e0d(state, local_t2p_l20521_ec3ccc1024_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_aa9d377e0d"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_aa9d377e0d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_aa9d377e0d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_aa9d377e0d = True
    with state._heap.frame(state, (local_t2p_l20521_ec3ccc1024_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20521_ec3ccc1024_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_3, value_5)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_2ab3fe119e = False
def fn_t2p_main_apps_desktop_src_welcome_window_2ab3fe119e(state, local_t2p_l20573_a91868c4db_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_2ab3fe119e"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_2ab3fe119e, unit_14f30558c94e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_2ab3fe119e:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_6 as unit_14f30558c94e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_2ab3fe119e = True
    with state._heap.frame(state, (local_t2p_l20573_a91868c4db_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20573_a91868c4db_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_d1431a5ce7(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_d1431a5ce7, invoke, clone, state._function_code(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_d1431a5ce7), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_3, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_4b1e1d3acf = False
def fn_t2p_main_apps_desktop_src_welcome_window_4b1e1d3acf(state, local_t2p_l20583_d629770d09_0, local_t2p_l20584_f5f6e1824c_1, local_t2p_l20585_63806013aa_2, local_t2p_l20586_c00759abaa_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_4b1e1d3acf"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_4b1e1d3acf, unit_0471400225de, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_4b1e1d3acf:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_4b1e1d3acf = True
    with state._heap.frame(state, (local_t2p_l20583_d629770d09_0, local_t2p_l20584_f5f6e1824c_1, local_t2p_l20585_63806013aa_2, local_t2p_l20586_c00759abaa_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20586_c00759abaa_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20583_d629770d09_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20584_f5f6e1824c_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20586_c00759abaa_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_58cc3e43e4(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_81dc4f029d = False
def fn_t2p_main_apps_desktop_src_welcome_window_81dc4f029d(state, local_t2p_l20610_f20f3f742c_0, local_t2p_l20611_c6122e5195_1, local_t2p_l20612_e3f0d73ded_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_81dc4f029d"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_81dc4f029d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_81dc4f029d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_81dc4f029d = True
    with state._heap.frame(state, (local_t2p_l20610_f20f3f742c_0, local_t2p_l20611_c6122e5195_1, local_t2p_l20612_e3f0d73ded_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20612_e3f0d73ded_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_2eb26d1e02 = False
def fn_t2p_main_apps_desktop_src_welcome_window_2eb26d1e02(state, local_t2p_l20748_ac6b114f26_0, local_t2p_l20749_82c822d973_1, local_t2p_l20750_d192574c93_2, local_t2p_l20751_da718b1c02_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_2eb26d1e02"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_2eb26d1e02, unit_978244ecfe9e, unit_a28d0c353178, unit_f1a2a2acaf48
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_2eb26d1e02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_2eb26d1e02 = True
    with state._heap.frame(state, (local_t2p_l20748_ac6b114f26_0, local_t2p_l20749_82c822d973_1, local_t2p_l20750_d192574c93_2, local_t2p_l20751_da718b1c02_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20750_d192574c93_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20751_da718b1c02_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l20752_169f02b9f8_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l20752_169f02b9f8_10.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell("@t2:async:4684:4689:parameterInput")
                            _roots.operands[-1].append(value_16)
                            value_17 = local_t2p_l20751_da718b1c02_3.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(0.0)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_15, value_16, value_21)
                        with _roots.heap.statement_context:
                            value_23 = local_t2p_l20752_169f02b9f8_10.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("event_4684")
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell("event")
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(True)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_24, value_25, value_26, value_27)
                        with _roots.heap.statement_context:
                            value_29 = local_t2p_l20752_169f02b9f8_10.get()
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = local_t2p_l20748_ac6b114f26_0.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = local_t2p_l20749_82c822d973_1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            def value_35(capture0, capture1):
                                def invoke(argument2):
                                    return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_8959bb02db(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_36 = capture0.get()
                                    value_37 = _Cell(value_36)
                                    value_38 = capture1.get()
                                    value_39 = _Cell(value_38)
                                    return value_35(value_37, value_39)
                                return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_8959bb02db, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_8959bb02db), (state, capture0, capture1,))
                            value_40 = _roots.keep(value_35(value_32, value_34))
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_30, value_41)
                            _roots.operands[-1].append(value_42)
                            raise _Return(value_42)
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20753_aa674eeaa6_42 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_44 = local_t2p_l20752_169f02b9f8_10.get()
                                    _roots.operands[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _roots.operands[-1].append(value_45)
                                    value_46 = local_t2p_l20753_aa674eeaa6_42.get()
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_45, value_48)
                                with _roots.heap.statement_context:
                                    value_50 = local_t2p_l20752_169f02b9f8_10.get()
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_51)
                                    _roots.operands[-1].append(value_52)
                                    raise _Return(value_52)
                        else:
                            raise
                except BaseException as value_13:
                    value_12 = value_13
                if not isinstance(value_12, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_12):
                            pass
                    except BaseException as value_13:
                        value_12 = value_13
                if value_12 is not None:
                    raise value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_375169f6aa = False
def fn_t2p_main_apps_desktop_src_welcome_window_375169f6aa(state, local_t2p_l20762_c5dc420f79_0, local_t2p_l20763_f3b42efe76_1, local_t2p_l20764_7bedb63348_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_375169f6aa"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_375169f6aa, unit_a28d0c353178, unit_f1a2a2acaf48
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_375169f6aa:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_375169f6aa = True
    with state._heap.frame(state, (local_t2p_l20762_c5dc420f79_0, local_t2p_l20763_f3b42efe76_1, local_t2p_l20764_7bedb63348_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20764_7bedb63348_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20764_7bedb63348_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20762_c5dc420f79_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l20763_f3b42efe76_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_d89e4fa588(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_d89e4fa588, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_d89e4fa588), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_5, value_9, value_20)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_591b4345db = False
def fn_t2p_main_apps_desktop_src_welcome_window_591b4345db(state, local_t2p_l20840_bd4a6b7c90_0, local_t2p_l20841_b483fcb32a_1, local_t2p_l20842_2dc133c402_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_591b4345db"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_591b4345db, unit_41ac5c69043b, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_591b4345db:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_5 as unit_41ac5c69043b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_591b4345db = True
    with state._heap.frame(state, (local_t2p_l20840_bd4a6b7c90_0, local_t2p_l20841_b483fcb32a_1, local_t2p_l20842_2dc133c402_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20842_2dc133c402_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("event_4344")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20842_2dc133c402_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20842_2dc133c402_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20840_bd4a6b7c90_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20841_b483fcb32a_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_0bbbff9ac6(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_0bbbff9ac6, invoke, clone, state._function_code(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_0bbbff9ac6), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_0fd4649fec = False
def fn_t2p_main_apps_desktop_src_welcome_window_0fd4649fec(state, local_t2p_l20843_bef307045b_0, local_t2p_l20844_5bbae7881d_1, local_t2p_l20845_6f126e8e09_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_0fd4649fec"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_0fd4649fec, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_0fd4649fec:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_0fd4649fec = True
    with state._heap.frame(state, (local_t2p_l20843_bef307045b_0, local_t2p_l20844_5bbae7881d_1, local_t2p_l20845_6f126e8e09_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20845_6f126e8e09_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20845_6f126e8e09_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:4344:4349:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20845_6f126e8e09_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20843_bef307045b_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20844_5bbae7881d_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_main_apps_desktop_src_welcome_window_591b4345db(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(fn_t2p_main_apps_desktop_src_welcome_window_591b4345db, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_welcome_window_591b4345db), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_9ebdb3dcf8 = False
def fn_t2p_main_apps_desktop_src_welcome_window_9ebdb3dcf8(state, local_t2p_l20880_41104af5cb_0, local_t2p_l20881_26202db77a_1, local_t2p_l20882_ece1d87cea_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_9ebdb3dcf8"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_9ebdb3dcf8, unit_41ac5c69043b, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_9ebdb3dcf8:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_5 as unit_41ac5c69043b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_9ebdb3dcf8 = True
    with state._heap.frame(state, (local_t2p_l20880_41104af5cb_0, local_t2p_l20881_26202db77a_1, local_t2p_l20882_ece1d87cea_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20882_ece1d87cea_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20882_ece1d87cea_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:4229:4234:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20882_ece1d87cea_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20880_41104af5cb_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20881_26202db77a_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_2ff568de51(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_2ff568de51, invoke, clone, state._function_code(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_2ff568de51), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_3140c4810b = False
def fn_t2p_main_apps_desktop_src_welcome_window_3140c4810b(state, local_t2p_l20908_2d8831042e_0, local_t2p_l20909_d89819b0b3_1, local_t2p_l20910_11151049f2_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_3140c4810b"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_3140c4810b, unit_a28d0c353178, unit_e67739e3bc52
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_3140c4810b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_c as unit_e67739e3bc52
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_3140c4810b = True
    with state._heap.frame(state, (local_t2p_l20908_2d8831042e_0, local_t2p_l20909_d89819b0b3_1, local_t2p_l20910_11151049f2_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20910_11151049f2_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20908_2d8831042e_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20909_d89819b0b3_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_772dc1840c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_772dc1840c, invoke, clone, state._function_code(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_772dc1840c), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7f16c655 = False
def fn_t2p_main_apps_desktop_src_welcome_window_7f7f16c655(state, local_t2p_l20965_36b8d72b53_0, local_t2p_l20966_fe17409c65_1, local_t2p_l20967_a47486a391_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_7f7f16c655"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7f16c655, unit_0df8c66bf139, unit_41ac5c69043b, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7f16c655:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_4 as unit_0df8c66bf139
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_5 as unit_41ac5c69043b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7f16c655 = True
    with state._heap.frame(state, (local_t2p_l20965_36b8d72b53_0, local_t2p_l20966_fe17409c65_1, local_t2p_l20967_a47486a391_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20967_a47486a391_2.get()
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
                        value_9 = local_t2p_l20967_a47486a391_2.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l20965_36b8d72b53_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l20966_fe17409c65_1.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_3ac2857321(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_3ac2857321, invoke, clone, state._function_code(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_3ac2857321), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_21)
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l20967_a47486a391_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l20965_36b8d72b53_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l20966_fe17409c65_1.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_0bc967ccdc(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_0bc967ccdc, invoke, clone, state._function_code(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_0bc967ccdc), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_9b0339886c = False
def fn_t2p_main_apps_desktop_src_welcome_window_9b0339886c(state, local_t2p_l21077_be650b5112_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_9b0339886c"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_9b0339886c, unit_0e7b8e6c438b, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_9b0339886c:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_7 as unit_0e7b8e6c438b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_9b0339886c = True
    with state._heap.frame(state, (local_t2p_l21077_be650b5112_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21077_be650b5112_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("active_2509")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21077_be650b5112_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21077_be650b5112_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_1e3f72eb8c(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_1e3f72eb8c, invoke, clone, state._function_code(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_1e3f72eb8c), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_f680f43f3d = False
def fn_t2p_main_apps_desktop_src_welcome_window_f680f43f3d(state):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_f680f43f3d"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_f680f43f3d, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_f680f43f3d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_f680f43f3d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("disposeActiveHandlers")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(True)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value
