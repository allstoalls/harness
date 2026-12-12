# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_6c61b48af9 = False
def fn_t2p_main_apps_desktop_src_web_document_t_6c61b48af9(state, local_t2p_l22029_01ed401995_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_6c61b48af9"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_6c61b48af9, unit_5920d7f6a35c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_6c61b48af9:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_9 as unit_5920d7f6a35c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_6c61b48af9 = True
    with state._heap.frame(state, (local_t2p_l22029_01ed401995_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22029_01ed401995_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22029_01ed401995_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("error_1443")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("code")
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = "ENOENT"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l22029_01ed401995_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                def value_22():
                    def invoke(argument0):
                        return unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_f98216ce6d(state, _Cell(argument0))
                    def clone():
                        return value_22()
                    return _Function(unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_f98216ce6d, invoke, clone, state._function_code(unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_f98216ce6d), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_21, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_26c40ce779 = False
def fn_t2p_main_apps_desktop_src_web_document_t_26c40ce779(state, local_t2p_l22035_0ce3ff8a4b_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_26c40ce779"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_26c40ce779, unit_0016c83a1c07, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_26c40ce779:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_26c40ce779 = True
    with state._heap.frame(state, (local_t2p_l22035_0ce3ff8a4b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22035_0ce3ff8a4b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22035_0ce3ff8a4b_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_bf20463565(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_bf20463565, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_bf20463565), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_3, value_7, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_4fe7a659d9 = False
def fn_t2p_main_apps_desktop_src_web_document_t_4fe7a659d9(state, local_t2p_l22055_778339eb72_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_4fe7a659d9"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_4fe7a659d9, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_cde0abf33f19, unit_d79bc5f7d0bd, unit_edcfcb5b6843
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_4fe7a659d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_7 as unit_cde0abf33f19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_4fe7a659d9 = True
    with state._heap.frame(state, (local_t2p_l22055_778339eb72_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22055_778339eb72_0.get()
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
                        value_9 = local_t2p_l22055_778339eb72_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("root_881")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_10, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = "."
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_14,))
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l22055_778339eb72_0.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell("pathname_1049")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_18, value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = "/"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_22,))
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_21, value_24)
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_26,))
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_28)
                        if value_29:
                            value_31 = "/index.html"
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_31,))
                            _roots.operands[-1].append(value_32)
                            value_30 = value_32
                        else:
                            value_33 = local_t2p_l22055_778339eb72_0.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("pathname_1049")
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_30 = value_36
                        value_37 = _Cell(value_30)
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_16, value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _roots.keep(_Vector([value_13, value_39], 2))
                        local_t2p_l22056_d65c974888_40 = _roots.bind(_Cell(value_40))
                    value_42 = _roots.keep(local_t2p_l22056_d65c974888_40)
                    value_43 = _roots.keep(value_42)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("resolve")
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(True)
                _roots.operands[-1].append(value_46)
                value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_6, value_8, value_44, value_45, value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_48)
            with _roots.heap.statement_context:
                value_50 = local_t2p_l22055_778339eb72_0.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                def value_52():
                    def invoke(argument0):
                        return unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_b87c4e28db(state, _Cell(argument0))
                    def clone():
                        return value_52()
                    return _Function(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_b87c4e28db, invoke, clone, state._function_code(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_b87c4e28db), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_51, value_54)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_08ab60e165 = False
