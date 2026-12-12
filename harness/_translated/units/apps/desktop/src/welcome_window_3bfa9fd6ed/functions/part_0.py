# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_70b97ae099 = False
def fn_t2p_main_apps_desktop_src_welcome_window_70b97ae099(state, local_t2p_l20514_70a722a866_0, local_t2p_l20515_184bd25a2a_1):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_70b97ae099"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_70b97ae099, unit_14f30558c94e, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_70b97ae099:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_6 as unit_14f30558c94e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_70b97ae099 = True
    with state._heap.frame(state, (local_t2p_l20514_70a722a866_0, local_t2p_l20515_184bd25a2a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20514_70a722a866_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20515_184bd25a2a_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l20516_b08370dc3a_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l20516_b08370dc3a_8.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell("@t2:async:2286:2307:parameterInput")
                            _roots.operands[-1].append(value_14)
                            value_15 = local_t2p_l20515_184bd25a2a_1.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_13, value_14, value_19)
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l20516_b08370dc3a_8.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell("@t2:async:2309:2338:parameterInput")
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l20515_184bd25a2a_1.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _roots.operands[-1].append(value_26)
                            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_22, value_23, value_28)
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l20516_b08370dc3a_8.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("locale_2286")
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("locale")
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(True)
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_31, value_32, value_33, value_34)
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l20516_b08370dc3a_8.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("operations_2309")
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("operations")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(True)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_37, value_38, value_39, value_40)
                        with _roots.heap.statement_context:
                            value_42 = local_t2p_l20516_b08370dc3a_8.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            def value_44():
                                def invoke(argument0):
                                    return unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_26ab6c56ae(state, _Cell(argument0))
                                def clone():
                                    return value_44()
                                return _Function(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_26ab6c56ae, invoke, clone, state._function_code(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_26ab6c56ae), (state, ))
                            value_45 = _roots.keep(value_44())
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_43, value_46)
                            _roots.operands[-1].append(value_47)
                            raise _Return(value_47)
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20517_bb3100cfb9_47 = _roots.bind(_Cell(value_11.value))
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l20516_b08370dc3a_8.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = local_t2p_l20517_bb3100cfb9_47.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _roots.operands[-1].append(value_53)
                                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_50, value_53)
                                with _roots.heap.statement_context:
                                    value_55 = local_t2p_l20516_b08370dc3a_8.get()
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_56)
                                    _roots.operands[-1].append(value_57)
                                    raise _Return(value_57)
                        else:
                            raise
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_7bec30bc62 = False
def fn_t2p_main_apps_desktop_src_welcome_window_7bec30bc62(state, local_t2p_l20574_6a8d4aa574_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_7bec30bc62"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_7bec30bc62, unit_a28d0c353178, unit_b2bd8b789688, unit_e67739e3bc52
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_7bec30bc62:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_c as unit_e67739e3bc52
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_7bec30bc62 = True
    with state._heap.frame(state, (local_t2p_l20574_6a8d4aa574_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20574_6a8d4aa574_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_294414204f(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_294414204f, invoke, clone, state._function_code(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_294414204f), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_3, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l20574_6a8d4aa574_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_2ab3fe119e(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_2ab3fe119e, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_2ab3fe119e), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_f879f791fd = False
def fn_t2p_main_apps_desktop_src_welcome_window_f879f791fd(state, local_t2p_l20640_c1ed8955ea_0, local_t2p_l20641_d7746e5123_1, local_t2p_l20642_2141d4fab1_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_f879f791fd"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_f879f791fd, unit_0471400225de, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_f879f791fd:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_f879f791fd = True
    with state._heap.frame(state, (local_t2p_l20640_c1ed8955ea_0, local_t2p_l20641_d7746e5123_1, local_t2p_l20642_2141d4fab1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20642_2141d4fab1_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20640_c1ed8955ea_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20641_d7746e5123_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_d560dde7a4(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_d560dde7a4, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_d560dde7a4), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_ad500b8166 = False
def fn_t2p_main_apps_desktop_src_welcome_window_ad500b8166(state, local_t2p_l20646_310464626b_0, local_t2p_l20647_c3075d3ff2_1, local_t2p_l20648_61f040319e_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ad500b8166"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ad500b8166, unit_0df8c66bf139, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ad500b8166:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_4 as unit_0df8c66bf139
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ad500b8166 = True
    with state._heap.frame(state, (local_t2p_l20646_310464626b_0, local_t2p_l20647_c3075d3ff2_1, local_t2p_l20648_61f040319e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20648_61f040319e_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20648_61f040319e_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:5045:5056:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20648_61f040319e_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20646_310464626b_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20647_c3075d3ff2_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_f6c0abd057(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_f6c0abd057, invoke, clone, state._function_code(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_f6c0abd057), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_1978a4deae = False
def fn_t2p_main_apps_desktop_src_welcome_window_1978a4deae(state, local_t2p_l20669_5a3f2691d7_0, local_t2p_l20670_9db7418f06_1, local_t2p_l20671_fca3d5f53a_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_1978a4deae"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_1978a4deae, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_1978a4deae:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_1978a4deae = True
    with state._heap.frame(state, (local_t2p_l20669_5a3f2691d7_0, local_t2p_l20670_9db7418f06_1, local_t2p_l20671_fca3d5f53a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20671_fca3d5f53a_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20671_fca3d5f53a_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_910841f543 = False
def fn_t2p_main_apps_desktop_src_welcome_window_910841f543(state, local_t2p_l20728_ae205b86b1_0, local_t2p_l20729_140d01be62_1, local_t2p_l20730_f5d952be2a_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_910841f543"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_910841f543, unit_0471400225de, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_910841f543:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_910841f543 = True
    with state._heap.frame(state, (local_t2p_l20728_ae205b86b1_0, local_t2p_l20729_140d01be62_1, local_t2p_l20730_f5d952be2a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20730_f5d952be2a_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l20728_ae205b86b1_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l20731_7e81322fa4_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20731_7e81322fa4_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "startSignIn"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l20732_1972915e28_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20731_7e81322fa4_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l20732_1972915e28_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l20733_68f00f24c7_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l20733_68f00f24c7_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l20731_7e81322fa4_8.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l20732_1972915e28_16.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = _Vector([], 0)
                            local_t2p_l20734_e57385f6f7_35 = _roots.bind(_Cell(value_35))
                        finally:
                            _roots.heap.poll()
                        value_37 = _roots.keep(local_t2p_l20734_e57385f6f7_35)
                        value_38 = _roots.keep(value_37)
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_28, value_31, value_34, value_39)
                    _roots.operands[-1].append(value_40)
                    value_41 = _roots.keep(value_40)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_42)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l20730_f5d952be2a_2.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l20728_ae205b86b1_0.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l20729_140d01be62_1.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                def value_50(capture0, capture1):
                    def invoke(argument2):
                        return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_4a11ee3449(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        return value_50(value_52, value_54)
                    return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_4a11ee3449, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_4a11ee3449), (state, capture0, capture1,))
                value_55 = _roots.keep(value_50(value_47, value_49))
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_45, value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_a2e2e54a8c = False
def fn_t2p_main_apps_desktop_src_welcome_window_a2e2e54a8c(state, local_t2p_l20735_6e5d7f7950_0, local_t2p_l20736_ad3c4a319e_1, local_t2p_l20737_f9c6827764_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_a2e2e54a8c"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_a2e2e54a8c, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_a2e2e54a8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_a2e2e54a8c = True
    with state._heap.frame(state, (local_t2p_l20735_6e5d7f7950_0, local_t2p_l20736_ad3c4a319e_1, local_t2p_l20737_f9c6827764_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20736_ad3c4a319e_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20737_f9c6827764_2.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("event_4684")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_14], 1))
                        local_t2p_l20738_d6b70b2156_15 = _roots.bind(_Cell(value_15))
                    value_17 = _roots.keep(local_t2p_l20738_d6b70b2156_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("assertSender")
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(True)
                _roots.operands[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_7, value_9, value_19, value_20, value_21)
                _roots.operands[-1].append(value_22)
            with _roots.heap.statement_context:
                value_23 = local_t2p_l20737_f9c6827764_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20735_6e5d7f7950_0.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20736_ad3c4a319e_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_main_apps_desktop_src_welcome_window_910841f543(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        return value_29(value_31, value_33)
                    return _Function(fn_t2p_main_apps_desktop_src_welcome_window_910841f543, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_welcome_window_910841f543), (state, capture0, capture1,))
                value_34 = _roots.keep(value_29(value_26, value_28))
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_ab6e459522 = False
def fn_t2p_main_apps_desktop_src_welcome_window_ab6e459522(state, local_t2p_l20779_d5a5272bd5_0, local_t2p_l20780_2799f5af4c_1, local_t2p_l20781_3f217e9873_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ab6e459522"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ab6e459522, unit_803c31a50557, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ab6e459522:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_3 as unit_803c31a50557
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ab6e459522 = True
    with state._heap.frame(state, (local_t2p_l20779_d5a5272bd5_0, local_t2p_l20780_2799f5af4c_1, local_t2p_l20781_3f217e9873_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20781_3f217e9873_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("event_4572")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20781_3f217e9873_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20781_3f217e9873_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20779_d5a5272bd5_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20780_2799f5af4c_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_e30146f78d(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_e30146f78d, invoke, clone, state._function_code(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_e30146f78d), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_ff31ba6f96 = False
def fn_t2p_main_apps_desktop_src_welcome_window_ff31ba6f96(state, local_t2p_l20863_f9c92c4c6d_0, local_t2p_l20864_fccc4feea3_1, local_t2p_l20865_9d96547bd7_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ff31ba6f96"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ff31ba6f96, unit_232313f05355, unit_803c31a50557, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ff31ba6f96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_3 as unit_803c31a50557
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ff31ba6f96 = True
    with state._heap.frame(state, (local_t2p_l20863_f9c92c4c6d_0, local_t2p_l20864_fccc4feea3_1, local_t2p_l20865_9d96547bd7_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20865_9d96547bd7_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l20863_f9c92c4c6d_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l20866_8ff0aa880f_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20866_8ff0aa880f_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "takeNotice"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l20867_a626622d66_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20866_8ff0aa880f_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l20867_a626622d66_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l20868_45535e750a_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l20868_45535e750a_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l20866_8ff0aa880f_8.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l20867_a626622d66_16.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = _Vector([], 0)
                            local_t2p_l20869_f73a8c3c88_35 = _roots.bind(_Cell(value_35))
                        finally:
                            _roots.heap.poll()
                        value_37 = _roots.keep(local_t2p_l20869_f73a8c3c88_35)
                        value_38 = _roots.keep(value_37)
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_28, value_31, value_34, value_39)
                    _roots.operands[-1].append(value_40)
                    value_41 = _roots.keep(value_40)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_42)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l20865_9d96547bd7_2.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l20863_f9c92c4c6d_0.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l20864_fccc4feea3_1.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                def value_50(capture0, capture1):
                    def invoke(argument2):
                        return unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_bfbfff21b7(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        return value_50(value_52, value_54)
                    return _Function(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_bfbfff21b7, invoke, clone, state._function_code(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_bfbfff21b7), (state, capture0, capture1,))
                value_55 = _roots.keep(value_50(value_47, value_49))
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_45, value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_4109285ad0 = False
def fn_t2p_main_apps_desktop_src_welcome_window_4109285ad0(state, local_t2p_l20944_1abfab56e8_0, local_t2p_l20945_32e1c002ff_1, local_t2p_l20946_8e4d5e0c44_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_4109285ad0"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_4109285ad0, unit_978244ecfe9e, unit_a28d0c353178, unit_a904260255fe, unit_b2bd8b789688
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_4109285ad0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_b as unit_a904260255fe
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_4109285ad0 = True
    with state._heap.frame(state, (local_t2p_l20944_1abfab56e8_0, local_t2p_l20945_32e1c002ff_1, local_t2p_l20946_8e4d5e0c44_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20946_8e4d5e0c44_2.get()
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
                        value_9 = local_t2p_l20946_8e4d5e0c44_2.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l20944_1abfab56e8_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l20945_32e1c002ff_1.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_3140c4810b(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_3140c4810b, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_3140c4810b), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_21)
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l20946_8e4d5e0c44_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l20944_1abfab56e8_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l20945_32e1c002ff_1.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_9ff2420e21(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_9ff2420e21, invoke, clone, state._function_code(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_9ff2420e21), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_07cc1d9152 = False
def fn_t2p_main_apps_desktop_src_welcome_window_07cc1d9152(state, local_t2p_l20993_0251ff2b4f_0, local_t2p_l20994_89ce191da8_1, local_t2p_l20995_c10fe824da_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_07cc1d9152"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_07cc1d9152, unit_14f30558c94e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_07cc1d9152:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_6 as unit_14f30558c94e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_07cc1d9152 = True
    with state._heap.frame(state, (local_t2p_l20993_0251ff2b4f_0, local_t2p_l20994_89ce191da8_1, local_t2p_l20995_c10fe824da_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20995_c10fe824da_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20995_c10fe824da_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:3410:3428:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20995_c10fe824da_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20993_0251ff2b4f_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20994_89ce191da8_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_09bc71cd62(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_09bc71cd62, invoke, clone, state._function_code(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_09bc71cd62), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_82872e198d = False
def fn_t2p_main_apps_desktop_src_welcome_window_82872e198d(state, local_t2p_l21036_307894c66f_0, local_t2p_l21037_ddef61a897_1, local_t2p_l21038_e02c42636b_2, local_t2p_l21039_e5f7337111_3, local_t2p_l21040_cad23ac350_4, local_t2p_l21041_ae1f38f416_5):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_82872e198d"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_82872e198d, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_82872e198d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_82872e198d = True
    with state._heap.frame(state, (local_t2p_l21036_307894c66f_0, local_t2p_l21037_ddef61a897_1, local_t2p_l21038_e02c42636b_2, local_t2p_l21039_e5f7337111_3, local_t2p_l21040_cad23ac350_4, local_t2p_l21041_ae1f38f416_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_7 = local_t2p_l21037_ddef61a897_1.get()
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _roots.operands[-1].append(value_8)
                                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_8)
                                _roots.operands[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _roots.operands[-1].append(value_10)
                                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_10)
                                value_12 = _roots.keep(not (value_11))
                                value_13 = value_12
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_13,))
                                _roots.operands[-1].append(value_14)
                                local_t2p_l21042_8f552adec8_14 = _roots.bind(_Cell(value_14))
                            value_16 = local_t2p_l21042_8f552adec8_14.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_18)
                            if value_19:
                                value_21 = local_t2p_l21042_8f552adec8_14.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                _roots.operands[-1].append(value_22)
                                value_20 = value_22
                            else:
                                value_23 = local_t2p_l21041_ae1f38f416_5.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell("sender")
                                _roots.operands[-1].append(value_26)
                                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_25, value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = local_t2p_l21036_307894c66f_0.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell("webContents")
                                _roots.operands[-1].append(value_33)
                                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_32, value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_28, value_35)
                                value_37 = _roots.keep(not (value_36))
                                value_38 = value_37
                                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_38,))
                                _roots.operands[-1].append(value_39)
                                value_20 = value_39
                            value_40 = _roots.keep(value_20)
                        local_t2p_l21043_c62ffa328b_40 = _roots.bind(_Cell(value_40))
                    value_42 = local_t2p_l21043_c62ffa328b_40.get()
                    _roots.operands[-1].append(value_42)
                    value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                    _roots.operands[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _roots.operands[-1].append(value_44)
                    value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_44)
                    if value_45:
                        value_47 = local_t2p_l21043_c62ffa328b_40.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        _roots.operands[-1].append(value_48)
                        value_46 = value_48
                    else:
                        value_49 = local_t2p_l21041_ae1f38f416_5.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell("senderFrame")
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_51, value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l21036_307894c66f_0.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell("webContents")
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_58, value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell("mainFrame")
                        _roots.operands[-1].append(value_62)
                        value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_61, value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_54, value_64)
                        value_66 = _roots.keep(not (value_65))
                        value_67 = value_66
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_67,))
                        _roots.operands[-1].append(value_68)
                        value_46 = value_68
                    value_69 = _roots.keep(value_46)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_70)
                if value_71:
                    with _roots.heap.statement_context:
                        value_72 = _Cell("Error")
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(True)
                        _roots.operands[-1].append(value_73)
                        value_74 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_72, value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = "desktop welcome: rejected action from an unowned frame"
                                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_76,))
                                value_78 = _Cell(value_77)
                                value_79 = _Vector([value_78], 1)
                                local_t2p_l21044_7843802e36_79 = _roots.bind(_Cell(value_79))
                            finally:
                                _roots.heap.poll()
                            value_81 = _roots.keep(local_t2p_l21044_7843802e36_79)
                            value_82 = _roots.keep(value_81)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_75, value_83)
                        _roots.operands[-1].append(value_84)
                        raise _Thrown("_exception_37f69ecb266d05", value_84, True)
                else:
                    pass
            with _roots.heap.statement_context:
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_85)
                raise _Return(value_85)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_d5484abed6 = False
def fn_t2p_main_apps_desktop_src_welcome_window_d5484abed6(state, local_t2p_l21051_2c3fd2b09e_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_d5484abed6"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_d5484abed6, unit_6cc3b33a9887, unit_724c510fddfa, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_d5484abed6:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_9 as unit_6cc3b33a9887
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_d5484abed6 = True
    with state._heap.frame(state, (local_t2p_l21051_2c3fd2b09e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21051_2c3fd2b09e_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(1.0)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21051_2c3fd2b09e_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("window_2439")
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l21051_2c3fd2b09e_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("active_2509")
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_609ab8c7e5(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_19(value_21, value_23)
                    return _Function(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_609ab8c7e5, invoke, clone, state._function_code(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_609ab8c7e5), (state, capture0, capture1,))
                value_24 = _roots.keep(value_19(value_13, value_18))
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_4, value_5, value_6, value_7, value_8, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_27)
            with _roots.heap.statement_context:
                value_29 = local_t2p_l21051_2c3fd2b09e_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                def value_31():
                    def invoke(argument0):
                        return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_1a3da6a875(state, _Cell(argument0))
                    def clone():
                        return value_31()
                    return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_1a3da6a875, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_1a3da6a875), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_30, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_1cd1e1030a = False
def fn_t2p_main_apps_desktop_src_welcome_window_1cd1e1030a(state, local_t2p_l21079_d73b59882f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_1cd1e1030a"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_1cd1e1030a, unit_8bbb157562b1, unit_a28d0c353178, unit_ca9fd11e9478, unit_d79bc5f7d0bd, unit_f1a2a2acaf48, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_1cd1e1030a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_1cd1e1030a = True
    with state._heap.frame(state, (local_t2p_l21079_d73b59882f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = state.global_t2p_main_apps_desktop_src_welcome_window_9b4b2dcc0b.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("disposeActiveHandlers")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l21080_400bbf4540_5 = _roots.bind(_Cell(value_5))
                    value_7 = local_t2p_l21080_400bbf4540_5.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 0
                    value_10 = value_9
                    if not value_9:
                        value_11 = local_t2p_l21080_400bbf4540_5.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                        value_13 = value_12 == 1
                        value_10 = value_13
                    if value_10:
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_15)
                        value_14 = value_15
                    else:
                        value_16 = local_t2p_l21080_400bbf4540_5.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = _Vector([], 0)
                                local_t2p_l21081_3b9ec445fe_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l21081_3b9ec445fe_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell("disposeActiveHandlers")
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(True)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_18, value_20, value_25, value_26, value_27)
                        _roots.operands[-1].append(value_28)
                        value_14 = value_28
                    value_29 = _roots.keep(value_14)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l21079_d73b59882f_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32():
                    def invoke(argument0):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_08de758027(state, _Cell(argument0))
                    def clone():
                        return value_32()
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_08de758027, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_08de758027), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_31, value_34)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_c12ce603b7 = False
def fn_t2p_main_apps_desktop_src_welcome_window_c12ce603b7(state, local_t2p_l21095_47e3ccf712_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_c12ce603b7"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_c12ce603b7, unit_22bad05d0f60, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_c12ce603b7:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_8 as unit_22bad05d0f60
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_c12ce603b7 = True
    with state._heap.frame(state, (local_t2p_l21095_47e3ccf712_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21095_47e3ccf712_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("locale_2286")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21095_47e3ccf712_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21095_47e3ccf712_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_7d4a8066e7(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_7d4a8066e7, invoke, clone, state._function_code(unit_22bad05d0f60.fn_t2p_main_apps_desktop_src_welcome_window_7d4a8066e7), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value
