# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_ca0edf77b1 = False
def fn_t2p_main_apps_desktop_src_welcome_window_ca0edf77b1(state, local_t2p_l20522_922f931090_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ca0edf77b1"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca0edf77b1, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca0edf77b1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca0edf77b1 = True
    with state._heap.frame(state, (local_t2p_l20522_922f931090_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20522_922f931090_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l20522_922f931090_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba = False
def fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba(state, local_t2p_l20545_173ed2cf8f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba, unit_a28d0c353178, unit_a904260255fe
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_b as unit_a904260255fe
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba = True
    with state._heap.frame(state, (local_t2p_l20545_173ed2cf8f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20545_173ed2cf8f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l20545_173ed2cf8f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("error_5524")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l20545_173ed2cf8f_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_08cfb13e0a(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_08cfb13e0a, invoke, clone, state._function_code(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_08cfb13e0a), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_18753a1255 = False
def fn_t2p_main_apps_desktop_src_welcome_window_18753a1255(state, local_t2p_l20551_5ec6f71330_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_18753a1255"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_18753a1255, unit_978244ecfe9e, unit_a28d0c353178, unit_b874a295ff45
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_18753a1255:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_1 as unit_b874a295ff45
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_18753a1255 = True
    with state._heap.frame(state, (local_t2p_l20551_5ec6f71330_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20551_5ec6f71330_0.get()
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
                        value_7 = local_t2p_l20551_5ec6f71330_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_215785cfa7(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_215785cfa7, invoke, clone, state._function_code(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_215785cfa7), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l20551_5ec6f71330_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_91922e1577 = False
def fn_t2p_main_apps_desktop_src_welcome_window_91922e1577(state, local_t2p_l20587_96d82aca81_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_91922e1577"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_91922e1577, unit_232313f05355, unit_86e89513907c, unit_8bbb157562b1, unit_a28d0c353178, unit_b2bd8b789688, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_91922e1577:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_91922e1577 = True
    with state._heap.frame(state, (local_t2p_l20587_96d82aca81_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l20587_96d82aca81_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("window_2439")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell("webContents")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l20588_66ea060e58_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20588_66ea060e58_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "on"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l20589_1648ec8e37_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20588_66ea060e58_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l20589_1648ec8e37_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l20590_bd2fc29598_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l20590_bd2fc29598_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l20588_66ea060e58_8.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l20589_1648ec8e37_16.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_35 = "will-navigate"
                            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_35,))
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("")
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(1.0)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell("(event) => { event.preventDefault() }")
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(False)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(True)
                            _roots.operands[-1].append(value_42)
                            def value_43():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_4b1e1d3acf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_43()
                                return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_4b1e1d3acf, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_4b1e1d3acf), (state, ))
                            value_44 = _roots.keep(value_43())
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_38, value_39, value_40, value_41, value_42, value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = _roots.keep(_Vector([value_37, value_47], 2))
                            local_t2p_l20591_140c649ca5_48 = _roots.bind(_Cell(value_48))
                        value_50 = _roots.keep(local_t2p_l20591_140c649ca5_48)
                        value_51 = _roots.keep(value_50)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_28, value_31, value_34, value_52)
                    _roots.operands[-1].append(value_53)
                    value_54 = _roots.keep(value_53)
            with _roots.heap.statement_context:
                value_55 = local_t2p_l20587_96d82aca81_0.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                def value_57():
                    def invoke(argument0):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_7bec30bc62(state, _Cell(argument0))
                    def clone():
                        return value_57()
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_7bec30bc62, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_7bec30bc62), (state, ))
                value_58 = _roots.keep(value_57())
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_56, value_59)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_62a82590c1 = False
def fn_t2p_main_apps_desktop_src_welcome_window_62a82590c1(state, local_t2p_l20626_7d88192678_0, local_t2p_l20627_ac3ece4fd7_1, local_t2p_l20628_6b97dbb098_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_62a82590c1"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_62a82590c1, unit_0df8c66bf139, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_62a82590c1:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_4 as unit_0df8c66bf139
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_62a82590c1 = True
    with state._heap.frame(state, (local_t2p_l20626_7d88192678_0, local_t2p_l20627_ac3ece4fd7_1, local_t2p_l20628_6b97dbb098_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20628_6b97dbb098_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("Error")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = "desktop welcome: invalid attempt"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l20629_f0f4cafe55_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l20629_f0f4cafe55_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_9, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20628_6b97dbb098_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20626_7d88192678_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20627_ac3ece4fd7_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_18c234e81f(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_18c234e81f, invoke, clone, state._function_code(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_18c234e81f), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_ec3a529561 = False
def fn_t2p_main_apps_desktop_src_welcome_window_ec3a529561(state, local_t2p_l20652_427a08adde_0, local_t2p_l20653_810a91b892_1, local_t2p_l20654_27cec2bfcb_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ec3a529561"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ec3a529561, unit_69df59563998, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ec3a529561:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_a as unit_69df59563998
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ec3a529561 = True
    with state._heap.frame(state, (local_t2p_l20652_427a08adde_0, local_t2p_l20653_810a91b892_1, local_t2p_l20654_27cec2bfcb_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20654_27cec2bfcb_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20654_27cec2bfcb_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:5038:5043:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20654_27cec2bfcb_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20652_427a08adde_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20653_810a91b892_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_0be0ed6768(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_0be0ed6768, invoke, clone, state._function_code(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_0be0ed6768), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_c67687f657 = False
def fn_t2p_main_apps_desktop_src_welcome_window_c67687f657(state, local_t2p_l20672_04bad3b28b_0, local_t2p_l20673_8e5147f3bd_1, local_t2p_l20674_2b232f4b70_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_c67687f657"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_c67687f657, unit_232313f05355, unit_86e89513907c, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_c67687f657:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_c67687f657 = True
    with state._heap.frame(state, (local_t2p_l20672_04bad3b28b_0, local_t2p_l20673_8e5147f3bd_1, local_t2p_l20674_2b232f4b70_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20674_2b232f4b70_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l20672_04bad3b28b_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l20675_a933da17b1_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20675_a933da17b1_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "cancelSignIn"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l20676_d8ab804a4a_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20675_a933da17b1_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l20676_d8ab804a4a_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l20677_41ee5e3847_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l20677_41ee5e3847_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l20675_a933da17b1_8.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l20676_d8ab804a4a_16.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_35 = local_t2p_l20674_2b232f4b70_2.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell("id_4803")
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_36, value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _roots.keep(_Vector([value_39], 1))
                            local_t2p_l20678_020200481d_40 = _roots.bind(_Cell(value_40))
                        value_42 = _roots.keep(local_t2p_l20678_020200481d_40)
                        value_43 = _roots.keep(value_42)
                    value_44 = _Cell(value_43)
                    _roots.operands[-1].append(value_44)
                    value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_28, value_31, value_34, value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = _roots.keep(value_45)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_47)
            with _roots.heap.statement_context:
                value_49 = local_t2p_l20674_2b232f4b70_2.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l20672_04bad3b28b_0.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l20673_8e5147f3bd_1.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                def value_55(capture0, capture1):
                    def invoke(argument2):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_1978a4deae(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        return value_55(value_57, value_59)
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_1978a4deae, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_1978a4deae), (state, capture0, capture1,))
                value_60 = _roots.keep(value_55(value_52, value_54))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_50, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_8cecbb04f1 = False
def fn_t2p_main_apps_desktop_src_welcome_window_8cecbb04f1(state, local_t2p_l20699_3961f31a79_0, local_t2p_l20700_a6d098b3fe_1, local_t2p_l20701_dad53ac418_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_8cecbb04f1"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_8cecbb04f1, unit_a28d0c353178, unit_a904260255fe
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_8cecbb04f1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_b as unit_a904260255fe
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_8cecbb04f1 = True
    with state._heap.frame(state, (local_t2p_l20699_3961f31a79_0, local_t2p_l20700_a6d098b3fe_1, local_t2p_l20701_dad53ac418_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20701_dad53ac418_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("id_4803")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20701_dad53ac418_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20701_dad53ac418_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20699_3961f31a79_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20700_a6d098b3fe_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_b5f5db85e0(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_b5f5db85e0, invoke, clone, state._function_code(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_b5f5db85e0), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_cf024b42b4 = False
def fn_t2p_main_apps_desktop_src_welcome_window_cf024b42b4(state, local_t2p_l20702_c3977f59e1_0, local_t2p_l20703_bc75e04bc7_1, local_t2p_l20704_54a85e8378_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_cf024b42b4"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_cf024b42b4, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_cf024b42b4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_cf024b42b4 = True
    with state._heap.frame(state, (local_t2p_l20702_c3977f59e1_0, local_t2p_l20703_bc75e04bc7_1, local_t2p_l20704_54a85e8378_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20704_54a85e8378_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20704_54a85e8378_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:4803:4814:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20704_54a85e8378_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20702_c3977f59e1_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20703_bc75e04bc7_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_main_apps_desktop_src_welcome_window_8cecbb04f1(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(fn_t2p_main_apps_desktop_src_welcome_window_8cecbb04f1, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_welcome_window_8cecbb04f1), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_5935c094c3 = False
def fn_t2p_main_apps_desktop_src_welcome_window_5935c094c3(state, local_t2p_l20754_751a6cbc6e_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_5935c094c3"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_5935c094c3, unit_0471400225de, unit_232313f05355, unit_27b754acc311, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a28d0c353178, unit_b2bd8b789688, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_5935c094c3:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src import welcome_api_25c3099369 as unit_27b754acc311
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_5935c094c3 = True
    with state._heap.frame(state, (local_t2p_l20754_751a6cbc6e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("ipcMain")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l20755_6b6bb0d140_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l20755_6b6bb0d140_3.get()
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
                        local_t2p_l20756_34601cc3bd_11 = _roots.bind(_Cell(value_11))
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l20755_6b6bb0d140_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l20756_34601cc3bd_11.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_15, value_18)
                        _roots.operands[-1].append(value_19)
                        local_t2p_l20757_d6f640a3fc_19 = _roots.bind(_Cell(value_19))
                    value_21 = local_t2p_l20757_d6f640a3fc_19.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = local_t2p_l20755_6b6bb0d140_3.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l20756_34601cc3bd_11.get()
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
                            value_36 = _Cell("start")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(1.0)
                            _roots.operands[-1].append(value_40)
                            value_41 = local_t2p_l20754_751a6cbc6e_0.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell("operations_2309")
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_42, value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l20754_751a6cbc6e_0.get()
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
                                    return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_2eb26d1e02(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                def clone():
                                    value_52 = capture0.get()
                                    value_53 = _Cell(value_52)
                                    value_54 = capture1.get()
                                    value_55 = _Cell(value_54)
                                    return value_51(value_53, value_55)
                                return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_2eb26d1e02, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_2eb26d1e02), (state, capture0, capture1,))
                            value_56 = _roots.keep(value_51(value_45, value_50))
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_39, value_40, value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_38, value_59], 2))
                            local_t2p_l20758_01ea02ecf9_60 = _roots.bind(_Cell(value_60))
                        value_62 = _roots.keep(local_t2p_l20758_01ea02ecf9_60)
                        value_63 = _roots.keep(value_62)
                    value_64 = _Cell(value_63)
                    _roots.operands[-1].append(value_64)
                    value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_23, value_26, value_29, value_64)
                    _roots.operands[-1].append(value_65)
                    value_66 = _roots.keep(value_65)
            with _roots.heap.statement_context:
                value_67 = local_t2p_l20754_751a6cbc6e_0.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                def value_69():
                    def invoke(argument0):
                        return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_8b5d82feee(state, _Cell(argument0))
                    def clone():
                        return value_69()
                    return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_8b5d82feee, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_8b5d82feee), (state, ))
                value_70 = _roots.keep(value_69())
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_68, value_71)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_aa9f581678 = False
def fn_t2p_main_apps_desktop_src_welcome_window_aa9f581678(state, local_t2p_l20785_1768373885_0, local_t2p_l20786_d01d85d13d_1, local_t2p_l20787_a385523b5b_2, local_t2p_l20788_c49e66980d_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_aa9f581678"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_aa9f581678, unit_0e7b8e6c438b, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_aa9f581678:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_7 as unit_0e7b8e6c438b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_aa9f581678 = True
    with state._heap.frame(state, (local_t2p_l20785_1768373885_0, local_t2p_l20786_d01d85d13d_1, local_t2p_l20787_a385523b5b_2, local_t2p_l20788_c49e66980d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20787_a385523b5b_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20788_c49e66980d_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l20789_c7fe4d7d53_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l20789_c7fe4d7d53_10.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell("@t2:async:4572:4577:parameterInput")
                            _roots.operands[-1].append(value_16)
                            value_17 = local_t2p_l20788_c49e66980d_3.get()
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
                            value_23 = local_t2p_l20789_c7fe4d7d53_10.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("event_4572")
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell("event")
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(True)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_24, value_25, value_26, value_27)
                        with _roots.heap.statement_context:
                            value_29 = local_t2p_l20789_c7fe4d7d53_10.get()
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = local_t2p_l20785_1768373885_0.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = local_t2p_l20786_d01d85d13d_1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            def value_35(capture0, capture1):
                                def invoke(argument2):
                                    return unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_0bef285ea4(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_36 = capture0.get()
                                    value_37 = _Cell(value_36)
                                    value_38 = capture1.get()
                                    value_39 = _Cell(value_38)
                                    return value_35(value_37, value_39)
                                return _Function(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_0bef285ea4, invoke, clone, state._function_code(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_0bef285ea4), (state, capture0, capture1,))
                            value_40 = _roots.keep(value_35(value_32, value_34))
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_30, value_41)
                            _roots.operands[-1].append(value_42)
                            raise _Return(value_42)
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20790_ea622e675d_42 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_44 = local_t2p_l20789_c7fe4d7d53_10.get()
                                    _roots.operands[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _roots.operands[-1].append(value_45)
                                    value_46 = local_t2p_l20790_ea622e675d_42.get()
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_45, value_48)
                                with _roots.heap.statement_context:
                                    value_50 = local_t2p_l20789_c7fe4d7d53_10.get()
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_4f6610b922 = False
def fn_t2p_main_apps_desktop_src_welcome_window_4f6610b922(state, local_t2p_l20812_a1e28cd968_0, local_t2p_l20813_a31623bbd2_1, local_t2p_l20814_d4d98383df_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_4f6610b922"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_4f6610b922, unit_0471400225de, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_4f6610b922:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_4f6610b922 = True
    with state._heap.frame(state, (local_t2p_l20812_a1e28cd968_0, local_t2p_l20813_a31623bbd2_1, local_t2p_l20814_d4d98383df_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20814_d4d98383df_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l20815_c839d8ff24_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l20815_c839d8ff24_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("ok")
                        _roots.operands[-1].append(value_11)
                        value_12 = False
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_10, value_11, value_14)
                    value_16 = local_t2p_l20815_c839d8ff24_6.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20814_d4d98383df_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20812_a1e28cd968_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20813_a31623bbd2_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_951675d30e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_951675d30e, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_951675d30e), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_d551e87715 = False
def fn_t2p_main_apps_desktop_src_welcome_window_d551e87715(state, local_t2p_l20922_ed16bc212c_0, local_t2p_l20923_a560581f4a_1, local_t2p_l20924_db446e0a74_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_d551e87715"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_d551e87715, unit_a28d0c353178, unit_a904260255fe
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_d551e87715:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_b as unit_a904260255fe
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_d551e87715 = True
    with state._heap.frame(state, (local_t2p_l20922_ed16bc212c_0, local_t2p_l20923_a560581f4a_1, local_t2p_l20924_db446e0a74_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20924_db446e0a74_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20922_ed16bc212c_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20923_a560581f4a_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_65d7db4be7(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_65d7db4be7, invoke, clone, state._function_code(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_65d7db4be7), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_7d3e68e030 = False
def fn_t2p_main_apps_desktop_src_welcome_window_7d3e68e030(state, local_t2p_l20999_9d31a40af0_0, local_t2p_l21000_cd6d862dd5_1, local_t2p_l21001_87e14ef661_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_7d3e68e030"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_7d3e68e030, unit_a28d0c353178, unit_e67739e3bc52
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_7d3e68e030:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_c as unit_e67739e3bc52
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_7d3e68e030 = True
    with state._heap.frame(state, (local_t2p_l20999_9d31a40af0_0, local_t2p_l21000_cd6d862dd5_1, local_t2p_l21001_87e14ef661_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l21001_87e14ef661_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21001_87e14ef661_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:3403:3408:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l21001_87e14ef661_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20999_9d31a40af0_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l21000_cd6d862dd5_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_cefb1170a4(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_cefb1170a4, invoke, clone, state._function_code(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_cefb1170a4), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_1a3da6a875 = False
def fn_t2p_main_apps_desktop_src_welcome_window_1a3da6a875(state, local_t2p_l21035_6d19617bb6_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_1a3da6a875"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_1a3da6a875, unit_0e7b8e6c438b, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_1a3da6a875:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_7 as unit_0e7b8e6c438b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_1a3da6a875 = True
    with state._heap.frame(state, (local_t2p_l21035_6d19617bb6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21035_6d19617bb6_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("assertSender_2970")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21035_6d19617bb6_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21035_6d19617bb6_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_ea3fbef742(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_ea3fbef742, invoke, clone, state._function_code(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_ea3fbef742), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_da85813ca6 = False
def fn_t2p_main_apps_desktop_src_welcome_window_da85813ca6(state, local_t2p_l21071_ab446208b8_0, local_t2p_l21072_7d4de2be08_1, local_t2p_l21073_7d4fe8b196_2, local_t2p_l21074_7a3b562a6c_3, local_t2p_l21075_fb10a48693_4):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_da85813ca6"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_da85813ca6, unit_41ac5c69043b
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_da85813ca6:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_5 as unit_41ac5c69043b
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_da85813ca6 = True
    with state._heap.frame(state, (local_t2p_l21071_ab446208b8_0, local_t2p_l21072_7d4de2be08_1, local_t2p_l21073_7d4fe8b196_2, local_t2p_l21074_7a3b562a6c_3, local_t2p_l21075_fb10a48693_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l21071_ab446208b8_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l21075_fb10a48693_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21072_7d4de2be08_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21073_7d4fe8b196_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_f1b8e1b4cc(state, value_7, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value
