# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_59a037b54d = False
def fn_t2p_main_apps_desktop_src_welcome_window_59a037b54d(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_59a037b54d"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_59a037b54d, unit_ca9fd11e9478, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_59a037b54d:
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_59a037b54d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_welcome_window_9b4b2dcc0b.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2, value_4)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_58cc3e43e4 = False
def fn_t2p_main_apps_desktop_src_welcome_window_58cc3e43e4(state, local_t2p_l20575_a9617d6f77_0, local_t2p_l20576_0462a37edc_1, local_t2p_l20577_327b6f48ae_2, local_t2p_l20578_1c8364c8dd_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_58cc3e43e4"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_58cc3e43e4, unit_232313f05355, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_58cc3e43e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_58cc3e43e4 = True
    with state._heap.frame(state, (local_t2p_l20575_a9617d6f77_0, local_t2p_l20576_0462a37edc_1, local_t2p_l20577_327b6f48ae_2, local_t2p_l20578_1c8364c8dd_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l20578_1c8364c8dd_3.get()
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        local_t2p_l20579_902cb22d9e_6 = _roots.bind(_Cell(value_6))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l20579_902cb22d9e_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = "preventDefault"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_10, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l20580_9eec59c98d_14 = _roots.bind(_Cell(value_14))
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l20579_902cb22d9e_6.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l20580_9eec59c98d_14.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_18, value_21)
                        _roots.operands[-1].append(value_22)
                        local_t2p_l20581_3c99f954ac_22 = _roots.bind(_Cell(value_22))
                    value_24 = local_t2p_l20581_3c99f954ac_22.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l20579_902cb22d9e_6.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l20580_9eec59c98d_14.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = _Vector([], 0)
                            local_t2p_l20582_ebb6ff678e_33 = _roots.bind(_Cell(value_33))
                        finally:
                            _roots.heap.poll()
                        value_35 = _roots.keep(local_t2p_l20582_ebb6ff678e_33)
                        value_36 = _roots.keep(value_35)
                    value_37 = _Cell(value_36)
                    _roots.operands[-1].append(value_37)
                    value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_26, value_29, value_32, value_37)
                    _roots.operands[-1].append(value_38)
                    value_39 = _roots.keep(value_38)
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_d560dde7a4 = False
def fn_t2p_main_apps_desktop_src_welcome_window_d560dde7a4(state, local_t2p_l20636_27693e8077_0, local_t2p_l20637_a0d5125209_1, local_t2p_l20638_581b7cea7c_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_d560dde7a4"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_d560dde7a4, unit_8bbb157562b1, unit_a28d0c353178, unit_b874a295ff45, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_d560dde7a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_1 as unit_b874a295ff45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_d560dde7a4 = True
    with state._heap.frame(state, (local_t2p_l20636_27693e8077_0, local_t2p_l20637_a0d5125209_1, local_t2p_l20638_581b7cea7c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20637_a0d5125209_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20638_581b7cea7c_2.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("event_5038")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_14], 1))
                        local_t2p_l20639_f0abb6ca5d_15 = _roots.bind(_Cell(value_15))
                    value_17 = _roots.keep(local_t2p_l20639_f0abb6ca5d_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("assertSender")
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(True)
                _roots.operands[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_7, value_9, value_19, value_20, value_21)
                _roots.operands[-1].append(value_22)
            with _roots.heap.statement_context:
                value_23 = local_t2p_l20638_581b7cea7c_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20636_27693e8077_0.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20637_a0d5125209_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0, capture1):
                    def invoke(argument2):
                        return unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_54d0800acc(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        return value_29(value_31, value_33)
                    return _Function(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_54d0800acc, invoke, clone, state._function_code(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_54d0800acc), (state, capture0, capture1,))
                value_34 = _roots.keep(value_29(value_26, value_28))
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_8b5d82feee = False
def fn_t2p_main_apps_desktop_src_welcome_window_8b5d82feee(state, local_t2p_l20717_d0369a266b_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_8b5d82feee"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_8b5d82feee, unit_232313f05355, unit_27b754acc311, unit_41ac5c69043b, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6cc3b33a9887, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_8b5d82feee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src import welcome_api_25c3099369 as unit_27b754acc311
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_5 as unit_41ac5c69043b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_9 as unit_6cc3b33a9887
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_8b5d82feee = True
    with state._heap.frame(state, (local_t2p_l20717_d0369a266b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("ipcMain")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l20718_b4b92fb8d1_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l20718_b4b92fb8d1_3.get()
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
                        local_t2p_l20719_c3abfd2aa5_11 = _roots.bind(_Cell(value_11))
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l20718_b4b92fb8d1_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l20719_c3abfd2aa5_11.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_15, value_18)
                        _roots.operands[-1].append(value_19)
                        local_t2p_l20720_cc60702de5_19 = _roots.bind(_Cell(value_19))
                    value_21 = local_t2p_l20720_cc60702de5_19.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = local_t2p_l20718_b4b92fb8d1_3.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l20719_c3abfd2aa5_11.get()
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
                            value_36 = _Cell("cancel")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(2.0)
                            _roots.operands[-1].append(value_40)
                            value_41 = local_t2p_l20717_d0369a266b_0.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell("operations_2309")
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_42, value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l20717_d0369a266b_0.get()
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
                                    return unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_ca7bfb9a12(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                def clone():
                                    value_52 = capture0.get()
                                    value_53 = _Cell(value_52)
                                    value_54 = capture1.get()
                                    value_55 = _Cell(value_54)
                                    return value_51(value_53, value_55)
                                return _Function(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_ca7bfb9a12, invoke, clone, state._function_code(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_ca7bfb9a12), (state, capture0, capture1,))
                            value_56 = _roots.keep(value_51(value_45, value_50))
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_39, value_40, value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_38, value_59], 2))
                            local_t2p_l20721_b4f378dcfc_60 = _roots.bind(_Cell(value_60))
                        value_62 = _roots.keep(local_t2p_l20721_b4f378dcfc_60)
                        value_63 = _roots.keep(value_62)
                    value_64 = _Cell(value_63)
                    _roots.operands[-1].append(value_64)
                    value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_23, value_26, value_29, value_64)
                    _roots.operands[-1].append(value_65)
                    value_66 = _roots.keep(value_65)
            with _roots.heap.statement_context:
                value_67 = local_t2p_l20717_d0369a266b_0.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                def value_69():
                    def invoke(argument0):
                        return unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_b97309d6f8(state, _Cell(argument0))
                    def clone():
                        return value_69()
                    return _Function(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_b97309d6f8, invoke, clone, state._function_code(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_b97309d6f8), (state, ))
                value_70 = _roots.keep(value_69())
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_68, value_71)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_4a11ee3449 = False
def fn_t2p_main_apps_desktop_src_welcome_window_4a11ee3449(state, local_t2p_l20725_ac6107df6c_0, local_t2p_l20726_dc6d0cbe9a_1, local_t2p_l20727_70468641e2_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_4a11ee3449"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_4a11ee3449, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_4a11ee3449:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_4a11ee3449 = True
    with state._heap.frame(state, (local_t2p_l20725_ac6107df6c_0, local_t2p_l20726_dc6d0cbe9a_1, local_t2p_l20727_70468641e2_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20727_70468641e2_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20727_70468641e2_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_951675d30e = False
def fn_t2p_main_apps_desktop_src_welcome_window_951675d30e(state, local_t2p_l20809_dd7cfb4060_0, local_t2p_l20810_217a3a9028_1, local_t2p_l20811_b824493d6c_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_951675d30e"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_951675d30e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_951675d30e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_951675d30e = True
    with state._heap.frame(state, (local_t2p_l20809_dd7cfb4060_0, local_t2p_l20810_217a3a9028_1, local_t2p_l20811_b824493d6c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20811_b824493d6c_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20811_b824493d6c_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_844cb1fb78 = False
def fn_t2p_main_apps_desktop_src_welcome_window_844cb1fb78(state, local_t2p_l20846_e09c8f7189_0, local_t2p_l20847_701a40f28c_1, local_t2p_l20848_59c5a6437b_2, local_t2p_l20849_403dfeb652_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_844cb1fb78"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_844cb1fb78, unit_978244ecfe9e, unit_a28d0c353178, unit_b2bd8b789688
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_844cb1fb78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_844cb1fb78 = True
    with state._heap.frame(state, (local_t2p_l20846_e09c8f7189_0, local_t2p_l20847_701a40f28c_1, local_t2p_l20848_59c5a6437b_2, local_t2p_l20849_403dfeb652_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20848_59c5a6437b_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20849_403dfeb652_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l20850_471b39b5ef_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l20850_471b39b5ef_10.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell("@t2:async:4344:4349:parameterInput")
                            _roots.operands[-1].append(value_16)
                            value_17 = local_t2p_l20849_403dfeb652_3.get()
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
                            value_23 = local_t2p_l20850_471b39b5ef_10.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("@t2:async:4351:4365:parameterInput")
                            _roots.operands[-1].append(value_25)
                            value_26 = local_t2p_l20849_403dfeb652_3.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(1.0)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_27, value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_24, value_25, value_30)
                        with _roots.heap.statement_context:
                            value_32 = local_t2p_l20850_471b39b5ef_10.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("event_4344")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("event")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(True)
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_33, value_34, value_35, value_36)
                        with _roots.heap.statement_context:
                            value_38 = local_t2p_l20850_471b39b5ef_10.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell("value_4351")
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell("value")
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(True)
                            _roots.operands[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_39, value_40, value_41, value_42)
                        with _roots.heap.statement_context:
                            value_44 = local_t2p_l20850_471b39b5ef_10.get()
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l20846_e09c8f7189_0.get()
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = local_t2p_l20847_701a40f28c_1.get()
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            def value_50(capture0, capture1):
                                def invoke(argument2):
                                    return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_0fd4649fec(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_51 = capture0.get()
                                    value_52 = _Cell(value_51)
                                    value_53 = capture1.get()
                                    value_54 = _Cell(value_53)
                                    return value_50(value_52, value_54)
                                return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_0fd4649fec, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_0fd4649fec), (state, capture0, capture1,))
                            value_55 = _roots.keep(value_50(value_47, value_49))
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_45, value_56)
                            _roots.operands[-1].append(value_57)
                            raise _Return(value_57)
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20851_bb21759121_57 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_59 = local_t2p_l20850_471b39b5ef_10.get()
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _roots.operands[-1].append(value_60)
                                    value_61 = local_t2p_l20851_bb21759121_57.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_60, value_63)
                                with _roots.heap.statement_context:
                                    value_65 = local_t2p_l20850_471b39b5ef_10.get()
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_66)
                                    _roots.operands[-1].append(value_67)
                                    raise _Return(value_67)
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_6316c56793 = False
def fn_t2p_main_apps_desktop_src_welcome_window_6316c56793(state, local_t2p_l20870_ad0e7c74db_0, local_t2p_l20871_114c7557d0_1, local_t2p_l20872_663d4ab515_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_6316c56793"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_6316c56793, unit_86e89513907c, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_6316c56793:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_6316c56793 = True
    with state._heap.frame(state, (local_t2p_l20870_ad0e7c74db_0, local_t2p_l20871_114c7557d0_1, local_t2p_l20872_663d4ab515_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20871_114c7557d0_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20872_663d4ab515_2.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("event_4229")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_14], 1))
                        local_t2p_l20873_5dde2af6b8_15 = _roots.bind(_Cell(value_15))
                    value_17 = _roots.keep(local_t2p_l20873_5dde2af6b8_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("assertSender")
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(True)
                _roots.operands[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_7, value_9, value_19, value_20, value_21)
                _roots.operands[-1].append(value_22)
            with _roots.heap.statement_context:
                value_23 = local_t2p_l20872_663d4ab515_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20870_ad0e7c74db_0.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20871_114c7557d0_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0, capture1):
                    def invoke(argument2):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_ff31ba6f96(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        return value_29(value_31, value_33)
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_ff31ba6f96, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_ff31ba6f96), (state, capture0, capture1,))
                value_34 = _roots.keep(value_29(value_26, value_28))
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_99d2eca51f = False
def fn_t2p_main_apps_desktop_src_welcome_window_99d2eca51f(state, local_t2p_l20958_c242af1726_0, local_t2p_l20959_bcf4e3b06c_1, local_t2p_l20960_e962208e22_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_99d2eca51f"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_99d2eca51f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_99d2eca51f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_99d2eca51f = True
    with state._heap.frame(state, (local_t2p_l20958_c242af1726_0, local_t2p_l20959_bcf4e3b06c_1, local_t2p_l20960_e962208e22_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20960_e962208e22_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20960_e962208e22_2.get()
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_96c0376396 = False
def fn_t2p_main_apps_desktop_src_welcome_window_96c0376396(state):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_96c0376396"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_96c0376396, unit_86e89513907c, unit_8bbb157562b1
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_96c0376396:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_96c0376396 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_apps_desktop_src_welcome_window_ts:2268")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("openWelcomeWindow")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(2.0)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_70b97ae099(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_70b97ae099, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_70b97ae099), (state, ))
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
