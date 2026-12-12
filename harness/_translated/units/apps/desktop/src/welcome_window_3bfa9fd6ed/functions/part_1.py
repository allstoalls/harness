# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_215785cfa7 = False
def fn_t2p_main_apps_desktop_src_welcome_window_215785cfa7(state, local_t2p_l20546_c9f090bff1_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_215785cfa7"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_215785cfa7, unit_232313f05355, unit_724c510fddfa, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_215785cfa7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_215785cfa7 = True
    with state._heap.frame(state, (local_t2p_l20546_c9f090bff1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l20546_c9f090bff1_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("window_2439")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l20547_7b9b40f8f0_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l20547_7b9b40f8f0_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "destroy"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l20548_1cae627bc1_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l20547_7b9b40f8f0_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l20548_1cae627bc1_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l20549_226b1b7814_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l20549_226b1b7814_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l20547_7b9b40f8f0_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l20548_1cae627bc1_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l20550_c325a8e297_32 = _roots.bind(_Cell(value_32))
                        finally:
                            _roots.heap.poll()
                        value_34 = _roots.keep(local_t2p_l20550_c325a8e297_32)
                        value_35 = _roots.keep(value_34)
                    value_36 = _Cell(value_35)
                    _roots.operands[-1].append(value_36)
                    value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_36)
                    _roots.operands[-1].append(value_37)
                    value_38 = _roots.keep(value_37)
            with _roots.heap.statement_context:
                value_39 = local_t2p_l20546_c9f090bff1_0.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                def value_41():
                    def invoke(argument0):
                        return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba(state, _Cell(argument0))
                    def clone():
                        return value_41()
                    return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_0a49d44fba), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_40, value_43)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_54d0800acc = False
