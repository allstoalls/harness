# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_9b81f8d4a2 = False
def fn_t2p_main_apps_desktop_src_welcome_window_9b81f8d4a2(state, local_t2p_l20530_e4d2a22937_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_9b81f8d4a2"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_9b81f8d4a2, unit_232313f05355, unit_6cc3b33a9887, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_9b81f8d4a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_9 as unit_6cc3b33a9887
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_9b81f8d4a2 = True
    with state._heap.frame(state, (local_t2p_l20530_e4d2a22937_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l20530_e4d2a22937_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("window_2439")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l20531_9c53bef6a0_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l20531_9c53bef6a0_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "show"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l20532_d34c2f2749_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l20531_9c53bef6a0_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l20532_d34c2f2749_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l20533_54f4f1b916_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l20533_54f4f1b916_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l20531_9c53bef6a0_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l20532_d34c2f2749_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l20534_f6544d6517_32 = _roots.bind(_Cell(value_32))
                        finally:
                            _roots.heap.poll()
                        value_34 = _roots.keep(local_t2p_l20534_f6544d6517_32)
                        value_35 = _roots.keep(value_34)
                    value_36 = _Cell(value_35)
                    _roots.operands[-1].append(value_36)
                    value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_36)
                    _roots.operands[-1].append(value_37)
                    value_38 = _roots.keep(value_37)
            with _roots.heap.statement_context:
                value_39 = local_t2p_l20530_e4d2a22937_0.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                def value_41():
                    def invoke(argument0):
                        return unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_2a320c7e50(state, _Cell(argument0))
                    def clone():
                        return value_41()
                    return _Function(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_2a320c7e50, invoke, clone, state._function_code(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_2a320c7e50), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_40, value_43)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_1b5d37d88f = False
def fn_t2p_main_apps_desktop_src_welcome_window_1b5d37d88f(state, local_t2p_l20535_a3fac1c72e_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_1b5d37d88f"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_1b5d37d88f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_1b5d37d88f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_1b5d37d88f = True
    with state._heap.frame(state, (local_t2p_l20535_a3fac1c72e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20535_a3fac1c72e_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_welcome_window_9b81f8d4a2(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_main_apps_desktop_src_welcome_window_9b81f8d4a2, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_welcome_window_9b81f8d4a2), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_3, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_0bb9fc7275 = False
def fn_t2p_main_apps_desktop_src_welcome_window_0bb9fc7275(state, local_t2p_l20557_3a7b2a2874_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_0bb9fc7275"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bb9fc7275, unit_69df59563998, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bb9fc7275:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_a as unit_69df59563998
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bb9fc7275 = True
    with state._heap.frame(state, (local_t2p_l20557_3a7b2a2874_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20557_3a7b2a2874_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("disposeHandlers_2531")
                _roots.operands[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l20558_5d55a01885_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l20558_5d55a01885_9)
                    value_12 = _roots.keep(value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("disposeHandlers")
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(True)
                _roots.operands[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_6, value_8, value_13, value_14, value_15)
                _roots.operands[-1].append(value_16)
            with _roots.heap.statement_context:
                value_17 = local_t2p_l20557_3a7b2a2874_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19():
                    def invoke(argument0):
                        return unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_7996835c78(state, _Cell(argument0))
                    def clone():
                        return value_19()
                    return _Function(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_7996835c78, invoke, clone, state._function_code(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_7996835c78), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_18, value_21)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_bc95ae8a7f = False
def fn_t2p_main_apps_desktop_src_welcome_window_bc95ae8a7f(state, local_t2p_l20560_9bd858963c_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_bc95ae8a7f"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_bc95ae8a7f, unit_22bad05d0f60, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_bc95ae8a7f:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_8 as unit_22bad05d0f60
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_bc95ae8a7f = True
    with state._heap.frame(state, (local_t2p_l20560_9bd858963c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20560_9bd858963c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("error_5524")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l20560_9bd858963c_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l20560_9bd858963c_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_dcde60cd67(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_dcde60cd67, invoke, clone, state._function_code(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_dcde60cd67), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_d1431a5ce7 = False
def fn_t2p_main_apps_desktop_src_welcome_window_d1431a5ce7(state, local_t2p_l20563_66e5732b13_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_d1431a5ce7"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_d1431a5ce7, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f1a2a2acaf48, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_d1431a5ce7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_d1431a5ce7 = True
    with state._heap.frame(state, (local_t2p_l20563_66e5732b13_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20563_66e5732b13_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l20563_66e5732b13_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("window_2439")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l20564_65dec915a2_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l20564_65dec915a2_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "loadFile"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l20565_27e060fc42_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l20564_65dec915a2_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l20565_27e060fc42_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l20566_9b7af0296c_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l20566_9b7af0296c_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l20564_65dec915a2_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l20565_27e060fc42_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = _Cell("join")
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_39 = _Cell("app")
                                            _roots.operands[-1].append(value_39)
                                            value_40 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_39)
                                            _roots.operands[-1].append(value_40)
                                            local_t2p_l20567_d642ffcbcc_40 = _roots.bind(_Cell(value_40))
                                        with _roots.heap.statement_context:
                                            value_42 = local_t2p_l20567_d642ffcbcc_40.get()
                                            _roots.operands[-1].append(value_42)
                                            value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                            _roots.operands[-1].append(value_43)
                                            value_44 = _Cell(value_43)
                                            _roots.operands[-1].append(value_44)
                                            value_45 = "getAppPath"
                                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_45,))
                                            _roots.operands[-1].append(value_46)
                                            value_47 = _Cell(value_46)
                                            _roots.operands[-1].append(value_47)
                                            value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_44, value_47)
                                            _roots.operands[-1].append(value_48)
                                            local_t2p_l20568_3b7b5fb7ab_48 = _roots.bind(_Cell(value_48))
                                        with _roots.heap.statement_context:
                                            value_50 = local_t2p_l20567_d642ffcbcc_40.get()
                                            _roots.operands[-1].append(value_50)
                                            value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                            _roots.operands[-1].append(value_51)
                                            value_52 = _Cell(value_51)
                                            _roots.operands[-1].append(value_52)
                                            value_53 = local_t2p_l20568_3b7b5fb7ab_48.get()
                                            _roots.operands[-1].append(value_53)
                                            value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                            _roots.operands[-1].append(value_54)
                                            value_55 = _Cell(value_54)
                                            _roots.operands[-1].append(value_55)
                                            value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_52, value_55)
                                            _roots.operands[-1].append(value_56)
                                            local_t2p_l20569_8885e4084d_56 = _roots.bind(_Cell(value_56))
                                        value_58 = local_t2p_l20569_8885e4084d_56.get()
                                        _roots.operands[-1].append(value_58)
                                        value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                                        _roots.operands[-1].append(value_59)
                                        value_60 = _Cell(value_59)
                                        _roots.operands[-1].append(value_60)
                                        value_61 = local_t2p_l20567_d642ffcbcc_40.get()
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                        _roots.operands[-1].append(value_62)
                                        value_63 = _Cell(value_62)
                                        _roots.operands[-1].append(value_63)
                                        value_64 = local_t2p_l20568_3b7b5fb7ab_48.get()
                                        _roots.operands[-1].append(value_64)
                                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                        _roots.operands[-1].append(value_65)
                                        value_66 = _Cell(value_65)
                                        _roots.operands[-1].append(value_66)
                                        def value_67():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_68 = _Vector([], 0)
                                                    local_t2p_l20570_57ab4bf5b1_68 = _roots.bind(_Cell(value_68))
                                                finally:
                                                    _roots.heap.poll()
                                                value_70 = _roots.keep(local_t2p_l20570_57ab4bf5b1_68)
                                                value_71 = _roots.keep(value_70)
                                            return value_71
                                        value_72 = _roots.keep(value_67())
                                        value_73 = _Cell(value_72)
                                        _roots.operands[-1].append(value_73)
                                        value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_60, value_63, value_66, value_73)
                                        _roots.operands[-1].append(value_74)
                                        value_75 = _roots.keep(value_74)
                                    value_76 = _Cell(value_75)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = "renderer"
                                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_77,))
                                    _roots.operands[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = "welcome.html"
                                    value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_80,))
                                    _roots.operands[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _roots.operands[-1].append(value_82)
                                    value_83 = _roots.keep(_Vector([value_76, value_79, value_82], 3))
                                    local_t2p_l20571_f79bd605c7_83 = _roots.bind(_Cell(value_83))
                                value_85 = _roots.keep(local_t2p_l20571_f79bd605c7_83)
                                value_86 = _roots.keep(value_85)
                            value_87 = _Cell(value_86)
                            _roots.operands[-1].append(value_87)
                            value_88 = _Cell("join")
                            _roots.operands[-1].append(value_88)
                            value_89 = _Cell(True)
                            _roots.operands[-1].append(value_89)
                            value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_36, value_38, value_87, value_88, value_89)
                            _roots.operands[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _roots.operands[-1].append(value_91)
                            value_92 = _roots.keep(_Vector([value_91], 1))
                            local_t2p_l20572_bd64844754_92 = _roots.bind(_Cell(value_92))
                        value_94 = _roots.keep(local_t2p_l20572_bd64844754_92)
                        value_95 = _roots.keep(value_94)
                    value_96 = _Cell(value_95)
                    _roots.operands[-1].append(value_96)
                    value_97 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_96)
                    _roots.operands[-1].append(value_97)
                    value_98 = _roots.keep(value_97)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_99)
            with _roots.heap.statement_context:
                value_101 = local_t2p_l20563_66e5732b13_0.get()
                _roots.operands[-1].append(value_101)
                value_102 = _Cell(value_101)
                _roots.operands[-1].append(value_102)
                def value_103():
                    def invoke(argument0):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_8363deee66(state, _Cell(argument0))
                    def clone():
                        return value_103()
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_8363deee66, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_8363deee66), (state, ))
                value_104 = _roots.keep(value_103())
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_102, value_105)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_7b58fb023f = False
def fn_t2p_main_apps_desktop_src_welcome_window_7b58fb023f(state, local_t2p_l20600_a28ef77156_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_7b58fb023f"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_7b58fb023f, unit_232313f05355, unit_724c510fddfa, unit_8bbb157562b1, unit_a28d0c353178, unit_a904260255fe, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_7b58fb023f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_b as unit_a904260255fe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_7b58fb023f = True
    with state._heap.frame(state, (local_t2p_l20600_a28ef77156_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l20600_a28ef77156_0.get()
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
                        local_t2p_l20601_4c2c2d985f_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20601_4c2c2d985f_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "setWindowOpenHandler"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l20602_798387f539_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20601_4c2c2d985f_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l20602_798387f539_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l20603_f3132b7129_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l20603_f3132b7129_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l20601_4c2c2d985f_8.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l20602_798387f539_16.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_35 = _Cell("")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(0.0)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell("() => ({ action: 'deny' })")
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(False)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(True)
                            _roots.operands[-1].append(value_39)
                            def value_40():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_e916be7e93(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_40()
                                return _Function(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_e916be7e93, invoke, clone, state._function_code(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_e916be7e93), (state, ))
                            value_41 = _roots.keep(value_40())
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_35, value_36, value_37, value_38, value_39, value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_44], 1))
                            local_t2p_l20604_4ec9fbd6e5_45 = _roots.bind(_Cell(value_45))
                        value_47 = _roots.keep(local_t2p_l20604_4ec9fbd6e5_45)
                        value_48 = _roots.keep(value_47)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_28, value_31, value_34, value_49)
                    _roots.operands[-1].append(value_50)
                    value_51 = _roots.keep(value_50)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l20600_a28ef77156_0.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                def value_54():
                    def invoke(argument0):
                        return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_91922e1577(state, _Cell(argument0))
                    def clone():
                        return value_54()
                    return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_91922e1577, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_91922e1577), (state, ))
                value_55 = _roots.keep(value_54())
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_53, value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_e10e850249 = False
def fn_t2p_main_apps_desktop_src_welcome_window_e10e850249(state, local_t2p_l20689_6b6526d536_0, local_t2p_l20690_e424f2f9b3_1, local_t2p_l20691_75373ac683_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_e10e850249"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_e10e850249, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_b874a295ff45, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_e10e850249:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_1 as unit_b874a295ff45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_e10e850249 = True
    with state._heap.frame(state, (local_t2p_l20689_6b6526d536_0, local_t2p_l20690_e424f2f9b3_1, local_t2p_l20691_75373ac683_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20691_75373ac683_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20691_75373ac683_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("id_4803")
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
                value_24 = local_t2p_l20691_75373ac683_2.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l20689_6b6526d536_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l20690_e424f2f9b3_1.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                def value_30(capture0, capture1):
                    def invoke(argument2):
                        return unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_6dd239490c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        return value_30(value_32, value_34)
                    return _Function(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_6dd239490c, invoke, clone, state._function_code(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_6dd239490c), (state, capture0, capture1,))
                value_35 = _roots.keep(value_30(value_27, value_29))
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_6cbce79b5f = False
def fn_t2p_main_apps_desktop_src_welcome_window_6cbce79b5f(state, local_t2p_l20739_b6a95a9810_0, local_t2p_l20740_70b0f27f16_1, local_t2p_l20741_ac34fe9747_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_6cbce79b5f"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_6cbce79b5f, unit_86e89513907c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_6cbce79b5f:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_6cbce79b5f = True
    with state._heap.frame(state, (local_t2p_l20739_b6a95a9810_0, local_t2p_l20740_70b0f27f16_1, local_t2p_l20741_ac34fe9747_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20741_ac34fe9747_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20739_b6a95a9810_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20740_70b0f27f16_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_a2e2e54a8c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_a2e2e54a8c, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_a2e2e54a8c), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_54e15d19a5 = False
def fn_t2p_main_apps_desktop_src_welcome_window_54e15d19a5(state, local_t2p_l20852_68a8ff508f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_54e15d19a5"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_54e15d19a5, unit_0471400225de, unit_232313f05355, unit_27b754acc311, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a28d0c353178, unit_a904260255fe, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_54e15d19a5:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src import welcome_api_25c3099369 as unit_27b754acc311
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_b as unit_a904260255fe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_54e15d19a5 = True
    with state._heap.frame(state, (local_t2p_l20852_68a8ff508f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("ipcMain")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l20853_e61fdf2018_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l20853_e61fdf2018_3.get()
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
                        local_t2p_l20854_bf5c811ed4_11 = _roots.bind(_Cell(value_11))
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l20853_e61fdf2018_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l20854_bf5c811ed4_11.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_15, value_18)
                        _roots.operands[-1].append(value_19)
                        local_t2p_l20855_5358d26a79_19 = _roots.bind(_Cell(value_19))
                    value_21 = local_t2p_l20855_5358d26a79_19.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = local_t2p_l20853_e61fdf2018_3.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l20854_bf5c811ed4_11.get()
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
                            value_36 = _Cell("saveApiKey")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(2.0)
                            _roots.operands[-1].append(value_40)
                            value_41 = local_t2p_l20852_68a8ff508f_0.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell("operations_2309")
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_42, value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l20852_68a8ff508f_0.get()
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
                                    return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_844cb1fb78(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                def clone():
                                    value_52 = capture0.get()
                                    value_53 = _Cell(value_52)
                                    value_54 = capture1.get()
                                    value_55 = _Cell(value_54)
                                    return value_51(value_53, value_55)
                                return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_844cb1fb78, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_844cb1fb78), (state, capture0, capture1,))
                            value_56 = _roots.keep(value_51(value_45, value_50))
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_39, value_40, value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_38, value_59], 2))
                            local_t2p_l20856_6bff6947f9_60 = _roots.bind(_Cell(value_60))
                        value_62 = _roots.keep(local_t2p_l20856_6bff6947f9_60)
                        value_63 = _roots.keep(value_62)
                    value_64 = _Cell(value_63)
                    _roots.operands[-1].append(value_64)
                    value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_23, value_26, value_29, value_64)
                    _roots.operands[-1].append(value_65)
                    value_66 = _roots.keep(value_65)
            with _roots.heap.statement_context:
                value_67 = local_t2p_l20852_68a8ff508f_0.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                def value_69():
                    def invoke(argument0):
                        return unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_fc5f79ddb8(state, _Cell(argument0))
                    def clone():
                        return value_69()
                    return _Function(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_fc5f79ddb8, invoke, clone, state._function_code(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_fc5f79ddb8), (state, ))
                value_70 = _roots.keep(value_69())
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_68, value_71)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_a20e421618 = False
def fn_t2p_main_apps_desktop_src_welcome_window_a20e421618(state, local_t2p_l20984_186c712934_0, local_t2p_l20985_815ffff35a_1, local_t2p_l20986_bf4ed3c169_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_a20e421618"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_a20e421618, unit_22bad05d0f60, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_a20e421618:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_8 as unit_22bad05d0f60
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_a20e421618 = True
    with state._heap.frame(state, (local_t2p_l20984_186c712934_0, local_t2p_l20985_815ffff35a_1, local_t2p_l20986_bf4ed3c169_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20986_bf4ed3c169_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("attributes_3430")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20986_bf4ed3c169_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20986_bf4ed3c169_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20984_186c712934_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20985_815ffff35a_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_754545bb49(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_754545bb49, invoke, clone, state._function_code(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_754545bb49), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_09bc71cd62 = False
def fn_t2p_main_apps_desktop_src_welcome_window_09bc71cd62(state, local_t2p_l20990_3b00cb75ea_0, local_t2p_l20991_611688d6d3_1, local_t2p_l20992_95ec2c3d3e_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_09bc71cd62"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_09bc71cd62, unit_69df59563998, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_09bc71cd62:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_a as unit_69df59563998
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_09bc71cd62 = True
    with state._heap.frame(state, (local_t2p_l20990_3b00cb75ea_0, local_t2p_l20991_611688d6d3_1, local_t2p_l20992_95ec2c3d3e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20992_95ec2c3d3e_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("eventName_3410")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20992_95ec2c3d3e_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20992_95ec2c3d3e_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20990_3b00cb75ea_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20991_611688d6d3_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_88a2aa1986(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_88a2aa1986, invoke, clone, state._function_code(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_88a2aa1986), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_26ab6c56ae = False
def fn_t2p_main_apps_desktop_src_welcome_window_26ab6c56ae(state, local_t2p_l21096_7326060475_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_26ab6c56ae"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_26ab6c56ae, unit_86e89513907c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_26ab6c56ae:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_26ab6c56ae = True
    with state._heap.frame(state, (local_t2p_l21096_7326060475_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21096_7326060475_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l21096_7326060475_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:2286:2307:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21096_7326060475_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_c12ce603b7(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_c12ce603b7, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_c12ce603b7), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value