def fn_t2p_main_apps_desktop_src_web_document_t_08ab60e165(state, local_t2p_l22076_209abe85a8_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_08ab60e165"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_08ab60e165, unit_5782a712917a, unit_7124c91980c3, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_08ab60e165:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_d as unit_7124c91980c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_08ab60e165 = True
    with state._heap.frame(state, (local_t2p_l22076_209abe85a8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22076_209abe85a8_0.get()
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
                        value_7 = local_t2p_l22076_209abe85a8_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_cccf108b91(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_cccf108b91, invoke, clone, state._function_code(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_cccf108b91), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l22076_209abe85a8_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_7ae88c19f7(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_7ae88c19f7, invoke, clone, state._function_code(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_7ae88c19f7), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_40855189c7 = False
def fn_t2p_main_apps_desktop_src_web_document_t_40855189c7(state, local_t2p_l22105_3b3aba384d_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_40855189c7"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_40855189c7, unit_3752c4612e87, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_40855189c7:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_b as unit_3752c4612e87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_40855189c7 = True
    with state._heap.frame(state, (local_t2p_l22105_3b3aba384d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22105_3b3aba384d_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22105_3b3aba384d_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("response_2176")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("status")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = 303.0
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_11, value_14)
                        value_16 = _roots.keep(not (value_15))
                        value_17 = value_16
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_17,))
                        _roots.operands[-1].append(value_18)
                        local_t2p_l22106_aa60f30468_18 = _roots.bind(_Cell(value_18))
                    value_20 = local_t2p_l22106_aa60f30468_18.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_22)
                    if value_23:
                        value_25 = local_t2p_l22106_aa60f30468_18.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_24 = value_26
                    else:
                        value_27 = local_t2p_l22105_3b3aba384d_0.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell("cookie_2236")
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_28, value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_31, value_33)
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_35,))
                        _roots.operands[-1].append(value_36)
                        value_24 = value_36
                    value_37 = _roots.keep(value_24)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_38)
            with _roots.heap.statement_context:
                value_40 = local_t2p_l22105_3b3aba384d_0.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                def value_42():
                    def invoke(argument0):
                        return unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_7cbf6d7b08(state, _Cell(argument0))
                    def clone():
                        return value_42()
                    return _Function(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_7cbf6d7b08, invoke, clone, state._function_code(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_7cbf6d7b08), (state, ))
                value_43 = _roots.keep(value_42())
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_41, value_44)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_e59b1cc7d0 = False
def fn_t2p_main_apps_desktop_src_web_document_t_e59b1cc7d0(state, local_t2p_l22121_ed65726936_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_e59b1cc7d0"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_e59b1cc7d0, unit_a28d0c353178, unit_cde0abf33f19
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_e59b1cc7d0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_7 as unit_cde0abf33f19
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_e59b1cc7d0 = True
    with state._heap.frame(state, (local_t2p_l22121_ed65726936_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22121_ed65726936_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22121_ed65726936_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_03e901d45c(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_03e901d45c, invoke, clone, state._function_code(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_03e901d45c), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_3, value_7, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_295e74004d = False
def fn_t2p_main_apps_desktop_src_web_document_t_295e74004d(state, local_t2p_l22143_c0a5d2bc76_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_295e74004d"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_295e74004d, unit_232313f05355, unit_a28d0c353178, unit_c20380890349, unit_eb829ee37b31
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_295e74004d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_4 as unit_c20380890349
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_295e74004d = True
    with state._heap.frame(state, (local_t2p_l22143_c0a5d2bc76_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22143_c0a5d2bc76_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l22144_18cb42725a_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22143_c0a5d2bc76_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("@t2:async:3294:3302:excludedKeys")
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l22144_18cb42725a_6.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_7329____da8f6ae3ee(state, value_9, value_10, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l22143_c0a5d2bc76_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l22143_c0a5d2bc76_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("@t2:async:3294:3302:objectPattern")
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l22144_18cb42725a_6.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_21, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_16, value_26)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l22143_c0a5d2bc76_0.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                def value_30():
                    def invoke(argument0):
                        return unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_15a6187409(state, _Cell(argument0))
                    def clone():
                        return value_30()
                    return _Function(unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_15a6187409, invoke, clone, state._function_code(unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_15a6187409), (state, ))
                value_31 = _roots.keep(value_30())
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_29, value_32)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_8747aad6c2 = False
def fn_t2p_main_apps_desktop_src_web_document_t_8747aad6c2(state, local_t2p_l22248_213dc29772_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_8747aad6c2"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_8747aad6c2, unit_5782a712917a, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_8747aad6c2:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_8747aad6c2 = True
    with state._heap.frame(state, (local_t2p_l22248_213dc29772_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22248_213dc29772_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("URL")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l22248_213dc29772_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("request_4675")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_9, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("url")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_15], 1))
                        local_t2p_l22249_bffc844f89_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l22249_bffc844f89_16)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l22248_213dc29772_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26():
                    def invoke(argument0):
                        return unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_fbee349323(state, _Cell(argument0))
                    def clone():
                        return value_26()
                    return _Function(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_fbee349323, invoke, clone, state._function_code(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_fbee349323), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_0c7de05a6e = False
def fn_t2p_main_apps_desktop_src_web_document_t_0c7de05a6e(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_0c7de05a6e"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_0c7de05a6e, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_0c7de05a6e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_0c7de05a6e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("MIME")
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_133a372612 = False
def fn_t2p_main_apps_desktop_src_web_document_t_133a372612(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_133a372612"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_133a372612, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_133a372612:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_133a372612 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("WITHHELD_RESPONSE_HEADERS")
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
