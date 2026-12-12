# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_update_window__6d8899cb9c = False
def fn_t2p_main_apps_desktop_src_update_window__6d8899cb9c(state, local_t2p_l21849_fc1998c584_0, local_t2p_l21850_49d93a5990_1):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__6d8899cb9c"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__6d8899cb9c, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__6d8899cb9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__6d8899cb9c = True
    with state._heap.frame(state, (local_t2p_l21849_fc1998c584_0, local_t2p_l21850_49d93a5990_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21849_fc1998c584_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21850_49d93a5990_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l21851_064a99c722_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l21851_064a99c722_8.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell("@t2:async:854:874:parameterInput")
                            _roots.operands[-1].append(value_14)
                            value_15 = local_t2p_l21850_49d93a5990_1.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_13, value_14, value_19)
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l21851_064a99c722_8.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell("@t2:async:876:898:parameterInput")
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l21850_49d93a5990_1.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _roots.operands[-1].append(value_26)
                            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_22, value_23, value_28)
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l21851_064a99c722_8.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("window_854")
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("window")
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(True)
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_31, value_32, value_33, value_34)
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l21851_064a99c722_8.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("timeoutMessage_876")
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("timeoutMessage")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(True)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_37, value_38, value_39, value_40)
                        with _roots.heap.statement_context:
                            value_42 = local_t2p_l21851_064a99c722_8.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            def value_44():
                                def invoke(argument0):
                                    return fn_t2p_main_apps_desktop_src_update_window__5b01d994ec(state, _Cell(argument0))
                                def clone():
                                    return value_44()
                                return _Function(fn_t2p_main_apps_desktop_src_update_window__5b01d994ec, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__5b01d994ec), (state, ))
                            value_45 = _roots.keep(value_44())
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_43, value_46)
                            _roots.operands[-1].append(value_47)
                            raise _Return(value_47)
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21852_19dcefcee6_47 = _roots.bind(_Cell(value_11.value))
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l21851_064a99c722_8.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = local_t2p_l21852_19dcefcee6_47.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _roots.operands[-1].append(value_53)
                                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_50, value_53)
                                with _roots.heap.statement_context:
                                    value_55 = local_t2p_l21851_064a99c722_8.get()
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_56)
                                    _roots.operands[-1].append(value_57)
                                    raise _Return(value_57)
                        else:
                            raise
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__78c58177da = False
def fn_t2p_main_apps_desktop_src_update_window__78c58177da(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__78c58177da"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__78c58177da, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__78c58177da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_window__78c58177da = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_update_window__9f6dfc94fa.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = 5000.0
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_3,))
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2, value_5)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__c25509c0c7 = False
def fn_t2p_main_apps_desktop_src_update_window__c25509c0c7(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__c25509c0c7"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__c25509c0c7, unit_548e0b0694cf
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__c25509c0c7:
        from harness._translated.units.apps.desktop.src import update_error_0efadc67e5 as unit_548e0b0694cf
        _linked_fn_t2p_main_apps_desktop_src_update_window__c25509c0c7 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l21853_956f1980ba_3 = _roots.bind(_Cell(value_3))
            finally:
                _roots.heap.poll()
            try:
                value_5 = local_t2p_l21853_956f1980ba_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__1c77893579 = False
def fn_t2p_main_apps_desktop_src_update_window__1c77893579(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__1c77893579"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__1c77893579, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__1c77893579:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_window__1c77893579 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_update_window__c19ed29ecc.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_main_apps_desktop_src_update_window__c19ed29ecc.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_main_apps_desktop_src_update_window__c19ed29ecc.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__877fb1ecae = False
def fn_t2p_main_apps_desktop_src_update_window__877fb1ecae(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__877fb1ecae"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__877fb1ecae, unit_5f1acd6a945c
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__877fb1ecae:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_main_apps_desktop_src_update_window__877fb1ecae = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("prepareDesktopUpdateWindow")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_t2p_main_apps_desktop_src_update_window__c19ed29ecc.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("prepareDesktopUpdateWindow_827")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_window__b11569084e(state)
                    def clone():
                        return value_5()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__b11569084e, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__b11569084e), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l21854_617e0006bf_10 = _roots.bind(_Cell(value_10))
            try:
                value_12 = local_t2p_l21854_617e0006bf_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__4560ebe517 = False
def fn_t2p_main_apps_desktop_src_update_window__4560ebe517(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__4560ebe517"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__4560ebe517, unit_5f1acd6a945c
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__4560ebe517:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_main_apps_desktop_src_update_window__4560ebe517 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("DesktopUpdatePreparationError")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("./update-error.ts")
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_window__9ecb9f7143(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__9ecb9f7143, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__9ecb9f7143), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_1, value_2, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(_Vector([value_7], 1))
                local_t2p_l21855_03f26d5f96_8 = _roots.bind(_Cell(value_8))
            try:
                value_10 = local_t2p_l21855_03f26d5f96_8
                _roots.operands[0].append(value_10)
                return value_10
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__9ecb9f7143 = False
def fn_t2p_main_apps_desktop_src_update_window__9ecb9f7143(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__9ecb9f7143"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__9ecb9f7143, unit_548e0b0694cf
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__9ecb9f7143:
        from harness._translated.units.apps.desktop.src import update_error_0efadc67e5 as unit_548e0b0694cf
        _linked_fn_t2p_main_apps_desktop_src_update_window__9ecb9f7143 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_update_window__ed350b138e = False
def fn_t2p_main_apps_desktop_src_update_window__ed350b138e(state, local_t2p_l21856_aef239513c_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__ed350b138e"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__ed350b138e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__ed350b138e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_update_window__ed350b138e = True
    with state._heap.frame(state, (local_t2p_l21856_aef239513c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21856_aef239513c_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_update_window__5f52fdea1c = False
def fn_t2p_main_apps_desktop_src_update_window__5f52fdea1c(state, local_t2p_l21857_5343283e8b_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__5f52fdea1c"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__5f52fdea1c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__5f52fdea1c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__5f52fdea1c = True
    with state._heap.frame(state, (local_t2p_l21857_5343283e8b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21857_5343283e8b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l21857_5343283e8b_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_3, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__c7daaa7a0d = False
def fn_t2p_main_apps_desktop_src_update_window__c7daaa7a0d(state, local_t2p_l21858_06a73c5026_0, local_t2p_l21859_87f009026f_1, local_t2p_l21860_e617c61e1c_2, local_t2p_l21861_5ef99ae3be_3, local_t2p_l21862_dc42f58131_4, local_t2p_l21863_4730f3f58d_5, local_t2p_l21864_5ea59bdb8d_6):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__c7daaa7a0d"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__c7daaa7a0d, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__c7daaa7a0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_update_window__c7daaa7a0d = True
    with state._heap.frame(state, (local_t2p_l21858_06a73c5026_0, local_t2p_l21859_87f009026f_1, local_t2p_l21860_e617c61e1c_2, local_t2p_l21861_5ef99ae3be_3, local_t2p_l21862_dc42f58131_4, local_t2p_l21863_4730f3f58d_5, local_t2p_l21864_5ea59bdb8d_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("clearTimeout")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l21861_5ef99ae3be_3.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_17], 1))
                        local_t2p_l21865_aedba0cbb3_18 = _roots.bind(_Cell(value_18))
                    value_20 = _roots.keep(local_t2p_l21865_aedba0cbb3_18)
                    value_21 = _roots.keep(value_20)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("clearTimeout")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_11, value_13, value_22, value_23, value_24)
                _roots.operands[-1].append(value_25)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l21858_06a73c5026_0.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_27)
                        _roots.operands[-1].append(value_28)
                        local_t2p_l21866_3b5b58680a_28 = _roots.bind(_Cell(value_28))
                    with _roots.heap.statement_context:
                        value_30 = local_t2p_l21866_3b5b58680a_28.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = "off"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_33,))
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_32, value_35)
                        _roots.operands[-1].append(value_36)
                        local_t2p_l21867_fc322d4c6d_36 = _roots.bind(_Cell(value_36))
                    with _roots.heap.statement_context:
                        value_38 = local_t2p_l21866_3b5b58680a_28.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = local_t2p_l21867_fc322d4c6d_36.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_40, value_43)
                        _roots.operands[-1].append(value_44)
                        local_t2p_l21868_a2c5f957d4_44 = _roots.bind(_Cell(value_44))
                    value_46 = local_t2p_l21868_a2c5f957d4_44.get()
                    _roots.operands[-1].append(value_46)
                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                    _roots.operands[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _roots.operands[-1].append(value_48)
                    value_49 = local_t2p_l21866_3b5b58680a_28.get()
                    _roots.operands[-1].append(value_49)
                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                    _roots.operands[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _roots.operands[-1].append(value_51)
                    value_52 = local_t2p_l21867_fc322d4c6d_36.get()
                    _roots.operands[-1].append(value_52)
                    value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                    _roots.operands[-1].append(value_53)
                    value_54 = _Cell(value_53)
                    _roots.operands[-1].append(value_54)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_55 = "leave-full-screen"
                            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_55,))
                            _roots.operands[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = local_t2p_l21859_87f009026f_1.get()
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_59)
                            _roots.operands[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = _roots.keep(_Vector([value_57, value_61], 2))
                            local_t2p_l21869_6def70f1c9_62 = _roots.bind(_Cell(value_62))
                        value_64 = _roots.keep(local_t2p_l21869_6def70f1c9_62)
                        value_65 = _roots.keep(value_64)
                    value_66 = _Cell(value_65)
                    _roots.operands[-1].append(value_66)
                    value_67 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_48, value_51, value_54, value_66)
                    _roots.operands[-1].append(value_67)
                    value_68 = _roots.keep(value_67)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_69 = local_t2p_l21858_06a73c5026_0.get()
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_70)
                        _roots.operands[-1].append(value_71)
                        local_t2p_l21870_8ea436df25_71 = _roots.bind(_Cell(value_71))
                    with _roots.heap.statement_context:
                        value_73 = local_t2p_l21870_8ea436df25_71.get()
                        _roots.operands[-1].append(value_73)
                        value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = "off"
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_76,))
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_75, value_78)
                        _roots.operands[-1].append(value_79)
                        local_t2p_l21871_f2da53128c_79 = _roots.bind(_Cell(value_79))
                    with _roots.heap.statement_context:
                        value_81 = local_t2p_l21870_8ea436df25_71.get()
                        _roots.operands[-1].append(value_81)
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = local_t2p_l21871_f2da53128c_79.get()
                        _roots.operands[-1].append(value_84)
                        value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                        _roots.operands[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _roots.operands[-1].append(value_86)
                        value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_83, value_86)
                        _roots.operands[-1].append(value_87)
                        local_t2p_l21872_56bfa5c81c_87 = _roots.bind(_Cell(value_87))
                    value_89 = local_t2p_l21872_56bfa5c81c_87.get()
                    _roots.operands[-1].append(value_89)
                    value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                    _roots.operands[-1].append(value_90)
                    value_91 = _Cell(value_90)
                    _roots.operands[-1].append(value_91)
                    value_92 = local_t2p_l21870_8ea436df25_71.get()
                    _roots.operands[-1].append(value_92)
                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                    _roots.operands[-1].append(value_93)
                    value_94 = _Cell(value_93)
                    _roots.operands[-1].append(value_94)
                    value_95 = local_t2p_l21871_f2da53128c_79.get()
                    _roots.operands[-1].append(value_95)
                    value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                    _roots.operands[-1].append(value_96)
                    value_97 = _Cell(value_96)
                    _roots.operands[-1].append(value_97)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_98 = "closed"
                            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_98,))
                            _roots.operands[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _roots.operands[-1].append(value_100)
                            value_101 = local_t2p_l21860_e617c61e1c_2.get()
                            _roots.operands[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _roots.operands[-1].append(value_102)
                            value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_102)
                            _roots.operands[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _roots.operands[-1].append(value_104)
                            value_105 = _roots.keep(_Vector([value_100, value_104], 2))
                            local_t2p_l21873_b0674e9669_105 = _roots.bind(_Cell(value_105))
                        value_107 = _roots.keep(local_t2p_l21873_b0674e9669_105)
                        value_108 = _roots.keep(value_107)
                    value_109 = _Cell(value_108)
                    _roots.operands[-1].append(value_109)
                    value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_91, value_94, value_97, value_109)
                    _roots.operands[-1].append(value_110)
                    value_111 = _roots.keep(value_110)
            try:
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_112)
                return value_112
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_window__0a05955b15(state, local_t2p_l21874_7b240761c3_0, local_t2p_l21875_06ec03cb1b_1, local_t2p_l21876_bc59ff72ce_2, local_t2p_l21877_275b7b1977_3, local_t2p_l21878_cf0b6c2221_4, local_t2p_l21879_97d358d15c_5, local_t2p_l21880_89664bf8ff_6, local_t2p_l21881_aaebb5d930_7):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__0a05955b15"
    with state._heap.frame(state, (local_t2p_l21874_7b240761c3_0, local_t2p_l21875_06ec03cb1b_1, local_t2p_l21876_bc59ff72ce_2, local_t2p_l21877_275b7b1977_3, local_t2p_l21878_cf0b6c2221_4, local_t2p_l21879_97d358d15c_5, local_t2p_l21880_89664bf8ff_6, local_t2p_l21881_aaebb5d930_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21874_7b240761c3_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21875_06ec03cb1b_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21876_bc59ff72ce_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l21877_275b7b1977_3.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l21881_aaebb5d930_7.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l21878_cf0b6c2221_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l21879_97d358d15c_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = fn_t2p_main_apps_desktop_src_update_window__c7daaa7a0d(state, value_10, value_12, value_14, value_16, value_18, value_21, value_24)
                _roots.operands[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__ab68f749e3 = False
def fn_t2p_main_apps_desktop_src_update_window__ab68f749e3(state, local_t2p_l21882_889f58050f_0, local_t2p_l21883_94d76c6409_1, local_t2p_l21884_64954cba41_2, local_t2p_l21885_e67e82d121_3, local_t2p_l21886_2b7744363b_4):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__ab68f749e3"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__ab68f749e3, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__ab68f749e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_update_window__ab68f749e3 = True
    with state._heap.frame(state, (local_t2p_l21882_889f58050f_0, local_t2p_l21883_94d76c6409_1, local_t2p_l21884_64954cba41_2, local_t2p_l21885_e67e82d121_3, local_t2p_l21886_2b7744363b_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l21883_94d76c6409_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l21887_d9466fe98a_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l21887_d9466fe98a_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("cleanup")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_9, value_11, value_16, value_17, value_18)
                _roots.operands[-1].append(value_19)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l21882_889f58050f_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = True
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_25,))
                        value_27 = _Cell(value_26)
                        value_28 = _Vector([value_27], 1)
                        local_t2p_l21888_4a4e50efe2_28 = _roots.bind(_Cell(value_28))
                    finally:
                        _roots.heap.poll()
                    value_30 = _roots.keep(local_t2p_l21888_4a4e50efe2_28)
                    value_31 = _roots.keep(value_30)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("resolve")
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(True)
                _roots.operands[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_22, value_24, value_32, value_33, value_34)
                _roots.operands[-1].append(value_35)
            try:
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_36)
                return value_36
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_window__435864a0fc(state, local_t2p_l21889_1a8ecf7e6b_0, local_t2p_l21890_ee5c624310_1, local_t2p_l21891_db214b344d_2, local_t2p_l21892_292888e678_3, local_t2p_l21893_5a35accf55_4, local_t2p_l21894_96f2bfe644_5):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__435864a0fc"
    with state._heap.frame(state, (local_t2p_l21889_1a8ecf7e6b_0, local_t2p_l21890_ee5c624310_1, local_t2p_l21891_db214b344d_2, local_t2p_l21892_292888e678_3, local_t2p_l21893_5a35accf55_4, local_t2p_l21894_96f2bfe644_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l21889_1a8ecf7e6b_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21890_ee5c624310_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l21894_96f2bfe644_5.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l21891_db214b344d_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l21892_292888e678_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = fn_t2p_main_apps_desktop_src_update_window__ab68f749e3(state, value_9, value_11, value_13, value_16, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__93ea36ca31 = False
def fn_t2p_main_apps_desktop_src_update_window__93ea36ca31(state, local_t2p_l21895_a8b76c7d5f_0, local_t2p_l21896_fa070cf107_1, local_t2p_l21897_58c6b366c7_2, local_t2p_l21898_e5589f1758_3, local_t2p_l21899_a393d8c97b_4):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__93ea36ca31"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__93ea36ca31, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__93ea36ca31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_update_window__93ea36ca31 = True
    with state._heap.frame(state, (local_t2p_l21895_a8b76c7d5f_0, local_t2p_l21896_fa070cf107_1, local_t2p_l21897_58c6b366c7_2, local_t2p_l21898_e5589f1758_3, local_t2p_l21899_a393d8c97b_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l21896_fa070cf107_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l21900_1af6893de3_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l21900_1af6893de3_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("cleanup")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_9, value_11, value_16, value_17, value_18)
                _roots.operands[-1].append(value_19)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l21895_a8b76c7d5f_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = False
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_25,))
                        value_27 = _Cell(value_26)
                        value_28 = _Vector([value_27], 1)
                        local_t2p_l21901_2b06e6877c_28 = _roots.bind(_Cell(value_28))
                    finally:
                        _roots.heap.poll()
                    value_30 = _roots.keep(local_t2p_l21901_2b06e6877c_28)
                    value_31 = _roots.keep(value_30)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("resolve")
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(True)
                _roots.operands[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_22, value_24, value_32, value_33, value_34)
                _roots.operands[-1].append(value_35)
            try:
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_36)
                return value_36
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_window__f68b7d4f7e(state, local_t2p_l21902_da0c11050f_0, local_t2p_l21903_caedb7be9a_1, local_t2p_l21904_814030fdae_2, local_t2p_l21905_d1ee85b165_3, local_t2p_l21906_73f449bab9_4, local_t2p_l21907_8797e4debd_5):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__f68b7d4f7e"
    with state._heap.frame(state, (local_t2p_l21902_da0c11050f_0, local_t2p_l21903_caedb7be9a_1, local_t2p_l21904_814030fdae_2, local_t2p_l21905_d1ee85b165_3, local_t2p_l21906_73f449bab9_4, local_t2p_l21907_8797e4debd_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l21902_da0c11050f_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21903_caedb7be9a_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l21907_8797e4debd_5.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l21904_814030fdae_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l21905_d1ee85b165_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = fn_t2p_main_apps_desktop_src_update_window__93ea36ca31(state, value_9, value_11, value_13, value_16, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__421298958d = False
def fn_t2p_main_apps_desktop_src_update_window__421298958d(state, local_t2p_l21908_9f6b8c1a35_0, local_t2p_l21909_42d28a1488_1, local_t2p_l21910_d08f99ae6d_2, local_t2p_l21911_d5d3daa625_3, local_t2p_l21912_5f45614d99_4, local_t2p_l21913_e0cbc05c6f_5):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__421298958d"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__421298958d, unit_548e0b0694cf, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__421298958d:
        from harness._translated.units.apps.desktop.src import update_error_0efadc67e5 as unit_548e0b0694cf
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_update_window__421298958d = True
    with state._heap.frame(state, (local_t2p_l21908_9f6b8c1a35_0, local_t2p_l21909_42d28a1488_1, local_t2p_l21910_d08f99ae6d_2, local_t2p_l21911_d5d3daa625_3, local_t2p_l21912_5f45614d99_4, local_t2p_l21913_e0cbc05c6f_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l21910_d08f99ae6d_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l21914_0513a93019_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l21914_0513a93019_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("cleanup")
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_10, value_12, value_17, value_18, value_19)
                _roots.operands[-1].append(value_20)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l21909_42d28a1488_1.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_26 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("DesktopUpdatePreparationError")
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell("DesktopUpdatePreparationError")
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_27, value_28, value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_32 = "fullscreen-timeout"
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_32,))
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = local_t2p_l21908_9f6b8c1a35_0.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = _roots.keep(_Vector([value_34, value_38], 2))
                                local_t2p_l21915_536ffd2b56_39 = _roots.bind(_Cell(value_39))
                            value_41 = _roots.keep(local_t2p_l21915_536ffd2b56_39)
                            value_42 = _roots.keep(value_41)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_31, value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _roots.keep(_Vector([value_45], 1))
                        local_t2p_l21916_08c8983335_46 = _roots.bind(_Cell(value_46))
                    value_48 = _roots.keep(local_t2p_l21916_08c8983335_46)
                    value_49 = _roots.keep(value_48)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell("reject")
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(True)
                _roots.operands[-1].append(value_52)
                value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_23, value_25, value_50, value_51, value_52)
                _roots.operands[-1].append(value_53)
            try:
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_window__1674a6e4b7(state, local_t2p_l21917_0b9b8bd62a_0, local_t2p_l21918_357626f476_1, local_t2p_l21919_d4d32fa0d3_2, local_t2p_l21920_9c6f903f2f_3, local_t2p_l21921_060b7329d5_4, local_t2p_l21922_d4e4e93b22_5, local_t2p_l21923_b8c526e3e2_6):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__1674a6e4b7"
    with state._heap.frame(state, (local_t2p_l21917_0b9b8bd62a_0, local_t2p_l21918_357626f476_1, local_t2p_l21919_d4d32fa0d3_2, local_t2p_l21920_9c6f903f2f_3, local_t2p_l21921_060b7329d5_4, local_t2p_l21922_d4e4e93b22_5, local_t2p_l21923_b8c526e3e2_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l21917_0b9b8bd62a_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21918_357626f476_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21919_d4d32fa0d3_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l21923_b8c526e3e2_6.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l21920_9c6f903f2f_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l21921_060b7329d5_4.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = fn_t2p_main_apps_desktop_src_update_window__421298958d(state, value_9, value_12, value_14, value_16, value_19, value_22)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__3dccf60169 = False
def fn_t2p_main_apps_desktop_src_update_window__3dccf60169(state, local_t2p_l21924_8ec303d0f9_0, local_t2p_l21925_8030af8e27_1, local_t2p_l21926_17667bf8b2_2, local_t2p_l21927_3e6c4fd662_3, local_t2p_l21928_dfcdd1008c_4, local_t2p_l21929_d1668dbab9_5, local_t2p_l21930_bbf13013fb_6):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__3dccf60169"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__3dccf60169, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__3dccf60169:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_window__3dccf60169 = True
    with state._heap.frame(state, (local_t2p_l21924_8ec303d0f9_0, local_t2p_l21925_8030af8e27_1, local_t2p_l21926_17667bf8b2_2, local_t2p_l21927_3e6c4fd662_3, local_t2p_l21928_dfcdd1008c_4, local_t2p_l21929_d1668dbab9_5, local_t2p_l21930_bbf13013fb_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("cleanup")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(False)
                _roots.operands[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l21931_21d19f24ac_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = _Cell("left")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(False)
                _roots.operands[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l21932_c973ed57eb_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = _Cell("closed")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(False)
                _roots.operands[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l21933_c296f0f4b1_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = _Cell("deadline")
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(False)
                _roots.operands[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                local_t2p_l21934_337e6905da_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = local_t2p_l21931_21d19f24ac_10.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("cleanup")
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(0.0)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("")
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(True)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l21924_8ec303d0f9_0.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l21932_c973ed57eb_14.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l21933_c296f0f4b1_18.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l21934_337e6905da_22.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                def value_39(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return fn_t2p_main_apps_desktop_src_update_window__0a05955b15(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture1.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture2.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture3.get()
                        value_47 = _Cell(value_46)
                        return value_39(value_41, value_43, value_45, value_47)
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__0a05955b15, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__0a05955b15), (state, capture0, capture1, capture2, capture3,))
                value_48 = _roots.keep(value_39(value_32, value_34, value_36, value_38))
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_26, value_27, value_28, value_29, value_30, value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_25, value_51)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l21932_c973ed57eb_14.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell("left")
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(0.0)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell("")
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(False)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(True)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l21929_d1668dbab9_5.get()
                _roots.operands[-1].append(value_60)
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = local_t2p_l21931_21d19f24ac_10.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                def value_65(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_main_apps_desktop_src_update_window__435864a0fc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _storage._copy_37f69ecb266d05(value_66, True)
                        value_68 = _Cell(value_67)
                        value_69 = capture1.get()
                        value_70 = _Cell(value_69)
                        return value_65(value_68, value_70)
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__435864a0fc, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__435864a0fc), (state, capture0, capture1,))
                value_71 = _roots.keep(value_65(value_62, value_64))
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_55, value_56, value_57, value_58, value_59, value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_54, value_74)
            with _roots.heap.statement_context:
                value_76 = local_t2p_l21933_c296f0f4b1_18.get()
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell("closed")
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(0.0)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell("")
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(False)
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(True)
                _roots.operands[-1].append(value_82)
                value_83 = local_t2p_l21929_d1668dbab9_5.get()
                _roots.operands[-1].append(value_83)
                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l21931_21d19f24ac_10.get()
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                def value_88(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_main_apps_desktop_src_update_window__f68b7d4f7e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_89 = capture0.get()
                        value_90 = _storage._copy_37f69ecb266d05(value_89, True)
                        value_91 = _Cell(value_90)
                        value_92 = capture1.get()
                        value_93 = _Cell(value_92)
                        return value_88(value_91, value_93)
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__f68b7d4f7e, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__f68b7d4f7e), (state, capture0, capture1,))
                value_94 = _roots.keep(value_88(value_85, value_87))
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_78, value_79, value_80, value_81, value_82, value_95)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_77, value_97)
            with _roots.heap.statement_context:
                value_99 = local_t2p_l21934_337e6905da_22.get()
                _roots.operands[-1].append(value_99)
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                value_101 = _Cell("setTimeout")
                _roots.operands[-1].append(value_101)
                value_102 = _Cell(True)
                _roots.operands[-1].append(value_102)
                value_103 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_101, value_102)
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_107 = _Cell("")
                        _roots.operands[-1].append(value_107)
                        value_108 = _Cell(0.0)
                        _roots.operands[-1].append(value_108)
                        value_109 = _Cell("() => { cleanup(); reject(new DesktopUpdatePreparationError('fullscreen-timeout', timeoutMessage)) }")
                        _roots.operands[-1].append(value_109)
                        value_110 = _Cell(False)
                        _roots.operands[-1].append(value_110)
                        value_111 = _Cell(True)
                        _roots.operands[-1].append(value_111)
                        value_112 = local_t2p_l21925_8030af8e27_1.get()
                        _roots.operands[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _roots.operands[-1].append(value_113)
                        value_114 = local_t2p_l21930_bbf13013fb_6.get()
                        _roots.operands[-1].append(value_114)
                        value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                        _roots.operands[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _roots.operands[-1].append(value_116)
                        value_117 = local_t2p_l21931_21d19f24ac_10.get()
                        _roots.operands[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _roots.operands[-1].append(value_118)
                        def value_119(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5, argument6):
                                return fn_t2p_main_apps_desktop_src_update_window__1674a6e4b7(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_120 = capture0.get()
                                value_121 = _Cell(value_120)
                                value_122 = capture1.get()
                                value_123 = _storage._copy_37f69ecb266d05(value_122, True)
                                value_124 = _Cell(value_123)
                                value_125 = capture2.get()
                                value_126 = _Cell(value_125)
                                return value_119(value_121, value_124, value_126)
                            return _Function(fn_t2p_main_apps_desktop_src_update_window__1674a6e4b7, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__1674a6e4b7), (state, capture0, capture1, capture2,))
                        value_127 = _roots.keep(value_119(value_113, value_116, value_118))
                        value_128 = _Cell(value_127)
                        _roots.operands[-1].append(value_128)
                        value_129 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_107, value_108, value_109, value_110, value_111, value_128)
                        _roots.operands[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        value_131 = state.global_t2p_main_apps_desktop_src_update_window__9f6dfc94fa.get()
                        _roots.operands[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _roots.operands[-1].append(value_132)
                        value_133 = _Cell("FULLSCREEN_EXIT_TIMEOUT_MS")
                        _roots.operands[-1].append(value_133)
                        value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_132, value_133)
                        _roots.operands[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        value_136 = _roots.keep(_Vector([value_130, value_135], 2))
                        local_t2p_l21935_1e677aeaec_136 = _roots.bind(_Cell(value_136))
                    value_138 = _roots.keep(local_t2p_l21935_1e677aeaec_136)
                    value_139 = _roots.keep(value_138)
                value_140 = _Cell(value_139)
                _roots.operands[-1].append(value_140)
                value_141 = _Cell("setTimeout")
                _roots.operands[-1].append(value_141)
                value_142 = _Cell(True)
                _roots.operands[-1].append(value_142)
                value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_104, value_106, value_140, value_141, value_142)
                _roots.operands[-1].append(value_143)
                value_144 = _Cell(value_143)
                _roots.operands[-1].append(value_144)
                value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_100, value_144)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_146 = local_t2p_l21924_8ec303d0f9_0.get()
                        _roots.operands[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _roots.operands[-1].append(value_147)
                        value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_147)
                        _roots.operands[-1].append(value_148)
                        local_t2p_l21936_3b126ac365_148 = _roots.bind(_Cell(value_148))
                    with _roots.heap.statement_context:
                        value_150 = local_t2p_l21936_3b126ac365_148.get()
                        _roots.operands[-1].append(value_150)
                        value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                        _roots.operands[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _roots.operands[-1].append(value_152)
                        value_153 = "once"
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_153,))
                        _roots.operands[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_152, value_155)
                        _roots.operands[-1].append(value_156)
                        local_t2p_l21937_b5a3e34eca_156 = _roots.bind(_Cell(value_156))
                    with _roots.heap.statement_context:
                        value_158 = local_t2p_l21936_3b126ac365_148.get()
                        _roots.operands[-1].append(value_158)
                        value_159 = _storage._copy_37f69ecb266d05(value_158, False)
                        _roots.operands[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        value_161 = local_t2p_l21937_b5a3e34eca_156.get()
                        _roots.operands[-1].append(value_161)
                        value_162 = _storage._copy_37f69ecb266d05(value_161, False)
                        _roots.operands[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _roots.operands[-1].append(value_163)
                        value_164 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_160, value_163)
                        _roots.operands[-1].append(value_164)
                        local_t2p_l21938_0757e49400_164 = _roots.bind(_Cell(value_164))
                    value_166 = local_t2p_l21938_0757e49400_164.get()
                    _roots.operands[-1].append(value_166)
                    value_167 = _storage._copy_37f69ecb266d05(value_166, False)
                    _roots.operands[-1].append(value_167)
                    value_168 = _Cell(value_167)
                    _roots.operands[-1].append(value_168)
                    value_169 = local_t2p_l21936_3b126ac365_148.get()
                    _roots.operands[-1].append(value_169)
                    value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                    _roots.operands[-1].append(value_170)
                    value_171 = _Cell(value_170)
                    _roots.operands[-1].append(value_171)
                    value_172 = local_t2p_l21937_b5a3e34eca_156.get()
                    _roots.operands[-1].append(value_172)
                    value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                    _roots.operands[-1].append(value_173)
                    value_174 = _Cell(value_173)
                    _roots.operands[-1].append(value_174)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_175 = "leave-full-screen"
                            value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_175,))
                            _roots.operands[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _roots.operands[-1].append(value_177)
                            value_178 = local_t2p_l21932_c973ed57eb_14.get()
                            _roots.operands[-1].append(value_178)
                            value_179 = _Cell(value_178)
                            _roots.operands[-1].append(value_179)
                            value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_179)
                            _roots.operands[-1].append(value_180)
                            value_181 = _Cell(value_180)
                            _roots.operands[-1].append(value_181)
                            value_182 = _roots.keep(_Vector([value_177, value_181], 2))
                            local_t2p_l21939_b57bbf858e_182 = _roots.bind(_Cell(value_182))
                        value_184 = _roots.keep(local_t2p_l21939_b57bbf858e_182)
                        value_185 = _roots.keep(value_184)
                    value_186 = _Cell(value_185)
                    _roots.operands[-1].append(value_186)
                    value_187 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_168, value_171, value_174, value_186)
                    _roots.operands[-1].append(value_187)
                    value_188 = _roots.keep(value_187)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_189 = local_t2p_l21924_8ec303d0f9_0.get()
                        _roots.operands[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_190)
                        _roots.operands[-1].append(value_191)
                        local_t2p_l21940_c9de117cf8_191 = _roots.bind(_Cell(value_191))
                    with _roots.heap.statement_context:
                        value_193 = local_t2p_l21940_c9de117cf8_191.get()
                        _roots.operands[-1].append(value_193)
                        value_194 = _storage._copy_37f69ecb266d05(value_193, False)
                        _roots.operands[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        value_196 = "once"
                        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_196,))
                        _roots.operands[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _roots.operands[-1].append(value_198)
                        value_199 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_195, value_198)
                        _roots.operands[-1].append(value_199)
                        local_t2p_l21941_6575c62c20_199 = _roots.bind(_Cell(value_199))
                    with _roots.heap.statement_context:
                        value_201 = local_t2p_l21940_c9de117cf8_191.get()
                        _roots.operands[-1].append(value_201)
                        value_202 = _storage._copy_37f69ecb266d05(value_201, False)
                        _roots.operands[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _roots.operands[-1].append(value_203)
                        value_204 = local_t2p_l21941_6575c62c20_199.get()
                        _roots.operands[-1].append(value_204)
                        value_205 = _storage._copy_37f69ecb266d05(value_204, False)
                        _roots.operands[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _roots.operands[-1].append(value_206)
                        value_207 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_203, value_206)
                        _roots.operands[-1].append(value_207)
                        local_t2p_l21942_1db5b9ac64_207 = _roots.bind(_Cell(value_207))
                    value_209 = local_t2p_l21942_1db5b9ac64_207.get()
                    _roots.operands[-1].append(value_209)
                    value_210 = _storage._copy_37f69ecb266d05(value_209, False)
                    _roots.operands[-1].append(value_210)
                    value_211 = _Cell(value_210)
                    _roots.operands[-1].append(value_211)
                    value_212 = local_t2p_l21940_c9de117cf8_191.get()
                    _roots.operands[-1].append(value_212)
                    value_213 = _storage._copy_37f69ecb266d05(value_212, False)
                    _roots.operands[-1].append(value_213)
                    value_214 = _Cell(value_213)
                    _roots.operands[-1].append(value_214)
                    value_215 = local_t2p_l21941_6575c62c20_199.get()
                    _roots.operands[-1].append(value_215)
                    value_216 = _storage._copy_37f69ecb266d05(value_215, False)
                    _roots.operands[-1].append(value_216)
                    value_217 = _Cell(value_216)
                    _roots.operands[-1].append(value_217)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_218 = "closed"
                            value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_218,))
                            _roots.operands[-1].append(value_219)
                            value_220 = _Cell(value_219)
                            _roots.operands[-1].append(value_220)
                            value_221 = local_t2p_l21933_c296f0f4b1_18.get()
                            _roots.operands[-1].append(value_221)
                            value_222 = _Cell(value_221)
                            _roots.operands[-1].append(value_222)
                            value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_222)
                            _roots.operands[-1].append(value_223)
                            value_224 = _Cell(value_223)
                            _roots.operands[-1].append(value_224)
                            value_225 = _roots.keep(_Vector([value_220, value_224], 2))
                            local_t2p_l21943_8eb3f7aa76_225 = _roots.bind(_Cell(value_225))
                        value_227 = _roots.keep(local_t2p_l21943_8eb3f7aa76_225)
                        value_228 = _roots.keep(value_227)
                    value_229 = _Cell(value_228)
                    _roots.operands[-1].append(value_229)
                    value_230 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_211, value_214, value_217, value_229)
                    _roots.operands[-1].append(value_230)
                    value_231 = _roots.keep(value_230)
            with _roots.heap.statement_context:
                value_232 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_234 = local_t2p_l21924_8ec303d0f9_0.get()
                                    _roots.operands[-1].append(value_234)
                                    value_235 = _Cell(value_234)
                                    _roots.operands[-1].append(value_235)
                                    value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_235)
                                    _roots.operands[-1].append(value_236)
                                    local_t2p_l21944_5db893d985_236 = _roots.bind(_Cell(value_236))
                                with _roots.heap.statement_context:
                                    value_238 = local_t2p_l21944_5db893d985_236.get()
                                    _roots.operands[-1].append(value_238)
                                    value_239 = _storage._copy_37f69ecb266d05(value_238, False)
                                    _roots.operands[-1].append(value_239)
                                    value_240 = _Cell(value_239)
                                    _roots.operands[-1].append(value_240)
                                    value_241 = "setFullScreen"
                                    value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_241,))
                                    _roots.operands[-1].append(value_242)
                                    value_243 = _Cell(value_242)
                                    _roots.operands[-1].append(value_243)
                                    value_244 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_240, value_243)
                                    _roots.operands[-1].append(value_244)
                                    local_t2p_l21945_d9fe9a1692_244 = _roots.bind(_Cell(value_244))
                                with _roots.heap.statement_context:
                                    value_246 = local_t2p_l21944_5db893d985_236.get()
                                    _roots.operands[-1].append(value_246)
                                    value_247 = _storage._copy_37f69ecb266d05(value_246, False)
                                    _roots.operands[-1].append(value_247)
                                    value_248 = _Cell(value_247)
                                    _roots.operands[-1].append(value_248)
                                    value_249 = local_t2p_l21945_d9fe9a1692_244.get()
                                    _roots.operands[-1].append(value_249)
                                    value_250 = _storage._copy_37f69ecb266d05(value_249, False)
                                    _roots.operands[-1].append(value_250)
                                    value_251 = _Cell(value_250)
                                    _roots.operands[-1].append(value_251)
                                    value_252 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_248, value_251)
                                    _roots.operands[-1].append(value_252)
                                    local_t2p_l21946_cdbc020c7c_252 = _roots.bind(_Cell(value_252))
                                value_254 = local_t2p_l21946_cdbc020c7c_252.get()
                                _roots.operands[-1].append(value_254)
                                value_255 = _storage._copy_37f69ecb266d05(value_254, False)
                                _roots.operands[-1].append(value_255)
                                value_256 = _Cell(value_255)
                                _roots.operands[-1].append(value_256)
                                value_257 = local_t2p_l21944_5db893d985_236.get()
                                _roots.operands[-1].append(value_257)
                                value_258 = _storage._copy_37f69ecb266d05(value_257, False)
                                _roots.operands[-1].append(value_258)
                                value_259 = _Cell(value_258)
                                _roots.operands[-1].append(value_259)
                                value_260 = local_t2p_l21945_d9fe9a1692_244.get()
                                _roots.operands[-1].append(value_260)
                                value_261 = _storage._copy_37f69ecb266d05(value_260, False)
                                _roots.operands[-1].append(value_261)
                                value_262 = _Cell(value_261)
                                _roots.operands[-1].append(value_262)
                                with _roots.heap.scope_context:
                                    try:
                                        value_263 = False
                                        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_263,))
                                        value_265 = _Cell(value_264)
                                        value_266 = _Vector([value_265], 1)
                                        local_t2p_l21947_47719977b2_266 = _roots.bind(_Cell(value_266))
                                    finally:
                                        _roots.heap.poll()
                                    value_268 = _roots.keep(local_t2p_l21947_47719977b2_266)
                                    value_269 = _roots.keep(value_268)
                                value_270 = _Cell(value_269)
                                _roots.operands[-1].append(value_270)
                                value_271 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_256, value_259, value_262, value_270)
                                _roots.operands[-1].append(value_271)
                                value_272 = _roots.keep(value_271)
                    except _Thrown as value_233:
                        if value_233.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21948_48731678f9_272 = _roots.bind(_Cell(value_233.value))
                                with _roots.heap.statement_context:
                                    value_274 = local_t2p_l21931_21d19f24ac_10.get()
                                    _roots.operands[-1].append(value_274)
                                    value_275 = _Cell(value_274)
                                    _roots.operands[-1].append(value_275)
                                    value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_275)
                                    _roots.operands[-1].append(value_276)
                                    value_277 = _Cell(value_276)
                                    _roots.operands[-1].append(value_277)
                                    value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    _roots.operands[-1].append(value_278)
                                    value_279 = _Cell(value_278)
                                    _roots.operands[-1].append(value_279)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_280 = _Vector([], 0)
                                            local_t2p_l21949_6e457d2978_280 = _roots.bind(_Cell(value_280))
                                        finally:
                                            _roots.heap.poll()
                                        value_282 = _roots.keep(local_t2p_l21949_6e457d2978_280)
                                        value_283 = _roots.keep(value_282)
                                    value_284 = _Cell(value_283)
                                    _roots.operands[-1].append(value_284)
                                    value_285 = _Cell("cleanup")
                                    _roots.operands[-1].append(value_285)
                                    value_286 = _Cell(True)
                                    _roots.operands[-1].append(value_286)
                                    value_287 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_277, value_279, value_284, value_285, value_286)
                                    _roots.operands[-1].append(value_287)
                                with _roots.heap.statement_context:
                                    value_288 = local_t2p_l21948_48731678f9_272.get()
                                    _roots.operands[-1].append(value_288)
                                    value_289 = _storage._copy_37f69ecb266d05(value_288, False)
                                    _roots.operands[-1].append(value_289)
                                    raise _Thrown("_exception_37f69ecb266d05", value_289, True)
                        else:
                            raise
                except BaseException as value_233:
                    value_232 = value_233
                if not isinstance(value_232, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_232):
                            pass
                    except BaseException as value_233:
                        value_232 = value_233
                if value_232 is not None:
                    raise value_232
            with _roots.heap.statement_context:
                value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_290)
                raise _Return(value_290)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__d38a55a133 = False
