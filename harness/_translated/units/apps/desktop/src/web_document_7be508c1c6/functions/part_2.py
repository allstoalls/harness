# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_7722ae6c4f = False
def fn_t2p_main_apps_desktop_src_web_document_t_7722ae6c4f(state, local_t2p_l22025_323cdc5c06_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_7722ae6c4f"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_7722ae6c4f, unit_0e7b2033a4cd, unit_51fda80c043a, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_7722ae6c4f:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_c as unit_0e7b2033a4cd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_7722ae6c4f = True
    with state._heap.frame(state, (local_t2p_l22025_323cdc5c06_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22025_323cdc5c06_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("Response")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_10)
                                local_t2p_l22026_d1864dd8f7_10 = _roots.bind(_Cell(value_10))
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l22026_d1864dd8f7_10.get()
                                _roots.operands[-1].append(value_12)
                                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell("status")
                                _roots.operands[-1].append(value_15)
                                value_16 = 404.0
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_16,))
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_14, value_15, value_18)
                            value_20 = local_t2p_l22026_d1864dd8f7_10.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                            _roots.operands[-1].append(value_21)
                            value_22 = _roots.keep(value_21)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_9, value_23], 2))
                        local_t2p_l22027_7574148a6c_24 = _roots.bind(_Cell(value_24))
                    value_26 = _roots.keep(local_t2p_l22027_7574148a6c_24)
                    value_27 = _roots.keep(value_26)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_30)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l22025_323cdc5c06_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                def value_34():
                    def invoke(argument0):
                        return unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_eee753aad4(state, _Cell(argument0))
                    def clone():
                        return value_34()
                    return _Function(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_eee753aad4, invoke, clone, state._function_code(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_eee753aad4), (state, ))
                value_35 = _roots.keep(value_34())
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_33, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2f9b560e66 = False
def fn_t2p_main_apps_desktop_src_web_document_t_2f9b560e66(state, local_t2p_l22046_d3de0634f8_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2f9b560e66"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2f9b560e66, unit_232313f05355, unit_5e91689f0f2f, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2f9b560e66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2f9b560e66 = True
    with state._heap.frame(state, (local_t2p_l22046_d3de0634f8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22046_d3de0634f8_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22046_d3de0634f8_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("target_1181")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l22047_4d82f97710_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l22047_4d82f97710_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "startsWith"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l22048_5e711993f3_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l22047_4d82f97710_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l22048_5e711993f3_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l22049_4501238418_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l22049_4501238418_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l22047_4d82f97710_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l22048_5e711993f3_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l22046_d3de0634f8_0.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("directory_1265")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("sep")
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_38, value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_43], 1))
                            local_t2p_l22050_11f0dcf205_44 = _roots.bind(_Cell(value_44))
                        value_46 = _roots.keep(local_t2p_l22050_11f0dcf205_44)
                        value_47 = _roots.keep(value_46)
                    value_48 = _Cell(value_47)
                    _roots.operands[-1].append(value_48)
                    value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = _roots.keep(value_49)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_51)
                value_53 = _roots.keep(not (value_52))
                value_54 = value_53
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_54,))
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_56)
            with _roots.heap.statement_context:
                value_58 = local_t2p_l22046_d3de0634f8_0.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                def value_60():
                    def invoke(argument0):
                        return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_9b6bb1ffb8(state, _Cell(argument0))
                    def clone():
                        return value_60()
                    return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_9b6bb1ffb8, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_9b6bb1ffb8), (state, ))
                value_61 = _roots.keep(value_60())
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_59, value_62)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_820c294c0b = False
def fn_t2p_main_apps_desktop_src_web_document_t_820c294c0b(state, local_t2p_l22052_35179ad625_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_820c294c0b"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_820c294c0b, unit_0016c83a1c07, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_edcfcb5b6843
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_820c294c0b:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_820c294c0b = True
    with state._heap.frame(state, (local_t2p_l22052_35179ad625_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22052_35179ad625_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("resolve")
                _roots.operands[-1].append(value_4)
                value_5 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l22052_35179ad625_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("root_881")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_10, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _roots.keep(_Vector([value_13], 1))
                        local_t2p_l22053_6370dd1d36_14 = _roots.bind(_Cell(value_14))
                    value_16 = _roots.keep(local_t2p_l22053_6370dd1d36_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("resolve")
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(True)
                _roots.operands[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_6, value_8, value_18, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l22052_35179ad625_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26():
                    def invoke(argument0):
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_41739f1d57(state, _Cell(argument0))
                    def clone():
                        return value_26()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_41739f1d57, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_41739f1d57), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_5b91cc07ef = False
def fn_t2p_main_apps_desktop_src_web_document_t_5b91cc07ef(state, local_t2p_l22084_c0ed6e290b_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_5b91cc07ef"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_5b91cc07ef, unit_5e91689f0f2f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_5b91cc07ef:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_5b91cc07ef = True
    with state._heap.frame(state, (local_t2p_l22084_c0ed6e290b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22084_c0ed6e290b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("root_881")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22084_c0ed6e290b_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22084_c0ed6e290b_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_25561f2249(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_25561f2249, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_25561f2249), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_eb4c181a6a = False
def fn_t2p_main_apps_desktop_src_web_document_t_eb4c181a6a(state, local_t2p_l22086_ccb874a686_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_eb4c181a6a"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_eb4c181a6a, unit_a28d0c353178, unit_cde0abf33f19
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_eb4c181a6a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_7 as unit_cde0abf33f19
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_eb4c181a6a = True
    with state._heap.frame(state, (local_t2p_l22086_ccb874a686_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22086_ccb874a686_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("request_863")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22086_ccb874a686_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22086_ccb874a686_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_11a70cd0ab(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_11a70cd0ab, invoke, clone, state._function_code(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_11a70cd0ab), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_4bf19a3082 = False
def fn_t2p_main_apps_desktop_src_web_document_t_4bf19a3082(state, local_t2p_l22101_99f0bc4b95_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_4bf19a3082"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_4bf19a3082, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_4bf19a3082:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_4bf19a3082 = True
    with state._heap.frame(state, (local_t2p_l22101_99f0bc4b95_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22101_99f0bc4b95_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22101_99f0bc4b95_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_43498e63b0 = False
def fn_t2p_main_apps_desktop_src_web_document_t_43498e63b0(state, local_t2p_l22107_4b19919316_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_43498e63b0"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_43498e63b0, unit_a28d0c353178, unit_c9f498e38315
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_43498e63b0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_0 as unit_c9f498e38315
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_43498e63b0 = True
    with state._heap.frame(state, (local_t2p_l22107_4b19919316_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22107_4b19919316_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22107_4b19919316_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_40855189c7(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_40855189c7, invoke, clone, state._function_code(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_40855189c7), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_3, value_7, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_1dd97e2280 = False
def fn_t2p_main_apps_desktop_src_web_document_t_1dd97e2280(state, local_t2p_l22127_8922d30287_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_1dd97e2280"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_1dd97e2280, unit_44c9e58930c8, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_1dd97e2280:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_5 as unit_44c9e58930c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_1dd97e2280 = True
    with state._heap.frame(state, (local_t2p_l22127_8922d30287_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22127_8922d30287_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22127_8922d30287_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:2136:2147:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22127_8922d30287_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_ffc439b48d(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_ffc439b48d, invoke, clone, state._function_code(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_ffc439b48d), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_a0a624e842 = False
def fn_t2p_main_apps_desktop_src_web_document_t_a0a624e842(state, local_t2p_l22164_086ff217f8_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_a0a624e842"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_a0a624e842, unit_5168c8e763fe, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_a0a624e842:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_8 as unit_5168c8e763fe
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_a0a624e842 = True
    with state._heap.frame(state, (local_t2p_l22164_086ff217f8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22164_086ff217f8_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("cookies_3188")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22164_086ff217f8_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22164_086ff217f8_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_1c952745c1(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_1c952745c1, invoke, clone, state._function_code(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_1c952745c1), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_785b4838be = False
def fn_t2p_main_apps_desktop_src_web_document_t_785b4838be(state, local_t2p_l22227_81b8af4148_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_785b4838be"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_785b4838be, unit_5782a712917a, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_785b4838be:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_785b4838be = True
    with state._heap.frame(state, (local_t2p_l22227_81b8af4148_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l22227_81b8af4148_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("target_4933")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l22228_25d24489e0_5 = _roots.bind(_Cell(value_5))
                    try:
                        value_7 = "pathname"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_7,))
                        local_t2p_l22229_9667308556_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_10 = local_t2p_l22227_81b8af4148_0.get()
                            _roots.operands[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell("source_4752")
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell("pathname")
                            _roots.operands[-1].append(value_15)
                            value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                            _roots.operands[-1].append(value_16)
                            local_t2p_l22230_3f9a898b54_16 = _roots.bind(_Cell(value_16))
                        with _roots.heap.statement_context:
                            value_18 = local_t2p_l22228_25d24489e0_5.get()
                            _roots.operands[-1].append(value_18)
                            value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = local_t2p_l22229_9667308556_8.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l22230_3f9a898b54_16.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(True)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_20, value_23, value_26, value_27)
                        value_29 = local_t2p_l22230_3f9a898b54_16.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[-1].append(value_30)
                        value_31 = _roots.keep(value_30)
                    value_32 = _roots.keep(value_31)
            with _roots.heap.statement_context:
                value_33 = local_t2p_l22227_81b8af4148_0.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                def value_35():
                    def invoke(argument0):
                        return unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_7c1447eabd(state, _Cell(argument0))
                    def clone():
                        return value_35()
                    return _Function(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_7c1447eabd, invoke, clone, state._function_code(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_7c1447eabd), (state, ))
                value_36 = _roots.keep(value_35())
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_34, value_37)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_640e0ebec6 = False
def fn_t2p_main_apps_desktop_src_web_document_t_640e0ebec6(state, local_t2p_l22231_b3286d0b03_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_640e0ebec6"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_640e0ebec6, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_640e0ebec6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_640e0ebec6 = True
    with state._heap.frame(state, (local_t2p_l22231_b3286d0b03_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22231_b3286d0b03_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("target_4933")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22231_b3286d0b03_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22231_b3286d0b03_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_web_document_t_785b4838be(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_web_document_t_785b4838be, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_web_document_t_785b4838be), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_b4c6a10cc4 = False
def fn_t2p_main_apps_desktop_src_web_document_t_b4c6a10cc4(state, local_t2p_l22242_2e339625fa_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_b4c6a10cc4"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_b4c6a10cc4, unit_232313f05355, unit_44c9e58930c8, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_b4c6a10cc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_5 as unit_44c9e58930c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_b4c6a10cc4 = True
    with state._heap.frame(state, (local_t2p_l22242_2e339625fa_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22242_2e339625fa_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22242_2e339625fa_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("request_4675")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("headers")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        local_t2p_l22243_20e2b0c6e1_10 = _roots.bind(_Cell(value_10))
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l22243_20e2b0c6e1_10.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = "get"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_14, value_17)
                        _roots.operands[-1].append(value_18)
                        local_t2p_l22244_f5f71a982b_18 = _roots.bind(_Cell(value_18))
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l22243_20e2b0c6e1_10.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l22244_f5f71a982b_18.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_22, value_25)
                        _roots.operands[-1].append(value_26)
                        local_t2p_l22245_808af7551c_26 = _roots.bind(_Cell(value_26))
                    value_28 = local_t2p_l22245_808af7551c_26.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l22243_20e2b0c6e1_10.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = local_t2p_l22244_f5f71a982b_18.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _roots.operands[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = "origin"
                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_37,))
                            value_39 = _Cell(value_38)
                            value_40 = _Vector([value_39], 1)
                            local_t2p_l22246_108265f4a1_40 = _roots.bind(_Cell(value_40))
                        finally:
                            _roots.heap.poll()
                        value_42 = _roots.keep(local_t2p_l22246_108265f4a1_40)
                        value_43 = _roots.keep(value_42)
                    value_44 = _Cell(value_43)
                    _roots.operands[-1].append(value_44)
                    value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_30, value_33, value_36, value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = _roots.keep(value_45)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_47)
            with _roots.heap.statement_context:
                value_49 = local_t2p_l22242_2e339625fa_0.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                def value_51():
                    def invoke(argument0):
                        return unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_794e0cb667(state, _Cell(argument0))
                    def clone():
                        return value_51()
                    return _Function(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_794e0cb667, invoke, clone, state._function_code(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_794e0cb667), (state, ))
                value_52 = _roots.keep(value_51())
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_50, value_53)
            return None
        except _Return as returned:
            return returned.value
