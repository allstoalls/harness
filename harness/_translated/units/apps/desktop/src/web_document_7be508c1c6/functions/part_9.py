# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_f98216ce6d = False
def fn_t2p_main_apps_desktop_src_web_document_t_f98216ce6d(state, local_t2p_l22028_51fc709c38_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_f98216ce6d"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_f98216ce6d, unit_978244ecfe9e, unit_a28d0c353178, unit_c20380890349, unit_dab6a25f0a7d
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_f98216ce6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_4 as unit_c20380890349
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_2 as unit_dab6a25f0a7d
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_f98216ce6d = True
    with state._heap.frame(state, (local_t2p_l22028_51fc709c38_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22028_51fc709c38_0.get()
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
                        value_7 = local_t2p_l22028_51fc709c38_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_7722ae6c4f(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_7722ae6c4f, invoke, clone, state._function_code(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_7722ae6c4f), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l22028_51fc709c38_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_c2cb4c68dc(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_c2cb4c68dc, invoke, clone, state._function_code(unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_c2cb4c68dc), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_6d4c1d0f9d = False
def fn_t2p_main_apps_desktop_src_web_document_t_6d4c1d0f9d(state, local_t2p_l22217_e568026870_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_6d4c1d0f9d"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_6d4c1d0f9d, unit_0016c83a1c07, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_6d4c1d0f9d:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_6d4c1d0f9d = True
    with state._heap.frame(state, (local_t2p_l22217_e568026870_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22217_e568026870_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    try:
                        value_4 = "host"
                        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4,))
                        value_6 = _Cell(value_5)
                        value_7 = "origin"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_7,))
                        value_9 = _Cell(value_8)
                        value_10 = "cookie"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        value_12 = _Cell(value_11)
                        value_13 = "sec-fetch-site"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        value_15 = _Cell(value_14)
                        value_16 = _Vector([value_6, value_9, value_12, value_15], 4)
                        local_t2p_l22218_864870bed5_16 = _roots.bind(_Cell(value_16))
                    finally:
                        _roots.heap.poll()
                    value_18 = _roots.keep(local_t2p_l22218_864870bed5_16)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l22217_e568026870_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26():
                    def invoke(argument0):
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_3cdb7e901b(state, _Cell(argument0))
                    def clone():
                        return value_26()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_3cdb7e901b, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_3cdb7e901b), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_e4840f500e = False
def fn_t2p_main_apps_desktop_src_web_document_t_e4840f500e(state, local_t2p_l22234_971d973813_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_e4840f500e"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_e4840f500e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_e4840f500e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_e4840f500e = True
    with state._heap.frame(state, (local_t2p_l22234_971d973813_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22234_971d973813_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22234_971d973813_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_d17d9e6058 = False
def fn_t2p_main_apps_desktop_src_web_document_t_d17d9e6058(state, local_t2p_l22252_9f58136f1f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_d17d9e6058"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_d17d9e6058, unit_3752c4612e87, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_d17d9e6058:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_b as unit_3752c4612e87
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_d17d9e6058 = True
    with state._heap.frame(state, (local_t2p_l22252_9f58136f1f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22252_9f58136f1f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22252_9f58136f1f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:4707:4721:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22252_9f58136f1f_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_aca246332b(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_aca246332b, invoke, clone, state._function_code(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_aca246332b), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value
