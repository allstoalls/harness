# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_5bd84b3f43 = False
def fn_t2p_main_apps_desktop_src_web_document_t_5bd84b3f43(state, local_t2p_l22009_c9139fa0bf_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_5bd84b3f43"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_5bd84b3f43, unit_18a5f6f2a156, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_5bd84b3f43:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_5bd84b3f43 = True
    with state._heap.frame(state, (local_t2p_l22009_c9139fa0bf_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22009_c9139fa0bf_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("content_1583")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22009_c9139fa0bf_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22009_c9139fa0bf_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_f2e2e3e10c(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_f2e2e3e10c, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_f2e2e3e10c), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_eee753aad4 = False
def fn_t2p_main_apps_desktop_src_web_document_t_eee753aad4(state, local_t2p_l22024_c68d75b253_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_eee753aad4"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_eee753aad4, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_eee753aad4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_eee753aad4 = True
    with state._heap.frame(state, (local_t2p_l22024_c68d75b253_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22024_c68d75b253_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22024_c68d75b253_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_f67f052642 = False
def fn_t2p_main_apps_desktop_src_web_document_t_f67f052642(state, local_t2p_l22059_a1737da1b2_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_f67f052642"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_f67f052642, unit_51fda80c043a, unit_5782a712917a, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_f67f052642:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_f67f052642 = True
    with state._heap.frame(state, (local_t2p_l22059_a1737da1b2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22059_a1737da1b2_0.get()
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
                                local_t2p_l22060_d64f894227_10 = _roots.bind(_Cell(value_10))
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l22060_d64f894227_10.get()
                                _roots.operands[-1].append(value_12)
                                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell("status")
                                _roots.operands[-1].append(value_15)
                                value_16 = 400.0
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_16,))
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_14, value_15, value_18)
                            value_20 = local_t2p_l22060_d64f894227_10.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                            _roots.operands[-1].append(value_21)
                            value_22 = _roots.keep(value_21)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_9, value_23], 2))
                        local_t2p_l22061_b6de7fd20c_24 = _roots.bind(_Cell(value_24))
                    value_26 = _roots.keep(local_t2p_l22061_b6de7fd20c_24)
                    value_27 = _roots.keep(value_26)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_30)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l22059_a1737da1b2_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                def value_34():
                    def invoke(argument0):
                        return unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_9360838d12(state, _Cell(argument0))
                    def clone():
                        return value_34()
                    return _Function(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_9360838d12, invoke, clone, state._function_code(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_9360838d12), (state, ))
                value_35 = _roots.keep(value_34())
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_33, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_4f5e87d8a3 = False
def fn_t2p_main_apps_desktop_src_web_document_t_4f5e87d8a3(state, local_t2p_l22066_d4280905b5_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_4f5e87d8a3"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_4f5e87d8a3, unit_652154849734, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_4f5e87d8a3:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_e as unit_652154849734
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_4f5e87d8a3 = True
    with state._heap.frame(state, (local_t2p_l22066_d4280905b5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22066_d4280905b5_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_457a66a26b(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_457a66a26b, invoke, clone, state._function_code(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_457a66a26b), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_3, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_276b3a94ec = False
def fn_t2p_main_apps_desktop_src_web_document_t_276b3a94ec(state, local_t2p_l22135_ae471e1a57_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_276b3a94ec"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_276b3a94ec, unit_18a5f6f2a156, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_276b3a94ec:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_276b3a94ec = True
    with state._heap.frame(state, (local_t2p_l22135_ae471e1a57_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22135_ae471e1a57_0.get()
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
                        value_7 = local_t2p_l22135_ae471e1a57_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_0b723391c7(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_0b723391c7, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_0b723391c7), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l22135_ae471e1a57_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_e536601610 = False
def fn_t2p_main_apps_desktop_src_web_document_t_e536601610(state, local_t2p_l22157_dd1b87b07f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_e536601610"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_e536601610, unit_18a5f6f2a156, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_e536601610:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_e536601610 = True
    with state._heap.frame(state, (local_t2p_l22157_dd1b87b07f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22157_dd1b87b07f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("name_3296")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("name")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22157_dd1b87b07f_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1d020e9d46(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1d020e9d46, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1d020e9d46), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_4528aeafcf = False
def fn_t2p_main_apps_desktop_src_web_document_t_4528aeafcf(state, local_t2p_l22166_ca7dc1f379_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_4528aeafcf"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_4528aeafcf, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_4528aeafcf:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_4528aeafcf = True
    with state._heap.frame(state, (local_t2p_l22166_ca7dc1f379_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22166_ca7dc1f379_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_ed6d79d8ed = False
def fn_t2p_main_apps_desktop_src_web_document_t_ed6d79d8ed(state, local_t2p_l22191_435e6c82b3_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_ed6d79d8ed"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_ed6d79d8ed, unit_7124c91980c3, unit_82c9f220f41e, unit_a28d0c353178, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_ed6d79d8ed:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_d as unit_7124c91980c3
        from harness._translated.units.apps.desktop.src import web_document_7be508c1c6 as unit_82c9f220f41e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_ed6d79d8ed = True
    with state._heap.frame(state, (local_t2p_l22191_435e6c82b3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22191_435e6c82b3_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = state.global_t2p_main_apps_desktop_src_web_document_t_3e057410ec.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("WITHHELD_RESPONSE_HEADERS")
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22191_435e6c82b3_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_f78b785b2c(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_f78b785b2c, invoke, clone, state._function_code(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_f78b785b2c), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41 = False
def fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41(state, local_t2p_l22215_40f70de159_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41, unit_5168c8e763fe, unit_7124c91980c3, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_8 as unit_5168c8e763fe
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_d as unit_7124c91980c3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41 = True
    with state._heap.frame(state, (local_t2p_l22215_40f70de159_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22215_40f70de159_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_10745___17d503cf77(state, value_3)
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l22215_40f70de159_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        def value_7():
                            def invoke(argument0):
                                return unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_8798f9ff48(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_8798f9ff48, invoke, clone, state._function_code(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_8798f9ff48), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_6, value_9)
                else:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l22215_40f70de159_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        def value_13():
                            def invoke(argument0):
                                return unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_c0ed77b3a9(state, _Cell(argument0))
                            def clone():
                                return value_13()
                            return _Function(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_c0ed77b3a9, invoke, clone, state._function_code(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_c0ed77b3a9), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_15)
            return None
        except _Return as returned:
            return returned.value
