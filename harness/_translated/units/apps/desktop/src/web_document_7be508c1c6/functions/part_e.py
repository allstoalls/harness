# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_c729bb56f3 = False
def fn_t2p_main_apps_desktop_src_web_document_t_c729bb56f3(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_c729bb56f3"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_c729bb56f3, unit_0016c83a1c07, unit_5e91689f0f2f, unit_5f1acd6a945c, unit_82c9f220f41e
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_c729bb56f3:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src import web_document_7be508c1c6 as unit_82c9f220f41e
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_c729bb56f3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("serveWebDocument")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("serveWebDocument_846")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_7a0c0c03e4(state)
                    def clone():
                        return value_5()
                    return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_7a0c0c03e4, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_7a0c0c03e4), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("authenticateWebHost")
                _roots.operands[-1].append(value_10)
                value_11 = state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("authenticateWebHost_2116")
                _roots.operands[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_web_document_t_97fb165d29(state)
                    def clone():
                        return value_14()
                    return _Function(fn_t2p_main_apps_desktop_src_web_document_t_97fb165d29, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_web_document_t_97fb165d29), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_10, value_12, value_13, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("removeLegacyHostCookies")
                _roots.operands[-1].append(value_19)
                value_20 = state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("removeLegacyHostCookies_3164")
                _roots.operands[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_a3c1bf94cf(state)
                    def clone():
                        return value_23()
                    return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_a3c1bf94cf, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_a3c1bf94cf), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_19, value_21, value_22, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("forwardWebRequest")
                _roots.operands[-1].append(value_28)
                value_29 = state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell("forwardWebRequest_4657")
                _roots.operands[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_142e89ae86(state)
                    def clone():
                        return value_32()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_142e89ae86, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_142e89ae86), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_28, value_30, value_31, value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _roots.keep(_Vector([value_9, value_18, value_27, value_36], 4))
                local_t2p_l21999_30a6ed942c_37 = _roots.bind(_Cell(value_37))
            try:
                value_39 = local_t2p_l21999_30a6ed942c_37
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_fd2fc61ab0 = False
def fn_t2p_main_apps_desktop_src_web_document_t_fd2fc61ab0(state, local_t2p_l22022_62cb7f2551_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_fd2fc61ab0"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_fd2fc61ab0, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_fd2fc61ab0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_fd2fc61ab0 = True
    with state._heap.frame(state, (local_t2p_l22022_62cb7f2551_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22022_62cb7f2551_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22022_62cb7f2551_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_3f2605044f = False
def fn_t2p_main_apps_desktop_src_web_document_t_3f2605044f(state, local_t2p_l22040_50d1d97348_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_3f2605044f"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_3f2605044f, unit_a28d0c353178, unit_c20380890349, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_3f2605044f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_4 as unit_c20380890349
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_3f2605044f = True
    with state._heap.frame(state, (local_t2p_l22040_50d1d97348_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22040_50d1d97348_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("body_1383")
                _roots.operands[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22040_50d1d97348_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_acfb0139e9(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_acfb0139e9, invoke, clone, state._function_code(unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_acfb0139e9), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_457a66a26b = False
def fn_t2p_main_apps_desktop_src_web_document_t_457a66a26b(state, local_t2p_l22063_10671aabca_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_457a66a26b"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_457a66a26b, unit_3752c4612e87, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_457a66a26b:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_b as unit_3752c4612e87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_457a66a26b = True
    with state._heap.frame(state, (local_t2p_l22063_10671aabca_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_2 = _Cell("decodeURIComponent")
                            _roots.operands[-1].append(value_2)
                            value_3 = _Cell(True)
                            _roots.operands[-1].append(value_3)
                            value_4 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_2, value_3)
                            _roots.operands[-1].append(value_4)
                            value_5 = _Cell(value_4)
                            _roots.operands[-1].append(value_5)
                            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                            _roots.operands[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_8 = local_t2p_l22063_10671aabca_0.get()
                                    _roots.operands[-1].append(value_8)
                                    value_9 = _Cell(value_8)
                                    _roots.operands[-1].append(value_9)
                                    value_10 = _Cell("url_1016")
                                    _roots.operands[-1].append(value_10)
                                    value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_9, value_10)
                                    _roots.operands[-1].append(value_11)
                                    value_12 = _Cell(value_11)
                                    _roots.operands[-1].append(value_12)
                                    value_13 = _Cell("pathname")
                                    _roots.operands[-1].append(value_13)
                                    value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                                    _roots.operands[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _roots.operands[-1].append(value_15)
                                    value_16 = _roots.keep(_Vector([value_15], 1))
                                    local_t2p_l22064_8db75d4cbe_16 = _roots.bind(_Cell(value_16))
                                value_18 = _roots.keep(local_t2p_l22064_8db75d4cbe_16)
                                value_19 = _roots.keep(value_18)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell("decodeURIComponent")
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(True)
                            _roots.operands[-1].append(value_22)
                            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5, value_7, value_20, value_21, value_22)
                            _roots.operands[-1].append(value_23)
                            local_t2p_l22065_9327ef178f_23 = _roots.bind(_Cell(value_23))
                        with _roots.heap.statement_context:
                            value_25 = local_t2p_l22063_10671aabca_0.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell("pathname_1049")
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_26, value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = local_t2p_l22065_9327ef178f_23.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_29, value_32)
                        value_34 = local_t2p_l22065_9327ef178f_23.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _roots.keep(value_35)
                    value_37 = _roots.keep(value_36)
            with _roots.heap.statement_context:
                value_38 = local_t2p_l22063_10671aabca_0.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                def value_40():
                    def invoke(argument0):
                        return unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_9a47b74572(state, _Cell(argument0))
                    def clone():
                        return value_40()
                    return _Function(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_9a47b74572, invoke, clone, state._function_code(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_9a47b74572), (state, ))
                value_41 = _roots.keep(value_40())
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_39, value_42)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_be583eb284 = False
def fn_t2p_main_apps_desktop_src_web_document_t_be583eb284(state, local_t2p_l22096_89beddf8c1_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_be583eb284"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_be583eb284, unit_232313f05355, unit_5168c8e763fe, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_be583eb284:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_8 as unit_5168c8e763fe
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_be583eb284 = True
    with state._heap.frame(state, (local_t2p_l22096_89beddf8c1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22096_89beddf8c1_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22096_89beddf8c1_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("cookie_2236")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l22097_8162110292_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l22097_8162110292_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "indexOf"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l22098_38744b9c33_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l22097_8162110292_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l22098_38744b9c33_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l22099_2ab1096ceb_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l22099_2ab1096ceb_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l22097_8162110292_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l22098_38744b9c33_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = ";"
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_34,))
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l22100_4c283923ae_37 = _roots.bind(_Cell(value_37))
                        finally:
                            _roots.heap.poll()
                        value_39 = _roots.keep(local_t2p_l22100_4c283923ae_37)
                        value_40 = _roots.keep(value_39)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = _roots.keep(value_42)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_44)
            with _roots.heap.statement_context:
                value_46 = local_t2p_l22096_89beddf8c1_0.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48():
                    def invoke(argument0):
                        return unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_4596cbb69d(state, _Cell(argument0))
                    def clone():
                        return value_48()
                    return _Function(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_4596cbb69d, invoke, clone, state._function_code(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_4596cbb69d), (state, ))
                value_49 = _roots.keep(value_48())
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_47, value_50)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_c19e1b62f6 = False
def fn_t2p_main_apps_desktop_src_web_document_t_c19e1b62f6(state, local_t2p_l22177_a8801d4d78_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_c19e1b62f6"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_c19e1b62f6, unit_18a5f6f2a156, unit_232313f05355, unit_82c9f220f41e, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_c19e1b62f6:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src import web_document_7be508c1c6 as unit_82c9f220f41e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_c19e1b62f6 = True
    with state._heap.frame(state, (local_t2p_l22177_a8801d4d78_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22177_a8801d4d78_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = state.global_t2p_main_apps_desktop_src_web_document_t_6200ffe844.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("PLUGIN_BUNDLE_PATH")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l22178_34d3389501_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l22178_34d3389501_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "test"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l22179_94cfb06e7c_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l22178_34d3389501_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l22179_94cfb06e7c_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l22180_ca8e4c0326_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l22180_ca8e4c0326_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l22178_34d3389501_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l22179_94cfb06e7c_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l22177_a8801d4d78_0.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("source_4752")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("pathname")
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_38, value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l22181_762f21d9df_42 = _roots.bind(_Cell(value_42))
                        value_44 = _roots.keep(local_t2p_l22181_762f21d9df_42)
                        value_45 = _roots.keep(value_44)
                    value_46 = _Cell(value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_46)
                    _roots.operands[-1].append(value_47)
                    value_48 = _roots.keep(value_47)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_49)
            with _roots.heap.statement_context:
                value_51 = local_t2p_l22177_a8801d4d78_0.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                def value_53():
                    def invoke(argument0):
                        return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_bf0030bcc6(state, _Cell(argument0))
                    def clone():
                        return value_53()
                    return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_bf0030bcc6, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_bf0030bcc6), (state, ))
                value_54 = _roots.keep(value_53())
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_52, value_55)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_69968406e3 = False
def fn_t2p_main_apps_desktop_src_web_document_t_69968406e3(state, local_t2p_l22197_06767db863_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_69968406e3"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_69968406e3, unit_89c14bc7799f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_69968406e3:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_a as unit_89c14bc7799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_69968406e3 = True
    with state._heap.frame(state, (local_t2p_l22197_06767db863_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22197_06767db863_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22197_06767db863_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_0b0272ad3c(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_0b0272ad3c, invoke, clone, state._function_code(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_0b0272ad3c), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_3, value_7, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_1d1842d695 = False
def fn_t2p_main_apps_desktop_src_web_document_t_1d1842d695(state, local_t2p_l22239_16b218fddb_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_1d1842d695"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d1842d695, unit_0016c83a1c07, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d1842d695:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d1842d695 = True
    with state._heap.frame(state, (local_t2p_l22239_16b218fddb_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22239_16b218fddb_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22239_16b218fddb_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("origin_4790")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_8, value_10)
                        value_12 = _roots.keep(not (value_11))
                        value_13 = value_12
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_13,))
                        _roots.operands[-1].append(value_14)
                        local_t2p_l22240_417e50cc11_14 = _roots.bind(_Cell(value_14))
                    value_16 = local_t2p_l22240_417e50cc11_14.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l22239_16b218fddb_0.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell("origin_4790")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_22, value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = "dsh-app://app"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_26,))
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_25, value_28)
                        value_30 = _roots.keep(not (value_29))
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_31,))
                        _roots.operands[-1].append(value_32)
                        value_20 = value_32
                    else:
                        value_33 = local_t2p_l22240_417e50cc11_14.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        _roots.operands[-1].append(value_34)
                        value_20 = value_34
                    value_35 = _roots.keep(value_20)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_36)
            with _roots.heap.statement_context:
                value_38 = local_t2p_l22239_16b218fddb_0.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                def value_40():
                    def invoke(argument0):
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_90a99f0190(state, _Cell(argument0))
                    def clone():
                        return value_40()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_90a99f0190, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_90a99f0190), (state, ))
                value_41 = _roots.keep(value_40())
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_39, value_42)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_d6b3e19620 = False
def fn_t2p_main_apps_desktop_src_web_document_t_d6b3e19620(state, local_t2p_l22254_aaca83c83b_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_d6b3e19620"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_d6b3e19620, unit_18a5f6f2a156, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_d6b3e19620:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_d6b3e19620 = True
    with state._heap.frame(state, (local_t2p_l22254_aaca83c83b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22254_aaca83c83b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22254_aaca83c83b_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:4693:4705:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22254_aaca83c83b_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1d46909887(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1d46909887, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1d46909887), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_97fb165d29 = False
def fn_t2p_main_apps_desktop_src_web_document_t_97fb165d29(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_97fb165d29"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_97fb165d29, unit_44c9e58930c8, unit_8bbb157562b1
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_97fb165d29:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_5 as unit_44c9e58930c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_97fb165d29 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_apps_desktop_src_web_document_ts:2116")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("authenticateWebHost")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_8d08f06669(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_8d08f06669, invoke, clone, state._function_code(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_8d08f06669), (state, ))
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
