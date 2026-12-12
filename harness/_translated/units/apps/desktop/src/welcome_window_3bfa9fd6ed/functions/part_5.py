# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_45d3c6b36e = False
def fn_t2p_main_apps_desktop_src_welcome_window_45d3c6b36e(state):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_45d3c6b36e"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_45d3c6b36e, unit_27b754acc311
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_45d3c6b36e:
        from harness._translated.units.apps.desktop.src import welcome_api_25c3099369 as unit_27b754acc311
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_45d3c6b36e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_welcome_window_ca7bfb9a12 = False
def fn_t2p_main_apps_desktop_src_welcome_window_ca7bfb9a12(state, local_t2p_l20711_12e454f567_0, local_t2p_l20712_e565d31ba6_1, local_t2p_l20713_f8a094963d_2, local_t2p_l20714_8e3e237fe4_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ca7bfb9a12"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca7bfb9a12, unit_978244ecfe9e, unit_a28d0c353178, unit_e67739e3bc52
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca7bfb9a12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_c as unit_e67739e3bc52
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca7bfb9a12 = True
    with state._heap.frame(state, (local_t2p_l20711_12e454f567_0, local_t2p_l20712_e565d31ba6_1, local_t2p_l20713_f8a094963d_2, local_t2p_l20714_8e3e237fe4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20713_f8a094963d_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20714_8e3e237fe4_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l20715_0001980196_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l20715_0001980196_10.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell("@t2:async:4796:4801:parameterInput")
                            _roots.operands[-1].append(value_16)
                            value_17 = local_t2p_l20714_8e3e237fe4_3.get()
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
                            value_23 = local_t2p_l20715_0001980196_10.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("@t2:async:4803:4814:parameterInput")
                            _roots.operands[-1].append(value_25)
                            value_26 = local_t2p_l20714_8e3e237fe4_3.get()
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
                            value_32 = local_t2p_l20715_0001980196_10.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("event_4796")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("event")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(True)
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_33, value_34, value_35, value_36)
                        with _roots.heap.statement_context:
                            value_38 = local_t2p_l20715_0001980196_10.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell("id_4803")
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell("id")
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(True)
                            _roots.operands[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_39, value_40, value_41, value_42)
                        with _roots.heap.statement_context:
                            value_44 = local_t2p_l20715_0001980196_10.get()
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l20711_12e454f567_0.get()
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = local_t2p_l20712_e565d31ba6_1.get()
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            def value_50(capture0, capture1):
                                def invoke(argument2):
                                    return unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_92ad421f18(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_51 = capture0.get()
                                    value_52 = _Cell(value_51)
                                    value_53 = capture1.get()
                                    value_54 = _Cell(value_53)
                                    return value_50(value_52, value_54)
                                return _Function(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_92ad421f18, invoke, clone, state._function_code(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_92ad421f18), (state, capture0, capture1,))
                            value_55 = _roots.keep(value_50(value_47, value_49))
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_45, value_56)
                            _roots.operands[-1].append(value_57)
                            raise _Return(value_57)
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20716_7caad215c2_57 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_59 = local_t2p_l20715_0001980196_10.get()
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _roots.operands[-1].append(value_60)
                                    value_61 = local_t2p_l20716_7caad215c2_57.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_60, value_63)
                                with _roots.heap.statement_context:
                                    value_65 = local_t2p_l20715_0001980196_10.get()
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_0bbbff9ac6 = False
def fn_t2p_main_apps_desktop_src_welcome_window_0bbbff9ac6(state, local_t2p_l20837_ab33804519_0, local_t2p_l20838_0ea52dcd04_1, local_t2p_l20839_3d2a86ce87_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_0bbbff9ac6"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bbbff9ac6, unit_a28d0c353178, unit_e67739e3bc52
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bbbff9ac6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_c as unit_e67739e3bc52
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bbbff9ac6 = True
    with state._heap.frame(state, (local_t2p_l20837_ab33804519_0, local_t2p_l20838_0ea52dcd04_1, local_t2p_l20839_3d2a86ce87_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20839_3d2a86ce87_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20839_3d2a86ce87_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:4351:4365:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20839_3d2a86ce87_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20837_ab33804519_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20838_0ea52dcd04_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_12f600d36e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_12f600d36e, invoke, clone, state._function_code(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_12f600d36e), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_2ff568de51 = False
def fn_t2p_main_apps_desktop_src_welcome_window_2ff568de51(state, local_t2p_l20877_376481b074_0, local_t2p_l20878_8ca85a7011_1, local_t2p_l20879_69060cf1f5_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_2ff568de51"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_2ff568de51, unit_0e7b8e6c438b, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_2ff568de51:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_7 as unit_0e7b8e6c438b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_2ff568de51 = True
    with state._heap.frame(state, (local_t2p_l20877_376481b074_0, local_t2p_l20878_8ca85a7011_1, local_t2p_l20879_69060cf1f5_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20879_69060cf1f5_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("event_4229")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20879_69060cf1f5_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20879_69060cf1f5_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20877_376481b074_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20878_8ca85a7011_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_8a421f9c06(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_8a421f9c06, invoke, clone, state._function_code(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_8a421f9c06), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_3ac2857321 = False
def fn_t2p_main_apps_desktop_src_welcome_window_3ac2857321(state, local_t2p_l20961_1088749650_0, local_t2p_l20962_e16a34fa55_1, local_t2p_l20963_01832b1534_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_3ac2857321"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_3ac2857321, unit_0471400225de, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_3ac2857321:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_3ac2857321 = True
    with state._heap.frame(state, (local_t2p_l20961_1088749650_0, local_t2p_l20962_e16a34fa55_1, local_t2p_l20963_01832b1534_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20963_01832b1534_2.get()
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
                        value_10 = "desktop welcome: invalid analytics attributes"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l20964_ba92a54604_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l20964_ba92a54604_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_9, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20963_01832b1534_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20961_1088749650_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20962_e16a34fa55_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_99d2eca51f(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_99d2eca51f, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_99d2eca51f), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_bb205054f1 = False
def fn_t2p_main_apps_desktop_src_welcome_window_bb205054f1(state, local_t2p_l21024_52ee8e19cd_0, local_t2p_l21025_e811c4dc2e_1, local_t2p_l21026_e7ec6c6e0e_2, local_t2p_l21027_2cfb5edf6f_3, local_t2p_l21028_4b90748395_4, local_t2p_l21029_c81d930c92_5):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_bb205054f1"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_bb205054f1, unit_69df59563998, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_bb205054f1:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_a as unit_69df59563998
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_bb205054f1 = True
    with state._heap.frame(state, (local_t2p_l21024_52ee8e19cd_0, local_t2p_l21025_e811c4dc2e_1, local_t2p_l21026_e7ec6c6e0e_2, local_t2p_l21027_2cfb5edf6f_3, local_t2p_l21028_4b90748395_4, local_t2p_l21029_c81d930c92_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l21024_52ee8e19cd_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21025_e811c4dc2e_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21029_c81d930c92_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21026_e7ec6c6e0e_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l21027_2cfb5edf6f_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l21029_c81d930c92_5.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_191ea9ab83(state, value_8, value_10, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_f1b8e1b4cc = False
def fn_t2p_main_apps_desktop_src_welcome_window_f1b8e1b4cc(state, local_t2p_l21055_09aebccf0e_0, local_t2p_l21056_87352606cc_1, local_t2p_l21057_0d59e5fcc8_2, local_t2p_l21058_d6358c9e13_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_f1b8e1b4cc"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_f1b8e1b4cc, unit_232313f05355, unit_27b754acc311, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_ca9fd11e9478, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_f1b8e1b4cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src import welcome_api_25c3099369 as unit_27b754acc311
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_f1b8e1b4cc = True
    with state._heap.frame(state, (local_t2p_l21055_09aebccf0e_0, local_t2p_l21056_87352606cc_1, local_t2p_l21057_0d59e5fcc8_2, local_t2p_l21058_d6358c9e13_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21055_09aebccf0e_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_8)
                value_10 = _roots.keep(not (value_9))
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_11,))
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_13)
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_15)
                        raise _Return(value_15)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_16 = False
                            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                            local_t2p_l21059_edff2baf07_17 = _roots.bind(_Cell(value_17))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_19 = local_t2p_l21055_09aebccf0e_0.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = local_t2p_l21059_edff2baf07_17.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_20, value_23)
                        value_25 = local_t2p_l21059_edff2baf07_17.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _roots.keep(value_26)
                    value_28 = _roots.keep(value_27)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_29 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_32)
                                value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_30, value_31, value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell("analyticsEnabled")
                                _roots.operands[-1].append(value_35)
                                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_34, value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_40)
                                value_41 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_41)
                                value_42 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_39, value_40, value_41)
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell("analytics")
                                _roots.operands[-1].append(value_44)
                                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_43, value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_49)
                                value_50 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_50)
                                value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_48, value_49, value_50)
                                _roots.operands[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell("takeNotice")
                                _roots.operands[-1].append(value_53)
                                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_52, value_53)
                                _roots.operands[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _roots.operands[-1].append(value_57)
                                value_58 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_59)
                                value_60 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_57, value_58, value_59)
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = _Cell("saveApiKey")
                                _roots.operands[-1].append(value_62)
                                value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_61, value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_67)
                                value_68 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_68)
                                value_69 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_66, value_67, value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _roots.operands[-1].append(value_70)
                                value_71 = _Cell("skip")
                                _roots.operands[-1].append(value_71)
                                value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_70, value_71)
                                _roots.operands[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                                _roots.operands[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _roots.operands[-1].append(value_75)
                                value_76 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_76)
                                value_77 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_77)
                                value_78 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_75, value_76, value_77)
                                _roots.operands[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _roots.operands[-1].append(value_79)
                                value_80 = _Cell("start")
                                _roots.operands[-1].append(value_80)
                                value_81 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_79, value_80)
                                _roots.operands[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _roots.operands[-1].append(value_82)
                                value_83 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                                _roots.operands[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _roots.operands[-1].append(value_84)
                                value_85 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_85)
                                value_86 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_86)
                                value_87 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_84, value_85, value_86)
                                _roots.operands[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _roots.operands[-1].append(value_88)
                                value_89 = _Cell("cancel")
                                _roots.operands[-1].append(value_89)
                                value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_88, value_89)
                                _roots.operands[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _roots.operands[-1].append(value_91)
                                value_92 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                                _roots.operands[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _roots.operands[-1].append(value_93)
                                value_94 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_94)
                                value_95 = _Cell("WELCOME_IPC")
                                _roots.operands[-1].append(value_95)
                                value_96 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_93, value_94, value_95)
                                _roots.operands[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _roots.operands[-1].append(value_97)
                                value_98 = _Cell("copyLink")
                                _roots.operands[-1].append(value_98)
                                value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_97, value_98)
                                _roots.operands[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _roots.operands[-1].append(value_100)
                                value_101 = _roots.keep(_Vector([value_37, value_46, value_55, value_64, value_73, value_82, value_91, value_100], 8))
                                local_t2p_l21060_542864c61d_101 = _roots.bind(_Cell(value_101))
                            value_103 = _roots.keep(local_t2p_l21060_542864c61d_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        value_106 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_105)
                        _roots.operands[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _roots.operands[-1].append(value_107)
                        value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_107)
                        _roots.operands[-1].append(value_108)
                        local_t2p_l21061_9b281d6635_108 = _roots.bind(_Cell(value_108))
                    with _roots.heap.statement_context:
                        value_110 = local_t2p_l21061_9b281d6635_108.get()
                        _roots.operands[-1].append(value_110)
                        value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                        _roots.operands[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _roots.operands[-1].append(value_112)
                        value_113 = _Cell(0.0)
                        _roots.operands[-1].append(value_113)
                        value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_112, value_113)
                        local_t2p_l21062_f79e3ae315_114 = value_114
                    with _roots.heap.statement_context:
                        value_116 = _roots.keep(None)
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_118 = local_t2p_l21062_f79e3ae315_114
                                            value_119 = value_118 >= 0.0
                                            value_120 = value_119
                                        finally:
                                            _roots.heap.poll()
                                        if not value_120:
                                            break
                                        try:
                                            def value_121():
                                                nonlocal local_t2p_l21062_f79e3ae315_114
                                                with _roots.heap.statement_context:
                                                    value_122 = local_t2p_l21061_9b281d6635_108.get()
                                                    _roots.operands[-1].append(value_122)
                                                    value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                                                    _roots.operands[-1].append(value_123)
                                                    value_124 = _Cell(value_123)
                                                    _roots.operands[-1].append(value_124)
                                                    value_125 = local_t2p_l21062_f79e3ae315_114
                                                    value_126 = _Cell(value_125)
                                                    _roots.operands[-1].append(value_126)
                                                    value_127 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_124, value_126)
                                                    _roots.operands[-1].append(value_127)
                                                    value_128 = _Cell(value_127)
                                                    _roots.operands[-1].append(value_128)
                                                    value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, value_128)
                                                    local_t2p_l21063_29992bb4c5_129 = value_129
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_131 = _Cell("ipcMain")
                                                            _roots.operands[-1].append(value_131)
                                                            value_132 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_131)
                                                            _roots.operands[-1].append(value_132)
                                                            local_t2p_l21064_fc8e29cf5e_132 = _roots.bind(_Cell(value_132))
                                                        with _roots.heap.statement_context:
                                                            value_134 = local_t2p_l21064_fc8e29cf5e_132.get()
                                                            _roots.operands[-1].append(value_134)
                                                            value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                                                            _roots.operands[-1].append(value_135)
                                                            value_136 = _Cell(value_135)
                                                            _roots.operands[-1].append(value_136)
                                                            value_137 = "removeHandler"
                                                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_137,))
                                                            _roots.operands[-1].append(value_138)
                                                            value_139 = _Cell(value_138)
                                                            _roots.operands[-1].append(value_139)
                                                            value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_136, value_139)
                                                            _roots.operands[-1].append(value_140)
                                                            local_t2p_l21065_d9ea48ccf2_140 = _roots.bind(_Cell(value_140))
                                                        with _roots.heap.statement_context:
                                                            value_142 = local_t2p_l21064_fc8e29cf5e_132.get()
                                                            _roots.operands[-1].append(value_142)
                                                            value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                                                            _roots.operands[-1].append(value_143)
                                                            value_144 = _Cell(value_143)
                                                            _roots.operands[-1].append(value_144)
                                                            value_145 = local_t2p_l21065_d9ea48ccf2_140.get()
                                                            _roots.operands[-1].append(value_145)
                                                            value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                                                            _roots.operands[-1].append(value_146)
                                                            value_147 = _Cell(value_146)
                                                            _roots.operands[-1].append(value_147)
                                                            value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_144, value_147)
                                                            _roots.operands[-1].append(value_148)
                                                            local_t2p_l21066_274363e94d_148 = _roots.bind(_Cell(value_148))
                                                        value_150 = local_t2p_l21066_274363e94d_148.get()
                                                        _roots.operands[-1].append(value_150)
                                                        value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                                                        _roots.operands[-1].append(value_151)
                                                        value_152 = _Cell(value_151)
                                                        _roots.operands[-1].append(value_152)
                                                        value_153 = local_t2p_l21064_fc8e29cf5e_132.get()
                                                        _roots.operands[-1].append(value_153)
                                                        value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                                                        _roots.operands[-1].append(value_154)
                                                        value_155 = _Cell(value_154)
                                                        _roots.operands[-1].append(value_155)
                                                        value_156 = local_t2p_l21065_d9ea48ccf2_140.get()
                                                        _roots.operands[-1].append(value_156)
                                                        value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                                                        _roots.operands[-1].append(value_157)
                                                        value_158 = _Cell(value_157)
                                                        _roots.operands[-1].append(value_158)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_159 = local_t2p_l21063_29992bb4c5_129
                                                                value_160 = value_159
                                                                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_160,))
                                                                value_162 = _Cell(value_161)
                                                                value_163 = _Vector([value_162], 1)
                                                                local_t2p_l21067_dd94e81cea_163 = _roots.bind(_Cell(value_163))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_165 = _roots.keep(local_t2p_l21067_dd94e81cea_163)
                                                            value_166 = _roots.keep(value_165)
                                                        value_167 = _Cell(value_166)
                                                        _roots.operands[-1].append(value_167)
                                                        value_168 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_152, value_155, value_158, value_167)
                                                        _roots.operands[-1].append(value_168)
                                                        value_169 = _roots.keep(value_168)
                                            value_121()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_170():
                                                nonlocal local_t2p_l21062_f79e3ae315_114
                                                with _roots.heap.statement_context:
                                                    value_171 = local_t2p_l21061_9b281d6635_108.get()
                                                    _roots.operands[-1].append(value_171)
                                                    value_172 = _storage._copy_37f69ecb266d05(value_171, False)
                                                    _roots.operands[-1].append(value_172)
                                                    value_173 = _Cell(value_172)
                                                    _roots.operands[-1].append(value_173)
                                                    value_174 = local_t2p_l21062_f79e3ae315_114
                                                    value_175 = value_174 + 1.0
                                                    value_176 = _Cell(value_175)
                                                    _roots.operands[-1].append(value_176)
                                                    value_177 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_173, value_176)
                                                    local_t2p_l21062_f79e3ae315_114 = value_177
                                            value_170()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_117:
                                if value_117.type_key == "_exception_37f69ecb266d05":
                                    with _roots.heap.scope_context:
                                        local_t2p_l21068_4a8f90fc5b_177 = _roots.bind(_Cell(value_117.value))
                                        with _roots.heap.statement_context:
                                            value_179 = _roots.keep(None)
                                            try:
                                                try:
                                                    def value_181():
                                                        nonlocal local_t2p_l21062_f79e3ae315_114
                                                        with _roots.heap.statement_context:
                                                            value_182 = local_t2p_l21061_9b281d6635_108.get()
                                                            _roots.operands[-1].append(value_182)
                                                            value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                                                            _roots.operands[-1].append(value_183)
                                                            value_184 = _Cell(value_183)
                                                            _roots.operands[-1].append(value_184)
                                                            value_185 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_184)
                                                    value_181()
                                                except _Thrown as value_180:
                                                    if value_180.type_key == "_exception_37f69ecb266d05":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l21069_71fb959d52_185 = _roots.bind(_Cell(value_180.value))
                                                    else:
                                                        raise
                                            except BaseException as value_180:
                                                value_179 = value_180
                                            if not isinstance(value_179, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_179):
                                                        pass
                                                except BaseException as value_180:
                                                    value_179 = value_180
                                            if value_179 is not None:
                                                raise value_179
                                        with _roots.heap.statement_context:
                                            value_187 = local_t2p_l21068_4a8f90fc5b_177.get()
                                            _roots.operands[-1].append(value_187)
                                            value_188 = _storage._copy_37f69ecb266d05(value_187, False)
                                            _roots.operands[-1].append(value_188)
                                            raise _Thrown("_exception_37f69ecb266d05", value_188, True)
                                else:
                                    raise
                        except BaseException as value_117:
                            value_116 = value_117
                        if not isinstance(value_116, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_116):
                                    with _roots.heap.statement_context:
                                        value_189 = local_t2p_l21061_9b281d6635_108.get()
                                        _roots.operands[-1].append(value_189)
                                        value_190 = _storage._copy_37f69ecb266d05(value_189, False)
                                        _roots.operands[-1].append(value_190)
                                        value_191 = _Cell(value_190)
                                        _roots.operands[-1].append(value_191)
                                        value_192 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_191)
                            except BaseException as value_117:
                                value_116 = value_117
                        if value_116 is not None:
                            raise value_116
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_193 = _Cell("undefined")
                            _roots.operands[-1].append(value_193)
                            value_194 = _Cell(True)
                            _roots.operands[-1].append(value_194)
                            value_195 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_193, value_194)
                            _roots.operands[-1].append(value_195)
                            local_t2p_l21070_ce8445f531_195 = _roots.bind(_Cell(value_195))
                        with _roots.heap.statement_context:
                            value_197 = state.global_t2p_main_apps_desktop_src_welcome_window_9b4b2dcc0b.get()
                            _roots.operands[-1].append(value_197)
                            value_198 = _Cell(value_197)
                            _roots.operands[-1].append(value_198)
                            value_199 = local_t2p_l21070_ce8445f531_195.get()
                            _roots.operands[-1].append(value_199)
                            value_200 = _storage._copy_37f69ecb266d05(value_199, False)
                            _roots.operands[-1].append(value_200)
                            value_201 = _Cell(value_200)
                            _roots.operands[-1].append(value_201)
                            value_202 = _Cell(False)
                            _roots.operands[-1].append(value_202)
                            value_203 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_6230____2a6a03a496(state, value_198, value_201, value_202)
                        value_204 = local_t2p_l21070_ce8445f531_195.get()
                        _roots.operands[-1].append(value_204)
                        value_205 = _storage._copy_37f69ecb266d05(value_204, False)
                        _roots.operands[-1].append(value_205)
                        value_206 = _roots.keep(value_205)
                    value_207 = _roots.keep(value_206)
            with _roots.heap.statement_context:
                value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_208)
                raise _Return(value_208)
            return None
        except _Return as returned:
            return returned.value