def fn_t2p_main_apps_desktop_src_welcome_window_54d0800acc(state, local_t2p_l20633_9961b6d00f_0, local_t2p_l20634_6847fc1d80_1, local_t2p_l20635_749b11f231_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_54d0800acc"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_54d0800acc, unit_22bad05d0f60, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_54d0800acc:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_8 as unit_22bad05d0f60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_54d0800acc = True
    with state._heap.frame(state, (local_t2p_l20633_9961b6d00f_0, local_t2p_l20634_6847fc1d80_1, local_t2p_l20635_749b11f231_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20635_749b11f231_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20635_749b11f231_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("id_5045")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = "string"
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_14, value_17)
                value_19 = _roots.keep(not (value_18))
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_20,))
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l20635_749b11f231_2.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l20633_9961b6d00f_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l20634_6847fc1d80_1.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                def value_30(capture0, capture1):
                    def invoke(argument2):
                        return unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_c81f04b7f1(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        return value_30(value_32, value_34)
                    return _Function(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_c81f04b7f1, invoke, clone, state._function_code(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_c81f04b7f1), (state, capture0, capture1,))
                value_35 = _roots.keep(value_30(value_27, value_29))
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_6dd239490c = False
def fn_t2p_main_apps_desktop_src_welcome_window_6dd239490c(state, local_t2p_l20686_13c7c28122_0, local_t2p_l20687_1d40c00113_1, local_t2p_l20688_7bd6381173_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_6dd239490c"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_6dd239490c, unit_724c510fddfa, unit_978244ecfe9e, unit_a28d0c353178, unit_e67739e3bc52
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_6dd239490c:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_c as unit_e67739e3bc52
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_6dd239490c = True
    with state._heap.frame(state, (local_t2p_l20686_13c7c28122_0, local_t2p_l20687_1d40c00113_1, local_t2p_l20688_7bd6381173_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20688_7bd6381173_2.get()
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
                        value_9 = local_t2p_l20688_7bd6381173_2.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l20686_13c7c28122_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l20687_1d40c00113_1.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_85823683d7(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_85823683d7, invoke, clone, state._function_code(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_85823683d7), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_21)
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l20688_7bd6381173_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l20686_13c7c28122_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l20687_1d40c00113_1.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_c67687f657(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_c67687f657, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_c67687f657), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_8670bff0b0 = False
def fn_t2p_main_apps_desktop_src_welcome_window_8670bff0b0(state, local_t2p_l20765_ee41d2dab6_0, local_t2p_l20766_492ab57732_1, local_t2p_l20767_a270259855_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_8670bff0b0"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_8670bff0b0, unit_232313f05355, unit_a28d0c353178, unit_b2bd8b789688, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_8670bff0b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_8670bff0b0 = True
    with state._heap.frame(state, (local_t2p_l20765_ee41d2dab6_0, local_t2p_l20766_492ab57732_1, local_t2p_l20767_a270259855_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20767_a270259855_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l20765_ee41d2dab6_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l20768_7105a6874c_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20768_7105a6874c_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "skip"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l20769_362cc1e7b1_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20768_7105a6874c_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l20769_362cc1e7b1_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l20770_f0b77ac9be_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l20770_f0b77ac9be_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l20768_7105a6874c_8.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l20769_362cc1e7b1_16.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = _Vector([], 0)
                            local_t2p_l20771_6ff393bb18_35 = _roots.bind(_Cell(value_35))
                        finally:
                            _roots.heap.poll()
                        value_37 = _roots.keep(local_t2p_l20771_6ff393bb18_35)
                        value_38 = _roots.keep(value_37)
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_28, value_31, value_34, value_39)
                    _roots.operands[-1].append(value_40)
                    value_41 = _roots.keep(value_40)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_42)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l20767_a270259855_2.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l20765_ee41d2dab6_0.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l20766_492ab57732_1.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                def value_50(capture0, capture1):
                    def invoke(argument2):
                        return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_375169f6aa(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        return value_50(value_52, value_54)
                    return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_375169f6aa, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_375169f6aa), (state, capture0, capture1,))
                value_55 = _roots.keep(value_50(value_47, value_49))
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_45, value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_1043b8fa15 = False
def fn_t2p_main_apps_desktop_src_welcome_window_1043b8fa15(state, local_t2p_l21086_ecd3d97853_0, local_t2p_l21087_b6617c03c3_1, local_t2p_l21088_2f7cd87f10_2, local_t2p_l21089_a0e8e7520a_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_1043b8fa15"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_1043b8fa15, unit_803c31a50557, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_1043b8fa15:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_3 as unit_803c31a50557
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_1043b8fa15 = True
    with state._heap.frame(state, (local_t2p_l21086_ecd3d97853_0, local_t2p_l21087_b6617c03c3_1, local_t2p_l21088_2f7cd87f10_2, local_t2p_l21089_a0e8e7520a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21087_b6617c03c3_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l21089_a0e8e7520a_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21086_ecd3d97853_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21089_a0e8e7520a_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l21089_a0e8e7520a_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(1.0)
                _roots.operands[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_159748f518(state, value_7, value_9, value_12, value_17, value_22)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_ca7a2fb0b2 = False
def fn_t2p_main_apps_desktop_src_welcome_window_ca7a2fb0b2(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ca7a2fb0b2"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca7a2fb0b2, unit_0471400225de, unit_0e7b8e6c438b, unit_5f1acd6a945c, unit_b2bd8b789688, unit_ca9fd11e9478, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca7a2fb0b2:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_7 as unit_0e7b8e6c438b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca7a2fb0b2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_ca45b8427e(state)
                    def clone():
                        return value_3()
                    return _Function(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_ca45b8427e, invoke, clone, state._function_code(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_ca45b8427e), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_59a037b54d(state)
                    def clone():
                        return value_6()
                    return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_59a037b54d, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_59a037b54d), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_1b1b086492(state)
                    def clone():
                        return value_12()
                    return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_1b1b086492, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_1b1b086492), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_22ea2e26d0(state)
                    def clone():
                        return value_15()
                    return _Function(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_22ea2e26d0, invoke, clone, state._function_code(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_22ea2e26d0), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_4d24fc4f4b = False
def fn_t2p_main_apps_desktop_src_welcome_window_4d24fc4f4b(state):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_4d24fc4f4b"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_4d24fc4f4b, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_4d24fc4f4b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_4d24fc4f4b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46332_93f0c1c70b_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46332_93f0c1c70b_1)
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