def fn_t2p_main_apps_desktop_src_update_window__d38a55a133(state, local_t2p_l21950_0b9efea0ca_0, local_t2p_l21951_9e56a4aebd_1, local_t2p_l21952_3073284862_2, local_t2p_l21953_91b843f115_3, local_t2p_l21954_1948956a4c_4, local_t2p_l21955_cb141762e6_5):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__d38a55a133"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__d38a55a133, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__d38a55a133:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_update_window__d38a55a133 = True
    with state._heap.frame(state, (local_t2p_l21950_0b9efea0ca_0, local_t2p_l21951_9e56a4aebd_1, local_t2p_l21952_3073284862_2, local_t2p_l21953_91b843f115_3, local_t2p_l21954_1948956a4c_4, local_t2p_l21955_cb141762e6_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l21950_0b9efea0ca_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21951_9e56a4aebd_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21955_cb141762e6_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21952_3073284862_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l21953_91b843f115_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l21955_cb141762e6_5.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l21955_cb141762e6_5.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = fn_t2p_main_apps_desktop_src_update_window__3dccf60169(state, value_8, value_10, value_12, value_15, value_18, value_23, value_28)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__fb206abb27 = False
def fn_t2p_main_apps_desktop_src_update_window__fb206abb27(state, local_t2p_l21956_431b190b5e_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__fb206abb27"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__fb206abb27, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__fb206abb27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_update_window__fb206abb27 = True
    with state._heap.frame(state, (local_t2p_l21956_431b190b5e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21956_431b190b5e_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("Promise")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_8 = _Cell("")
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(2.0)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("")
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(True)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l21956_431b190b5e_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("window_854")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_14, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l21956_431b190b5e_0.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell("timeoutMessage_876")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_19, value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        def value_23(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_main_apps_desktop_src_update_window__d38a55a133(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_24 = capture0.get()
                                value_25 = _Cell(value_24)
                                value_26 = capture1.get()
                                value_27 = _Cell(value_26)
                                return value_23(value_25, value_27)
                            return _Function(fn_t2p_main_apps_desktop_src_update_window__d38a55a133, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__d38a55a133), (state, capture0, capture1,))
                        value_28 = _roots.keep(value_23(value_17, value_22))
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_8, value_9, value_10, value_11, value_12, value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(_Vector([value_31], 1))
                        local_t2p_l21957_0dbef200b6_32 = _roots.bind(_Cell(value_32))
                    value_34 = _roots.keep(local_t2p_l21957_0dbef200b6_32)
                    value_35 = _roots.keep(value_34)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_38)
            with _roots.heap.statement_context:
                value_40 = local_t2p_l21956_431b190b5e_0.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                def value_42():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_update_window__5f52fdea1c(state, _Cell(argument0))
                    def clone():
                        return value_42()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__5f52fdea1c, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__5f52fdea1c), (state, ))
                value_43 = _roots.keep(value_42())
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_41, value_44)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__0588ac1108 = False
def fn_t2p_main_apps_desktop_src_update_window__0588ac1108(state, local_t2p_l21958_9a8c1c09ca_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__0588ac1108"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__0588ac1108, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__0588ac1108:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__0588ac1108 = True
    with state._heap.frame(state, (local_t2p_l21958_9a8c1c09ca_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21958_9a8c1c09ca_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l21958_9a8c1c09ca_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_3, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__addd2056a8 = False
def fn_t2p_main_apps_desktop_src_update_window__addd2056a8(state, local_t2p_l21959_bf8b0cfb9b_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__addd2056a8"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__addd2056a8, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__addd2056a8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_update_window__addd2056a8 = True
    with state._heap.frame(state, (local_t2p_l21959_bf8b0cfb9b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21959_bf8b0cfb9b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = True
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_4,))
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l21959_bf8b0cfb9b_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_update_window__0588ac1108(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__0588ac1108, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__0588ac1108), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__e8681905d9 = False
def fn_t2p_main_apps_desktop_src_update_window__e8681905d9(state, local_t2p_l21960_6ab102cc59_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__e8681905d9"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__e8681905d9, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__e8681905d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__e8681905d9 = True
    with state._heap.frame(state, (local_t2p_l21960_6ab102cc59_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21960_6ab102cc59_0.get()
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
                        value_7 = local_t2p_l21960_6ab102cc59_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return fn_t2p_main_apps_desktop_src_update_window__addd2056a8(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_main_apps_desktop_src_update_window__addd2056a8, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__addd2056a8), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l21960_6ab102cc59_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return fn_t2p_main_apps_desktop_src_update_window__fb206abb27(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(fn_t2p_main_apps_desktop_src_update_window__fb206abb27, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__fb206abb27), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__fb9dcd92ca = False
def fn_t2p_main_apps_desktop_src_update_window__fb9dcd92ca(state, local_t2p_l21961_2e965d71bd_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__fb9dcd92ca"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__fb9dcd92ca, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__fb9dcd92ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_update_window__fb9dcd92ca = True
    with state._heap.frame(state, (local_t2p_l21961_2e965d71bd_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21961_2e965d71bd_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("process")
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(True)
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_4, value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("platform")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = "darwin"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_10, value_13)
                        value_15 = _roots.keep(not (value_14))
                        value_16 = value_15
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                        _roots.operands[-1].append(value_17)
                        local_t2p_l21962_98cff1ca34_17 = _roots.bind(_Cell(value_17))
                    value_19 = local_t2p_l21962_98cff1ca34_17.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_21)
                    if value_22:
                        value_24 = local_t2p_l21962_98cff1ca34_17.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_23 = value_25
                    else:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_26 = local_t2p_l21961_2e965d71bd_0.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell("window_854")
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_27, value_28)
                                _roots.operands[-1].append(value_29)
                                local_t2p_l21963_69a829496e_29 = _roots.bind(_Cell(value_29))
                            with _roots.heap.statement_context:
                                value_31 = local_t2p_l21963_69a829496e_29.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = "isFullScreen"
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_34,))
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_33, value_36)
                                _roots.operands[-1].append(value_37)
                                local_t2p_l21964_d214469de3_37 = _roots.bind(_Cell(value_37))
                            with _roots.heap.statement_context:
                                value_39 = local_t2p_l21963_69a829496e_29.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                _roots.operands[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = local_t2p_l21964_d214469de3_37.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _roots.operands[-1].append(value_44)
                                value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_41, value_44)
                                _roots.operands[-1].append(value_45)
                                local_t2p_l21965_21cdbe81eb_45 = _roots.bind(_Cell(value_45))
                            value_47 = local_t2p_l21965_21cdbe81eb_45.get()
                            _roots.operands[-1].append(value_47)
                            value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = local_t2p_l21963_69a829496e_29.get()
                            _roots.operands[-1].append(value_50)
                            value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                            _roots.operands[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = local_t2p_l21964_d214469de3_37.get()
                            _roots.operands[-1].append(value_53)
                            value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                            _roots.operands[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _roots.operands[-1].append(value_55)
                            with _roots.heap.scope_context:
                                try:
                                    value_56 = _Vector([], 0)
                                    local_t2p_l21966_c7e179a96c_56 = _roots.bind(_Cell(value_56))
                                finally:
                                    _roots.heap.poll()
                                value_58 = _roots.keep(local_t2p_l21966_c7e179a96c_56)
                                value_59 = _roots.keep(value_58)
                            value_60 = _Cell(value_59)
                            _roots.operands[-1].append(value_60)
                            value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_49, value_52, value_55, value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = _roots.keep(value_61)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_63)
                        value_65 = _roots.keep(not (value_64))
                        value_66 = value_65
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_66,))
                        _roots.operands[-1].append(value_67)
                        value_23 = value_67
                    value_68 = _roots.keep(value_23)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_69)
            with _roots.heap.statement_context:
                value_71 = local_t2p_l21961_2e965d71bd_0.get()
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                def value_73():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_update_window__e8681905d9(state, _Cell(argument0))
                    def clone():
                        return value_73()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__e8681905d9, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__e8681905d9), (state, ))
                value_74 = _roots.keep(value_73())
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_72, value_75)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__72edc6dd1c = False
def fn_t2p_main_apps_desktop_src_update_window__72edc6dd1c(state, local_t2p_l21967_b7620710a7_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__72edc6dd1c"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__72edc6dd1c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__72edc6dd1c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__72edc6dd1c = True
    with state._heap.frame(state, (local_t2p_l21967_b7620710a7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21967_b7620710a7_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l21967_b7620710a7_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_3, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__542be78930 = False
def fn_t2p_main_apps_desktop_src_update_window__542be78930(state, local_t2p_l21968_d0f58af168_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__542be78930"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__542be78930, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__542be78930:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_update_window__542be78930 = True
    with state._heap.frame(state, (local_t2p_l21968_d0f58af168_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21968_d0f58af168_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = False
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_4,))
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l21968_d0f58af168_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_update_window__72edc6dd1c(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__72edc6dd1c, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__72edc6dd1c), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__e93e01f9c2 = False
def fn_t2p_main_apps_desktop_src_update_window__e93e01f9c2(state, local_t2p_l21969_601ce9e13b_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__e93e01f9c2"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__e93e01f9c2, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__e93e01f9c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__e93e01f9c2 = True
    with state._heap.frame(state, (local_t2p_l21969_601ce9e13b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21969_601ce9e13b_0.get()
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
                        value_7 = local_t2p_l21969_601ce9e13b_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return fn_t2p_main_apps_desktop_src_update_window__542be78930(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_main_apps_desktop_src_update_window__542be78930, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__542be78930), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l21969_601ce9e13b_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return fn_t2p_main_apps_desktop_src_update_window__fb9dcd92ca(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(fn_t2p_main_apps_desktop_src_update_window__fb9dcd92ca, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__fb9dcd92ca), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__24d44796c7 = False
def fn_t2p_main_apps_desktop_src_update_window__24d44796c7(state, local_t2p_l21970_51b0929324_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__24d44796c7"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__24d44796c7, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__24d44796c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_update_window__24d44796c7 = True
    with state._heap.frame(state, (local_t2p_l21970_51b0929324_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21970_51b0929324_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l21970_51b0929324_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("window_854")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l21971_357c82ef6a_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l21971_357c82ef6a_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "isDestroyed"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l21972_de8fec4788_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l21971_357c82ef6a_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21972_de8fec4788_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l21973_8a23dcf075_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l21973_8a23dcf075_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l21971_357c82ef6a_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21972_de8fec4788_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = _Vector([], 0)
                            local_t2p_l21974_9dff4b41ba_34 = _roots.bind(_Cell(value_34))
                        finally:
                            _roots.heap.poll()
                        value_36 = _roots.keep(local_t2p_l21974_9dff4b41ba_34)
                        value_37 = _roots.keep(value_36)
                    value_38 = _Cell(value_37)
                    _roots.operands[-1].append(value_38)
                    value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = _roots.keep(value_39)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_41)
            with _roots.heap.statement_context:
                value_43 = local_t2p_l21970_51b0929324_0.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                def value_45():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_update_window__e93e01f9c2(state, _Cell(argument0))
                    def clone():
                        return value_45()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__e93e01f9c2, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__e93e01f9c2), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_44, value_47)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__1b21dfec6e = False
def fn_t2p_main_apps_desktop_src_update_window__1b21dfec6e(state, local_t2p_l21975_3ca4b62591_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__1b21dfec6e"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__1b21dfec6e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__1b21dfec6e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__1b21dfec6e = True
    with state._heap.frame(state, (local_t2p_l21975_3ca4b62591_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21975_3ca4b62591_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_update_window__24d44796c7(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__24d44796c7, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__24d44796c7), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_3, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__7b4de53ed3 = False
def fn_t2p_main_apps_desktop_src_update_window__7b4de53ed3(state, local_t2p_l21976_a4bf59f0c6_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__7b4de53ed3"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__7b4de53ed3, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__7b4de53ed3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__7b4de53ed3 = True
    with state._heap.frame(state, (local_t2p_l21976_a4bf59f0c6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21976_a4bf59f0c6_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("timeoutMessage_876")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21976_a4bf59f0c6_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21976_a4bf59f0c6_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_update_window__1b21dfec6e(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__1b21dfec6e, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__1b21dfec6e), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__0b0e5b780c = False
def fn_t2p_main_apps_desktop_src_update_window__0b0e5b780c(state, local_t2p_l21977_9555f44d2b_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__0b0e5b780c"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__0b0e5b780c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__0b0e5b780c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__0b0e5b780c = True
    with state._heap.frame(state, (local_t2p_l21977_9555f44d2b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21977_9555f44d2b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l21977_9555f44d2b_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:876:898:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21977_9555f44d2b_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_update_window__7b4de53ed3(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__7b4de53ed3, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__7b4de53ed3), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__8b4accbc59 = False
def fn_t2p_main_apps_desktop_src_update_window__8b4accbc59(state, local_t2p_l21978_3a39540b73_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__8b4accbc59"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__8b4accbc59, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__8b4accbc59:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__8b4accbc59 = True
    with state._heap.frame(state, (local_t2p_l21978_3a39540b73_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21978_3a39540b73_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("window_854")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21978_3a39540b73_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21978_3a39540b73_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_update_window__0b0e5b780c(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__0b0e5b780c, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__0b0e5b780c), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__5b01d994ec = False
def fn_t2p_main_apps_desktop_src_update_window__5b01d994ec(state, local_t2p_l21979_1cc5bbc337_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__5b01d994ec"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__5b01d994ec, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__5b01d994ec:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_update_window__5b01d994ec = True
    with state._heap.frame(state, (local_t2p_l21979_1cc5bbc337_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21979_1cc5bbc337_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l21979_1cc5bbc337_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:854:874:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21979_1cc5bbc337_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_update_window__8b4accbc59(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__8b4accbc59, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__8b4accbc59), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_window__ad1dfe4d60(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__ad1dfe4d60"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_update_window__c19ed29ecc.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_update_window__b11569084e = False
def fn_t2p_main_apps_desktop_src_update_window__b11569084e(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__b11569084e"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__b11569084e, unit_8bbb157562b1
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__b11569084e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_main_apps_desktop_src_update_window__b11569084e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_apps_desktop_src_update_window_ts:827")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("prepareDesktopUpdateWindow")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(2.0)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_main_apps_desktop_src_update_window__6d8899cb9c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__6d8899cb9c, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__6d8899cb9c), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleAsyncFunction_610_705955a8dd(state, value_1, value_2, value_3, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__5ec9370d0e = False
def fn_t2p_main_apps_desktop_src_update_window__5ec9370d0e(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__5ec9370d0e"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__5ec9370d0e, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__5ec9370d0e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_window__5ec9370d0e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_update_window__c19ed29ecc.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_window__c25509c0c7(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__c25509c0c7, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__c25509c0c7), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_window__78c58177da(state)
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__78c58177da, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__78c58177da), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_t2p_main_apps_desktop_src_update_window__c19ed29ecc.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_window__877fb1ecae(state)
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__877fb1ecae, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__877fb1ecae), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_window__4560ebe517(state)
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_main_apps_desktop_src_update_window__4560ebe517, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_window__4560ebe517), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_window__9d8af269dd = False
def fn_t2p_main_apps_desktop_src_update_window__9d8af269dd(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__9d8af269dd"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__9d8af269dd, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__9d8af269dd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_window__9d8af269dd = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("FULLSCREEN_EXIT_TIMEOUT_MS")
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

_linked_fn_t2p_main_apps_desktop_src_update_window__82500386bf = False
def fn_t2p_main_apps_desktop_src_update_window__82500386bf(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__82500386bf"
    global _linked_fn_t2p_main_apps_desktop_src_update_window__82500386bf, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_window__82500386bf:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_window__82500386bf = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46338_6d2eb4a8f4_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46338_6d2eb4a8f4_1)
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

def fn_t2p_main_apps_desktop_src_update_window__2c2b41e263(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__2c2b41e263"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_update_window__5ec9370d0e(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_window__388b30ed1a(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__388b30ed1a"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_update_window__9d8af269dd(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_window__cdac16bc81(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__cdac16bc81"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_update_window__82500386bf(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_window__3157c15ce0(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_window__3157c15ce0"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_update_window__2c2b41e263(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
