# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_60f889c305 = False
def fn_t2p_main_apps_desktop_src_web_document_t_60f889c305(state, local_t2p_l22031_a54e3a5181_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_60f889c305"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_60f889c305, unit_5e91689f0f2f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_60f889c305:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_60f889c305 = True
    with state._heap.frame(state, (local_t2p_l22031_a54e3a5181_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22031_a54e3a5181_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("error_1443")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22031_a54e3a5181_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22031_a54e3a5181_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_c22a5874d2(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_c22a5874d2, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_c22a5874d2), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_fb399ac2ac = False
def fn_t2p_main_apps_desktop_src_web_document_t_fb399ac2ac(state, local_t2p_l22032_536d04547f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_fb399ac2ac"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_fb399ac2ac, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_fb399ac2ac:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_fb399ac2ac = True
    with state._heap.frame(state, (local_t2p_l22032_536d04547f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22032_536d04547f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("error_1443")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("error")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22032_536d04547f_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_web_document_t_60f889c305(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_main_apps_desktop_src_web_document_t_60f889c305, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_web_document_t_60f889c305), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_7ae88c19f7 = False
def fn_t2p_main_apps_desktop_src_web_document_t_7ae88c19f7(state, local_t2p_l22070_508ecb51b1_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_7ae88c19f7"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_7ae88c19f7, unit_5782a712917a, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_7ae88c19f7:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_7ae88c19f7 = True
    with state._heap.frame(state, (local_t2p_l22070_508ecb51b1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22070_508ecb51b1_0.get()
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
                        value_8 = local_t2p_l22070_508ecb51b1_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("request_863")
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
                        local_t2p_l22071_0f94381979_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l22071_0f94381979_16)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l22070_508ecb51b1_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26():
                    def invoke(argument0):
                        return unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_dcb1b38e89(state, _Cell(argument0))
                    def clone():
                        return value_26()
                    return _Function(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_dcb1b38e89, invoke, clone, state._function_code(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_dcb1b38e89), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4 = False
def fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4(state, local_t2p_l22189_f51cb9f414_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4, unit_5e91689f0f2f, unit_652154849734, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_e as unit_652154849734
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4 = True
    with state._heap.frame(state, (local_t2p_l22189_f51cb9f414_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22189_f51cb9f414_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_10745___17d503cf77(state, value_3)
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l22189_f51cb9f414_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        def value_7():
                            def invoke(argument0):
                                return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_2502c9d3bf(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_2502c9d3bf, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_2502c9d3bf), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_6, value_9)
                else:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l22189_f51cb9f414_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        def value_13():
                            def invoke(argument0):
                                return unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_c19e1b62f6(state, _Cell(argument0))
                            def clone():
                                return value_13()
                            return _Function(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_c19e1b62f6, invoke, clone, state._function_code(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_c19e1b62f6), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_f78b785b2c = False
def fn_t2p_main_apps_desktop_src_web_document_t_f78b785b2c(state, local_t2p_l22190_a67565471a_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_f78b785b2c"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_f78b785b2c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_f78b785b2c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_f78b785b2c = True
    with state._heap.frame(state, (local_t2p_l22190_a67565471a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22190_a67565471a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22190_a67565471a_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("WITHHELD_RESPONSE_HEADERS is not iterable")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_10530__28f40c1009(state, value_3, value_7, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22190_a67565471a_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_a6534f2c31 = False
def fn_t2p_main_apps_desktop_src_web_document_t_a6534f2c31(state, local_t2p_l22193_ee71885721_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_a6534f2c31"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_a6534f2c31, unit_18a5f6f2a156, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_a6534f2c31:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_a6534f2c31 = True
    with state._heap.frame(state, (local_t2p_l22193_ee71885721_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22193_ee71885721_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("outgoing_5386")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22193_ee71885721_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22193_ee71885721_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_300ddd18cd(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_300ddd18cd, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_300ddd18cd), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_974ef5cb31 = False
def fn_t2p_main_apps_desktop_src_web_document_t_974ef5cb31(state, local_t2p_l22200_5317875233_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_974ef5cb31"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_974ef5cb31, unit_0016c83a1c07, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_974ef5cb31:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_974ef5cb31 = True
    with state._heap.frame(state, (local_t2p_l22200_5317875233_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22200_5317875233_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("init_5201")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22200_5317875233_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22200_5317875233_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_d52f39972e(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_d52f39972e, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_d52f39972e), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_8798f9ff48 = False
def fn_t2p_main_apps_desktop_src_web_document_t_8798f9ff48(state, local_t2p_l22214_dd3a71ed17_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_8798f9ff48"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_8798f9ff48, unit_0016c83a1c07, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_8798f9ff48:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_8798f9ff48 = True
    with state._heap.frame(state, (local_t2p_l22214_dd3a71ed17_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22214_dd3a71ed17_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("name_5084")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("name")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22214_dd3a71ed17_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_d91e17903e(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_d91e17903e, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_d91e17903e), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_513c4763d7 = False
def fn_t2p_main_apps_desktop_src_web_document_t_513c4763d7(state, local_t2p_l22256_c6c31c8119_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_513c4763d7"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_513c4763d7, unit_89c14bc7799f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_513c4763d7:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_a as unit_89c14bc7799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_513c4763d7 = True
    with state._heap.frame(state, (local_t2p_l22256_c6c31c8119_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22256_c6c31c8119_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22256_c6c31c8119_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:4675:4691:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22256_c6c31c8119_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_5c314b2cf9(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_5c314b2cf9, invoke, clone, state._function_code(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_5c314b2cf9), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_97041d0ab6 = False
def fn_t2p_main_apps_desktop_src_web_document_t_97041d0ab6(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_97041d0ab6"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_97041d0ab6, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_97041d0ab6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_97041d0ab6 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("PLUGIN_BUNDLE_PATH")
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
