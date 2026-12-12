# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_294414204f = False
def fn_t2p_main_apps_desktop_src_welcome_window_294414204f(state, local_t2p_l20561_072fcd2b9c_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_294414204f"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_294414204f, unit_14f30558c94e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_294414204f:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_6 as unit_14f30558c94e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_294414204f = True
    with state._heap.frame(state, (local_t2p_l20561_072fcd2b9c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20561_072fcd2b9c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("error_5524")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("error")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l20561_072fcd2b9c_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_bc95ae8a7f(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_bc95ae8a7f, invoke, clone, state._function_code(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_bc95ae8a7f), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_85823683d7 = False
def fn_t2p_main_apps_desktop_src_welcome_window_85823683d7(state, local_t2p_l20682_536b650bfc_0, local_t2p_l20683_e3291e3080_1, local_t2p_l20684_5a89853fe5_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_85823683d7"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_85823683d7, unit_a28d0c353178, unit_a904260255fe, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_85823683d7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_b as unit_a904260255fe
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_85823683d7 = True
    with state._heap.frame(state, (local_t2p_l20682_536b650bfc_0, local_t2p_l20683_e3291e3080_1, local_t2p_l20684_5a89853fe5_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20684_5a89853fe5_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("Error")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = "desktop welcome: invalid attempt"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l20685_1669def61f_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l20685_1669def61f_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_9, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20684_5a89853fe5_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20682_536b650bfc_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20683_e3291e3080_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_433e9c32d1(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_433e9c32d1, invoke, clone, state._function_code(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_433e9c32d1), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_92ad421f18 = False
def fn_t2p_main_apps_desktop_src_welcome_window_92ad421f18(state, local_t2p_l20708_cd622c94e5_0, local_t2p_l20709_d3396aeb8a_1, local_t2p_l20710_167dcb2400_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_92ad421f18"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_92ad421f18, unit_a28d0c353178, unit_f1a2a2acaf48
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_92ad421f18:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_92ad421f18 = True
    with state._heap.frame(state, (local_t2p_l20708_cd622c94e5_0, local_t2p_l20709_d3396aeb8a_1, local_t2p_l20710_167dcb2400_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20710_167dcb2400_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20710_167dcb2400_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:4796:4801:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20710_167dcb2400_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20708_cd622c94e5_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20709_d3396aeb8a_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_5cf71a2f1b(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_5cf71a2f1b, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_5cf71a2f1b), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_12f600d36e = False
def fn_t2p_main_apps_desktop_src_welcome_window_12f600d36e(state, local_t2p_l20834_d9fbd6372a_0, local_t2p_l20835_b16418ed07_1, local_t2p_l20836_92dc4e3f29_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_12f600d36e"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_12f600d36e, unit_a28d0c353178, unit_a904260255fe
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_12f600d36e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_b as unit_a904260255fe
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_12f600d36e = True
    with state._heap.frame(state, (local_t2p_l20834_d9fbd6372a_0, local_t2p_l20835_b16418ed07_1, local_t2p_l20836_92dc4e3f29_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20836_92dc4e3f29_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("value_4351")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20836_92dc4e3f29_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20836_92dc4e3f29_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20834_d9fbd6372a_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20835_b16418ed07_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_3ebcf0a31c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_3ebcf0a31c, invoke, clone, state._function_code(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_3ebcf0a31c), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_772dc1840c = False
def fn_t2p_main_apps_desktop_src_welcome_window_772dc1840c(state, local_t2p_l20900_4905e6d091_0, local_t2p_l20901_9dba4f3567_1, local_t2p_l20902_9f73fd47e9_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_772dc1840c"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_772dc1840c, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f1a2a2acaf48, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_772dc1840c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_772dc1840c = True
    with state._heap.frame(state, (local_t2p_l20900_4905e6d091_0, local_t2p_l20901_9dba4f3567_1, local_t2p_l20902_9f73fd47e9_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20902_9f73fd47e9_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l20900_4905e6d091_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l20903_9db33dac90_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20903_9db33dac90_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "analytics"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l20904_060ebcc040_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20903_9db33dac90_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l20904_060ebcc040_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l20905_b973d4a240_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l20905_b973d4a240_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                    value_28 = value_27 == 0
                    value_29 = value_28
                    if not value_28:
                        value_30 = local_t2p_l20905_b973d4a240_24.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._read_tag_37f69ecb266d05(value_30, _roots.operands[-1])
                        value_32 = value_31 == 1
                        value_29 = value_32
                    if value_29:
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_34)
                        value_33 = value_34
                    else:
                        value_35 = local_t2p_l20905_b973d4a240_24.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = local_t2p_l20903_9db33dac90_8.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = local_t2p_l20904_060ebcc040_16.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_44 = local_t2p_l20902_9f73fd47e9_2.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell("eventName_3410")
                                _roots.operands[-1].append(value_46)
                                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_45, value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_49)
                                        local_t2p_l20906_41dd679c0c_49 = _roots.bind(_Cell(value_49))
                                    with _roots.heap.statement_context:
                                        value_51 = local_t2p_l20906_41dd679c0c_49.get()
                                        _roots.operands[-1].append(value_51)
                                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                        _roots.operands[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _roots.operands[-1].append(value_53)
                                        value_54 = _Cell("button_name")
                                        _roots.operands[-1].append(value_54)
                                        value_55 = local_t2p_l20902_9f73fd47e9_2.get()
                                        _roots.operands[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _roots.operands[-1].append(value_56)
                                        value_57 = _Cell("attributes_3430")
                                        _roots.operands[-1].append(value_57)
                                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_56, value_57)
                                        _roots.operands[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _roots.operands[-1].append(value_59)
                                        value_60 = _Cell("button_name")
                                        _roots.operands[-1].append(value_60)
                                        value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_59, value_60)
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _roots.operands[-1].append(value_62)
                                        value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_53, value_54, value_62)
                                    value_64 = local_t2p_l20906_41dd679c0c_49.get()
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _roots.keep(value_65)
                                value_67 = _Cell(value_66)
                                _roots.operands[-1].append(value_67)
                                value_68 = _roots.keep(_Vector([value_48, value_67], 2))
                                local_t2p_l20907_620d2ba274_68 = _roots.bind(_Cell(value_68))
                            value_70 = _roots.keep(local_t2p_l20907_620d2ba274_68)
                            value_71 = _roots.keep(value_70)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_37, value_40, value_43, value_72)
                        _roots.operands[-1].append(value_73)
                        value_33 = value_73
                    value_74 = _roots.keep(value_33)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_75)
            with _roots.heap.statement_context:
                value_77 = local_t2p_l20902_9f73fd47e9_2.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = local_t2p_l20900_4905e6d091_0.get()
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = local_t2p_l20901_9dba4f3567_1.get()
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                def value_83(capture0, capture1):
                    def invoke(argument2):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_b3c2b120c1(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_84 = capture0.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture1.get()
                        value_87 = _Cell(value_86)
                        return value_83(value_85, value_87)
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_b3c2b120c1, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_b3c2b120c1), (state, capture0, capture1,))
                value_88 = _roots.keep(value_83(value_80, value_82))
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_78, value_89)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_e369278377 = False
def fn_t2p_main_apps_desktop_src_welcome_window_e369278377(state, local_t2p_l20911_2f3f841e77_0, local_t2p_l20912_a58f5f73b2_1, local_t2p_l20913_bd9285dac4_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_e369278377"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_e369278377, unit_a28d0c353178, unit_f1a2a2acaf48
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_e369278377:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_e369278377 = True
    with state._heap.frame(state, (local_t2p_l20911_2f3f841e77_0, local_t2p_l20912_a58f5f73b2_1, local_t2p_l20913_bd9285dac4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20913_bd9285dac4_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20913_bd9285dac4_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20911_2f3f841e77_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l20912_a58f5f73b2_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_b7d993f2da(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_b7d993f2da, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_b7d993f2da), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_5, value_9, value_20)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_3587fad925 = False
def fn_t2p_main_apps_desktop_src_welcome_window_3587fad925(state, local_t2p_l20925_ca96935667_0, local_t2p_l20926_4ae3e7ddd0_1, local_t2p_l20927_a2772f3ea4_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_3587fad925"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_3587fad925, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_3587fad925:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_3587fad925 = True
    with state._heap.frame(state, (local_t2p_l20925_ca96935667_0, local_t2p_l20926_4ae3e7ddd0_1, local_t2p_l20927_a2772f3ea4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20927_a2772f3ea4_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20927_a2772f3ea4_2.get()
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_e6034999c7 = False
def fn_t2p_main_apps_desktop_src_welcome_window_e6034999c7(state, local_t2p_l20928_25a1072cda_0, local_t2p_l20929_a28149bf18_1, local_t2p_l20930_1afc6d59d8_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_e6034999c7"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_e6034999c7, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_e6034999c7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_e6034999c7 = True
    with state._heap.frame(state, (local_t2p_l20928_25a1072cda_0, local_t2p_l20929_a28149bf18_1, local_t2p_l20930_1afc6d59d8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20930_1afc6d59d8_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("Error")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = "desktop welcome: invalid analytics event"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l20931_0a3ebf027d_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l20931_0a3ebf027d_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_9, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20930_1afc6d59d8_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20928_25a1072cda_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20929_a28149bf18_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_main_apps_desktop_src_welcome_window_3587fad925(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(fn_t2p_main_apps_desktop_src_welcome_window_3587fad925, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_welcome_window_3587fad925), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_3165b35d71 = False
def fn_t2p_main_apps_desktop_src_welcome_window_3165b35d71(state, local_t2p_l20932_3bd2b6745c_0, local_t2p_l20933_8832027000_1, local_t2p_l20934_a6c4be9cb3_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_3165b35d71"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_3165b35d71, unit_724c510fddfa, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_3165b35d71:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_3165b35d71 = True
    with state._heap.frame(state, (local_t2p_l20932_3bd2b6745c_0, local_t2p_l20933_8832027000_1, local_t2p_l20934_a6c4be9cb3_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20934_a6c4be9cb3_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_7)
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l20934_a6c4be9cb3_2.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l20932_3bd2b6745c_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l20933_8832027000_1.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_d551e87715(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_d551e87715, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_d551e87715), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_21)
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l20934_a6c4be9cb3_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l20932_3bd2b6745c_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l20933_8832027000_1.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return fn_t2p_main_apps_desktop_src_welcome_window_e6034999c7(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(fn_t2p_main_apps_desktop_src_welcome_window_e6034999c7, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_welcome_window_e6034999c7), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_1d5c3e8527 = False
def fn_t2p_main_apps_desktop_src_welcome_window_1d5c3e8527(state, local_t2p_l20968_cd0e29de8a_0, local_t2p_l20969_a5ab6af1a7_1, local_t2p_l20970_bad9f5e003_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_1d5c3e8527"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_1d5c3e8527, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_b2bd8b789688, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_1d5c3e8527:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_1d5c3e8527 = True
    with state._heap.frame(state, (local_t2p_l20968_cd0e29de8a_0, local_t2p_l20969_a5ab6af1a7_1, local_t2p_l20970_bad9f5e003_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20970_bad9f5e003_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_6 = local_t2p_l20970_bad9f5e003_2.get()
                                _roots.operands[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell("attributes_3430")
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
                                value_15 = "object"
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_14, value_17)
                                value_19 = _roots.keep(not (value_18))
                                value_20 = value_19
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_20,))
                                _roots.operands[-1].append(value_21)
                                local_t2p_l20971_8964bb4d4b_21 = _roots.bind(_Cell(value_21))
                            value_23 = local_t2p_l20971_8964bb4d4b_21.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_25)
                            if value_26:
                                value_28 = local_t2p_l20971_8964bb4d4b_21.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                _roots.operands[-1].append(value_29)
                                value_27 = value_29
                            else:
                                value_30 = local_t2p_l20970_bad9f5e003_2.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell("attributes_3430")
                                _roots.operands[-1].append(value_32)
                                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_31, value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_34, value_36)
                                value_38 = value_37
                                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_38,))
                                _roots.operands[-1].append(value_39)
                                value_27 = value_39
                            value_40 = _roots.keep(value_27)
                        local_t2p_l20972_e98c26937c_40 = _roots.bind(_Cell(value_40))
                    value_42 = local_t2p_l20972_e98c26937c_40.get()
                    _roots.operands[-1].append(value_42)
                    value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                    _roots.operands[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _roots.operands[-1].append(value_44)
                    value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_44)
                    if value_45:
                        value_47 = local_t2p_l20972_e98c26937c_40.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        _roots.operands[-1].append(value_48)
                        value_46 = value_48
                    else:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_49 = _Cell("Array")
                                _roots.operands[-1].append(value_49)
                                value_50 = _Cell(True)
                                _roots.operands[-1].append(value_50)
                                value_51 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_49, value_50)
                                _roots.operands[-1].append(value_51)
                                local_t2p_l20973_05394a70ee_51 = _roots.bind(_Cell(value_51))
                            with _roots.heap.statement_context:
                                value_53 = local_t2p_l20973_05394a70ee_51.get()
                                _roots.operands[-1].append(value_53)
                                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                _roots.operands[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = "isArray"
                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_56,))
                                _roots.operands[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _roots.operands[-1].append(value_58)
                                value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_55, value_58)
                                _roots.operands[-1].append(value_59)
                                local_t2p_l20974_56437d443a_59 = _roots.bind(_Cell(value_59))
                            with _roots.heap.statement_context:
                                value_61 = local_t2p_l20973_05394a70ee_51.get()
                                _roots.operands[-1].append(value_61)
                                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                _roots.operands[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = local_t2p_l20974_56437d443a_59.get()
                                _roots.operands[-1].append(value_64)
                                value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_63, value_66)
                                _roots.operands[-1].append(value_67)
                                local_t2p_l20975_1d42b0c49a_67 = _roots.bind(_Cell(value_67))
                            value_69 = local_t2p_l20975_1d42b0c49a_67.get()
                            _roots.operands[-1].append(value_69)
                            value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                            _roots.operands[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _roots.operands[-1].append(value_71)
                            value_72 = local_t2p_l20973_05394a70ee_51.get()
                            _roots.operands[-1].append(value_72)
                            value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                            _roots.operands[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _roots.operands[-1].append(value_74)
                            value_75 = local_t2p_l20974_56437d443a_59.get()
                            _roots.operands[-1].append(value_75)
                            value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                            _roots.operands[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _roots.operands[-1].append(value_77)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_78 = local_t2p_l20970_bad9f5e003_2.get()
                                    _roots.operands[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = _Cell("attributes_3430")
                                    _roots.operands[-1].append(value_80)
                                    value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_79, value_80)
                                    _roots.operands[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _roots.operands[-1].append(value_82)
                                    value_83 = _roots.keep(_Vector([value_82], 1))
                                    local_t2p_l20976_5f7a3be216_83 = _roots.bind(_Cell(value_83))
                                value_85 = _roots.keep(local_t2p_l20976_5f7a3be216_83)
                                value_86 = _roots.keep(value_85)
                            value_87 = _Cell(value_86)
                            _roots.operands[-1].append(value_87)
                            value_88 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_71, value_74, value_77, value_87)
                            _roots.operands[-1].append(value_88)
                            value_89 = _roots.keep(value_88)
                        value_46 = value_89
                    value_90 = _roots.keep(value_46)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_91)
            with _roots.heap.statement_context:
                value_93 = local_t2p_l20970_bad9f5e003_2.get()
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = local_t2p_l20968_cd0e29de8a_0.get()
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = local_t2p_l20969_a5ab6af1a7_1.get()
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                def value_99(capture0, capture1):
                    def invoke(argument2):
                        return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_7f7f16c655(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_100 = capture0.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture1.get()
                        value_103 = _Cell(value_102)
                        return value_99(value_101, value_103)
                    return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_7f7f16c655, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_7f7f16c655), (state, capture0, capture1,))
                value_104 = _roots.keep(value_99(value_96, value_98))
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_94, value_105)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_cefb1170a4 = False
def fn_t2p_main_apps_desktop_src_welcome_window_cefb1170a4(state, local_t2p_l20996_8b0672eb5d_0, local_t2p_l20997_8f6b8b1389_1, local_t2p_l20998_fe86c77d6a_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_cefb1170a4"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_cefb1170a4, unit_86e89513907c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_cefb1170a4:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_cefb1170a4 = True
    with state._heap.frame(state, (local_t2p_l20996_8b0672eb5d_0, local_t2p_l20997_8f6b8b1389_1, local_t2p_l20998_fe86c77d6a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20998_fe86c77d6a_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("event_3403")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20998_fe86c77d6a_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20998_fe86c77d6a_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20996_8b0672eb5d_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20997_8f6b8b1389_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_07cc1d9152(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_07cc1d9152, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_07cc1d9152), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value
