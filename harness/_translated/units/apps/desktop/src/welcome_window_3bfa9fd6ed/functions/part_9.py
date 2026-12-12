# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_2a320c7e50 = False
def fn_t2p_main_apps_desktop_src_welcome_window_2a320c7e50(state, local_t2p_l20524_9a6dd936e5_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_2a320c7e50"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_2a320c7e50, unit_232313f05355, unit_803c31a50557, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_2a320c7e50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_3 as unit_803c31a50557
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_2a320c7e50 = True
    with state._heap.frame(state, (local_t2p_l20524_9a6dd936e5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_2 = local_t2p_l20524_9a6dd936e5_0.get()
                                _roots.operands[-1].append(value_2)
                                value_3 = _Cell(value_2)
                                _roots.operands[-1].append(value_3)
                                value_4 = _Cell("operations_2309")
                                _roots.operands[-1].append(value_4)
                                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                                _roots.operands[-1].append(value_5)
                                local_t2p_l20525_206728f16c_5 = _roots.bind(_Cell(value_5))
                            with _roots.heap.statement_context:
                                value_7 = local_t2p_l20525_206728f16c_5.get()
                                _roots.operands[-1].append(value_7)
                                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                                _roots.operands[-1].append(value_8)
                                value_9 = _Cell(value_8)
                                _roots.operands[-1].append(value_9)
                                value_10 = "analytics"
                                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                                _roots.operands[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _roots.operands[-1].append(value_12)
                                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                                _roots.operands[-1].append(value_13)
                                local_t2p_l20526_fa1d7a0415_13 = _roots.bind(_Cell(value_13))
                            with _roots.heap.statement_context:
                                value_15 = local_t2p_l20525_206728f16c_5.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l20526_fa1d7a0415_13.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                                _roots.operands[-1].append(value_21)
                                local_t2p_l20527_b8e2b7ec78_21 = _roots.bind(_Cell(value_21))
                            value_23 = local_t2p_l20527_b8e2b7ec78_21.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _storage._read_tag_37f69ecb266d05(value_23, _roots.operands[-1])
                            value_25 = value_24 == 0
                            value_26 = value_25
                            if not value_25:
                                value_27 = local_t2p_l20527_b8e2b7ec78_21.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                                value_29 = value_28 == 1
                                value_26 = value_29
                            if value_26:
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_31)
                                value_30 = value_31
                            else:
                                value_32 = local_t2p_l20527_b8e2b7ec78_21.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = local_t2p_l20525_206728f16c_5.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                _roots.operands[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = local_t2p_l20526_fa1d7a0415_13.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_41 = "auth_page_view"
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_41,))
                                        _roots.operands[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _roots.operands[-1].append(value_43)
                                        def value_44():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                    _roots.operands[-1].append(value_45)
                                                    local_t2p_l20528_f59271476d_45 = _roots.bind(_Cell(value_45))
                                                value_47 = local_t2p_l20528_f59271476d_45.get()
                                                _roots.operands[-1].append(value_47)
                                                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                                _roots.operands[-1].append(value_48)
                                                value_49 = _roots.keep(value_48)
                                            return value_49
                                        value_50 = _roots.keep(value_44())
                                        value_51 = _Cell(value_50)
                                        _roots.operands[-1].append(value_51)
                                        value_52 = _roots.keep(_Vector([value_43, value_51], 2))
                                        local_t2p_l20529_eb30092621_52 = _roots.bind(_Cell(value_52))
                                    value_54 = _roots.keep(local_t2p_l20529_eb30092621_52)
                                    value_55 = _roots.keep(value_54)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_34, value_37, value_40, value_56)
                                _roots.operands[-1].append(value_57)
                                value_30 = value_57
                            value_58 = _roots.keep(value_30)
                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_59)
                    value_60 = _roots.keep(value_59)
            with _roots.heap.statement_context:
                value_61 = local_t2p_l20524_9a6dd936e5_0.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                def value_63():
                    def invoke(argument0):
                        return unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5(state, _Cell(argument0))
                    def clone():
                        return value_63()
                    return _Function(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5, invoke, clone, state._function_code(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5), (state, ))
                value_64 = _roots.keep(value_63())
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_62, value_65)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_3af3e449cd = False
def fn_t2p_main_apps_desktop_src_welcome_window_3af3e449cd(state, local_t2p_l20616_be667e4131_0, local_t2p_l20617_a05a2bde6b_1, local_t2p_l20618_a46fb4520e_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_3af3e449cd"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_3af3e449cd, unit_0df8c66bf139, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_3af3e449cd:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_4 as unit_0df8c66bf139
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_3af3e449cd = True
    with state._heap.frame(state, (local_t2p_l20616_be667e4131_0, local_t2p_l20617_a05a2bde6b_1, local_t2p_l20618_a46fb4520e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20618_a46fb4520e_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l20616_be667e4131_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l20619_09d76be2a7_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20619_09d76be2a7_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "copySignInLink"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l20620_a9eec53b76_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20619_09d76be2a7_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l20620_a9eec53b76_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l20621_44553cb44c_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l20621_44553cb44c_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l20619_09d76be2a7_8.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l20620_a9eec53b76_16.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_35 = local_t2p_l20618_a46fb4520e_2.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell("id_5045")
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_36, value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _roots.keep(_Vector([value_39], 1))
                            local_t2p_l20622_101dc51cc2_40 = _roots.bind(_Cell(value_40))
                        value_42 = _roots.keep(local_t2p_l20622_101dc51cc2_40)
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
                value_49 = local_t2p_l20618_a46fb4520e_2.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l20616_be667e4131_0.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l20617_a05a2bde6b_1.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                def value_55(capture0, capture1):
                    def invoke(argument2):
                        return unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_ca8d136422(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        return value_55(value_57, value_59)
                    return _Function(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_ca8d136422, invoke, clone, state._function_code(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_ca8d136422), (state, capture0, capture1,))
                value_60 = _roots.keep(value_55(value_52, value_54))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_50, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_b97309d6f8 = False
def fn_t2p_main_apps_desktop_src_welcome_window_b97309d6f8(state, local_t2p_l20661_bfe9a44986_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_b97309d6f8"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_b97309d6f8, unit_0df8c66bf139, unit_22bad05d0f60, unit_232313f05355, unit_27b754acc311, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_b97309d6f8:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_4 as unit_0df8c66bf139
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_8 as unit_22bad05d0f60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src import welcome_api_25c3099369 as unit_27b754acc311
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_b97309d6f8 = True
    with state._heap.frame(state, (local_t2p_l20661_bfe9a44986_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("ipcMain")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l20662_fa55d573c7_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l20662_fa55d573c7_3.get()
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
                        local_t2p_l20663_8bdf194876_11 = _roots.bind(_Cell(value_11))
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l20662_fa55d573c7_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l20663_8bdf194876_11.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_15, value_18)
                        _roots.operands[-1].append(value_19)
                        local_t2p_l20664_1fb2521044_19 = _roots.bind(_Cell(value_19))
                    value_21 = local_t2p_l20664_1fb2521044_19.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = local_t2p_l20662_fa55d573c7_3.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l20663_8bdf194876_11.get()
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
                            value_36 = _Cell("copyLink")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(2.0)
                            _roots.operands[-1].append(value_40)
                            value_41 = local_t2p_l20661_bfe9a44986_0.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell("operations_2309")
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_42, value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l20661_bfe9a44986_0.get()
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
                                    return unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_76626fb41f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                def clone():
                                    value_52 = capture0.get()
                                    value_53 = _Cell(value_52)
                                    value_54 = capture1.get()
                                    value_55 = _Cell(value_54)
                                    return value_51(value_53, value_55)
                                return _Function(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_76626fb41f, invoke, clone, state._function_code(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_76626fb41f), (state, capture0, capture1,))
                            value_56 = _roots.keep(value_51(value_45, value_50))
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_39, value_40, value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _roots.operands[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_38, value_59], 2))
                            local_t2p_l20665_455039419c_60 = _roots.bind(_Cell(value_60))
                        value_62 = _roots.keep(local_t2p_l20665_455039419c_60)
                        value_63 = _roots.keep(value_62)
                    value_64 = _Cell(value_63)
                    _roots.operands[-1].append(value_64)
                    value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_23, value_26, value_29, value_64)
                    _roots.operands[-1].append(value_65)
                    value_66 = _roots.keep(value_65)
            with _roots.heap.statement_context:
                value_67 = local_t2p_l20661_bfe9a44986_0.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                def value_69():
                    def invoke(argument0):
                        return unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_7ea69c7d06(state, _Cell(argument0))
                    def clone():
                        return value_69()
                    return _Function(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_7ea69c7d06, invoke, clone, state._function_code(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_7ea69c7d06), (state, ))
                value_70 = _roots.keep(value_69())
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_68, value_71)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_f9c1e999fd = False
def fn_t2p_main_apps_desktop_src_welcome_window_f9c1e999fd(state, local_t2p_l20666_fc8c227386_0, local_t2p_l20667_b5f3cb91ab_1, local_t2p_l20668_691bcaadb0_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_f9c1e999fd"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_f9c1e999fd, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_f9c1e999fd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_f9c1e999fd = True
    with state._heap.frame(state, (local_t2p_l20666_fc8c227386_0, local_t2p_l20667_b5f3cb91ab_1, local_t2p_l20668_691bcaadb0_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20668_691bcaadb0_2.get()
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_a5f4a036fc = False
def fn_t2p_main_apps_desktop_src_welcome_window_a5f4a036fc(state, local_t2p_l20742_a66cdbc6f3_0, local_t2p_l20743_920df34106_1, local_t2p_l20744_9cf2f0e5b1_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_a5f4a036fc"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_a5f4a036fc, unit_14f30558c94e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_a5f4a036fc:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_6 as unit_14f30558c94e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_a5f4a036fc = True
    with state._heap.frame(state, (local_t2p_l20742_a66cdbc6f3_0, local_t2p_l20743_920df34106_1, local_t2p_l20744_9cf2f0e5b1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20744_9cf2f0e5b1_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("event_4684")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20744_9cf2f0e5b1_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20744_9cf2f0e5b1_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20742_a66cdbc6f3_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20743_920df34106_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_6cbce79b5f(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_6cbce79b5f, invoke, clone, state._function_code(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_6cbce79b5f), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_4b0a3f868c = False
def fn_t2p_main_apps_desktop_src_welcome_window_4b0a3f868c(state, local_t2p_l20819_eff9b49c5b_0, local_t2p_l20820_7cca3ddcd8_1, local_t2p_l20821_d1086be978_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_4b0a3f868c"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_4b0a3f868c, unit_232313f05355, unit_7b3fe7ddb961, unit_851cbb19034b, unit_978244ecfe9e, unit_a28d0c353178, unit_a904260255fe, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_4b0a3f868c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_b as unit_a904260255fe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_4b0a3f868c = True
    with state._heap.frame(state, (local_t2p_l20819_eff9b49c5b_0, local_t2p_l20820_7cca3ddcd8_1, local_t2p_l20821_d1086be978_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20821_d1086be978_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l20821_d1086be978_2.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("value_4351")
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
                        local_t2p_l20822_a323e2b6a5_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l20822_a323e2b6a5_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_25)
                    if value_26:
                        value_28 = local_t2p_l20822_a323e2b6a5_21.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_27 = value_29
                    else:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_30 = _Cell("/^[\\x21-\\x7e]+$/")
                                _roots.operands[-1].append(value_30)
                                value_31 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb(state, value_30)
                                _roots.operands[-1].append(value_31)
                                local_t2p_l20823_1f0295178b_31 = _roots.bind(_Cell(value_31))
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l20823_1f0295178b_31.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = "test"
                                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_36,))
                                _roots.operands[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_35, value_38)
                                _roots.operands[-1].append(value_39)
                                local_t2p_l20824_29a01bdbfe_39 = _roots.bind(_Cell(value_39))
                            with _roots.heap.statement_context:
                                value_41 = local_t2p_l20823_1f0295178b_31.get()
                                _roots.operands[-1].append(value_41)
                                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _roots.operands[-1].append(value_43)
                                value_44 = local_t2p_l20824_29a01bdbfe_39.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_43, value_46)
                                _roots.operands[-1].append(value_47)
                                local_t2p_l20825_d14846d6c6_47 = _roots.bind(_Cell(value_47))
                            value_49 = local_t2p_l20825_d14846d6c6_47.get()
                            _roots.operands[-1].append(value_49)
                            value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                            _roots.operands[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _roots.operands[-1].append(value_51)
                            value_52 = local_t2p_l20823_1f0295178b_31.get()
                            _roots.operands[-1].append(value_52)
                            value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = local_t2p_l20824_29a01bdbfe_39.get()
                            _roots.operands[-1].append(value_55)
                            value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                            _roots.operands[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_58 = local_t2p_l20821_d1086be978_2.get()
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _Cell("value_4351")
                                    _roots.operands[-1].append(value_60)
                                    value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_59, value_60)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _roots.keep(_Vector([value_62], 1))
                                    local_t2p_l20826_2a66749fe2_63 = _roots.bind(_Cell(value_63))
                                value_65 = _roots.keep(local_t2p_l20826_2a66749fe2_63)
                                value_66 = _roots.keep(value_65)
                            value_67 = _Cell(value_66)
                            _roots.operands[-1].append(value_67)
                            value_68 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_51, value_54, value_57, value_67)
                            _roots.operands[-1].append(value_68)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_70)
                        value_72 = _roots.keep(not (value_71))
                        value_73 = value_72
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_73,))
                        _roots.operands[-1].append(value_74)
                        value_27 = value_74
                    value_75 = _roots.keep(value_27)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_76)
            with _roots.heap.statement_context:
                value_78 = local_t2p_l20821_d1086be978_2.get()
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = local_t2p_l20819_eff9b49c5b_0.get()
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = local_t2p_l20820_7cca3ddcd8_1.get()
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                def value_84(capture0, capture1):
                    def invoke(argument2):
                        return unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_05329f3951(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_85 = capture0.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture1.get()
                        value_88 = _Cell(value_87)
                        return value_84(value_86, value_88)
                    return _Function(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_05329f3951, invoke, clone, state._function_code(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_05329f3951), (state, capture0, capture1,))
                value_89 = _roots.keep(value_84(value_81, value_83))
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_79, value_90)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_609ab8c7e5 = False
def fn_t2p_main_apps_desktop_src_welcome_window_609ab8c7e5(state, local_t2p_l21045_ed499f8286_0, local_t2p_l21046_bce5ddad54_1, local_t2p_l21047_78a9cf336f_2, local_t2p_l21048_2af4bc2702_3, local_t2p_l21049_d271ba4363_4, local_t2p_l21050_b489b60df4_5):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_609ab8c7e5"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_609ab8c7e5, unit_86e89513907c, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_609ab8c7e5:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_609ab8c7e5 = True
    with state._heap.frame(state, (local_t2p_l21045_ed499f8286_0, local_t2p_l21046_bce5ddad54_1, local_t2p_l21047_78a9cf336f_2, local_t2p_l21048_2af4bc2702_3, local_t2p_l21049_d271ba4363_4, local_t2p_l21050_b489b60df4_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l21045_ed499f8286_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21046_bce5ddad54_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21050_b489b60df4_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21047_78a9cf336f_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l21048_2af4bc2702_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l21050_b489b60df4_5.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_82872e198d(state, value_8, value_10, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_9ae0632700 = False
def fn_t2p_main_apps_desktop_src_welcome_window_9ae0632700(state, local_t2p_l21052_4539ef168e_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_9ae0632700"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_9ae0632700, unit_86e89513907c, unit_a28d0c353178, unit_ca9fd11e9478, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_9ae0632700:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_9ae0632700 = True
    with state._heap.frame(state, (local_t2p_l21052_4539ef168e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_2 = local_t2p_l21052_4539ef168e_0.get()
                            _roots.operands[-1].append(value_2)
                            value_3 = _Cell(value_2)
                            _roots.operands[-1].append(value_3)
                            value_4 = _Cell("disposeHandlers_2531")
                            _roots.operands[-1].append(value_4)
                            value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                            _roots.operands[-1].append(value_5)
                            local_t2p_l21053_a8820ca8c6_5 = _roots.bind(_Cell(value_5))
                        with _roots.heap.statement_context:
                            value_7 = state.global_t2p_main_apps_desktop_src_welcome_window_9b4b2dcc0b.get()
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _roots.operands[-1].append(value_8)
                            value_9 = local_t2p_l21053_a8820ca8c6_5.get()
                            _roots.operands[-1].append(value_9)
                            value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                            _roots.operands[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell(False)
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_6230____2a6a03a496(state, value_8, value_11, value_12)
                        value_14 = local_t2p_l21053_a8820ca8c6_5.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _roots.keep(value_15)
                    value_17 = _roots.keep(value_16)
            with _roots.heap.statement_context:
                value_18 = local_t2p_l21052_4539ef168e_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                def value_20():
                    def invoke(argument0):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_d5484abed6(state, _Cell(argument0))
                    def clone():
                        return value_20()
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_d5484abed6, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_d5484abed6), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_22)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_2a3fcc93fa = False
def fn_t2p_main_apps_desktop_src_welcome_window_2a3fcc93fa(state, local_t2p_l21090_e133a2021d_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_2a3fcc93fa"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_2a3fcc93fa, unit_22bad05d0f60, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_b874a295ff45, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_2a3fcc93fa:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_8 as unit_22bad05d0f60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_1 as unit_b874a295ff45
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_2a3fcc93fa = True
    with state._heap.frame(state, (local_t2p_l21090_e133a2021d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21090_e133a2021d_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("t2p_main_apps_desktop_src_welcome_window_ts:723")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("welcomeWindowOptions")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(2.0)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_1043b8fa15(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_10()
                    return _Function(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_1043b8fa15, invoke, clone, state._function_code(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_1043b8fa15), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4, value_5, value_6, value_7, value_8, value_9, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_17 = _Cell("process")
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(True)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_17, value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell("platform")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_20, value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = local_t2p_l21090_e133a2021d_0.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell("locale_2286")
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_25, value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = _roots.keep(_Vector([value_23, value_28], 2))
                        local_t2p_l21091_4dbbfbd1d4_29 = _roots.bind(_Cell(value_29))
                    value_31 = _roots.keep(local_t2p_l21091_4dbbfbd1d4_29)
                    value_32 = _roots.keep(value_31)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("welcomeWindowOptions")
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(True)
                _roots.operands[-1].append(value_35)
                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_14, value_16, value_33, value_34, value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_37)
            with _roots.heap.statement_context:
                value_39 = local_t2p_l21090_e133a2021d_0.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                def value_41():
                    def invoke(argument0):
                        return unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_96288bc30f(state, _Cell(argument0))
                    def clone():
                        return value_41()
                    return _Function(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_96288bc30f, invoke, clone, state._function_code(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_96288bc30f), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_40, value_43)
            return None
        except _Return as returned:
            return returned.value
