# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_t2p_main_apps_desktop_src_web_document_t_ae5dc6d037(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_ae5dc6d037"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l21998_93b6daf1b2_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l21998_93b6daf1b2_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_web_document_t_bd42f07d08(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_bd42f07d08"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l22000_2ac28f94aa_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l22000_2ac28f94aa_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_b87c4e28db = False
def fn_t2p_main_apps_desktop_src_web_document_t_b87c4e28db(state, local_t2p_l22054_b57ac8299f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_b87c4e28db"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_b87c4e28db, unit_a28d0c353178, unit_dab6a25f0a7d
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_b87c4e28db:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_2 as unit_dab6a25f0a7d
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_b87c4e28db = True
    with state._heap.frame(state, (local_t2p_l22054_b57ac8299f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22054_b57ac8299f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("target_1181")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22054_b57ac8299f_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22054_b57ac8299f_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_820c294c0b(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_820c294c0b, invoke, clone, state._function_code(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_820c294c0b), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_11a70cd0ab = False
def fn_t2p_main_apps_desktop_src_web_document_t_11a70cd0ab(state, local_t2p_l22085_28350c375a_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_11a70cd0ab"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_11a70cd0ab, unit_a28d0c353178, unit_dab6a25f0a7d
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_11a70cd0ab:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_2 as unit_dab6a25f0a7d
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_11a70cd0ab = True
    with state._heap.frame(state, (local_t2p_l22085_28350c375a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22085_28350c375a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22085_28350c375a_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:881:893:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22085_28350c375a_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_5b91cc07ef(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_5b91cc07ef, invoke, clone, state._function_code(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_5b91cc07ef), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_03e901d45c = False
def fn_t2p_main_apps_desktop_src_web_document_t_03e901d45c(state, local_t2p_l22120_dce58f4e04_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_03e901d45c"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_03e901d45c, unit_5168c8e763fe, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_03e901d45c:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_8 as unit_5168c8e763fe
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_03e901d45c = True
    with state._heap.frame(state, (local_t2p_l22120_dce58f4e04_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22120_dce58f4e04_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("response_2176")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22120_dce58f4e04_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22120_dce58f4e04_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_c3684ebc3b(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_c3684ebc3b, invoke, clone, state._function_code(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_c3684ebc3b), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_e49ab5f7a0 = False
def fn_t2p_main_apps_desktop_src_web_document_t_e49ab5f7a0(state, local_t2p_l22162_f2642d171e_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_e49ab5f7a0"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_e49ab5f7a0, unit_5782a712917a, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_e49ab5f7a0:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_e49ab5f7a0 = True
    with state._heap.frame(state, (local_t2p_l22162_f2642d171e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22162_f2642d171e_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("url_3214")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22162_f2642d171e_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22162_f2642d171e_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_236370fd25(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_236370fd25, invoke, clone, state._function_code(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_236370fd25), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2a0996d024 = False
def fn_t2p_main_apps_desktop_src_web_document_t_2a0996d024(state, local_t2p_l22235_987d2a1221_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2a0996d024"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a0996d024, unit_51fda80c043a, unit_5920d7f6a35c, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a0996d024:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_9 as unit_5920d7f6a35c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a0996d024 = True
    with state._heap.frame(state, (local_t2p_l22235_987d2a1221_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22235_987d2a1221_0.get()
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
                                local_t2p_l22236_16688ed3b6_10 = _roots.bind(_Cell(value_10))
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l22236_16688ed3b6_10.get()
                                _roots.operands[-1].append(value_12)
                                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell("status")
                                _roots.operands[-1].append(value_15)
                                value_16 = 403.0
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_16,))
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_14, value_15, value_18)
                            value_20 = local_t2p_l22236_16688ed3b6_10.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                            _roots.operands[-1].append(value_21)
                            value_22 = _roots.keep(value_21)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_9, value_23], 2))
                        local_t2p_l22237_73582d14d8_24 = _roots.bind(_Cell(value_24))
                    value_26 = _roots.keep(local_t2p_l22237_73582d14d8_24)
                    value_27 = _roots.keep(value_26)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_30)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l22235_987d2a1221_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                def value_34():
                    def invoke(argument0):
                        return unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_e4840f500e(state, _Cell(argument0))
                    def clone():
                        return value_34()
                    return _Function(unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_e4840f500e, invoke, clone, state._function_code(unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_e4840f500e), (state, ))
                value_35 = _roots.keep(value_34())
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_33, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_1d133fdeb8 = False
def fn_t2p_main_apps_desktop_src_web_document_t_1d133fdeb8(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_1d133fdeb8"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d133fdeb8, unit_5e91689f0f2f
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d133fdeb8:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d133fdeb8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_9693164dfd(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2a4b525c7e = False
def fn_t2p_main_apps_desktop_src_web_document_t_2a4b525c7e(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2a4b525c7e"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a4b525c7e, unit_7124c91980c3
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a4b525c7e:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_d as unit_7124c91980c3
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a4b525c7e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_97041d0ab6(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
