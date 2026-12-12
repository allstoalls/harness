# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_dcde60cd67 = False
def fn_t2p_main_apps_desktop_src_welcome_window_dcde60cd67(state, local_t2p_l20559_aa81167df5_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_dcde60cd67"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_dcde60cd67, unit_14f30558c94e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_dcde60cd67:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_6 as unit_14f30558c94e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_dcde60cd67 = True
    with state._heap.frame(state, (local_t2p_l20559_aa81167df5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20559_aa81167df5_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_0bb9fc7275(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_0bb9fc7275, invoke, clone, state._function_code(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_0bb9fc7275), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_3, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_c81f04b7f1 = False
def fn_t2p_main_apps_desktop_src_welcome_window_c81f04b7f1(state, local_t2p_l20630_1c5261e299_0, local_t2p_l20631_a6d2a2e9c5_1, local_t2p_l20632_d10cb38e4f_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_c81f04b7f1"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_c81f04b7f1, unit_6cc3b33a9887, unit_724c510fddfa, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_c81f04b7f1:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_9 as unit_6cc3b33a9887
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_c81f04b7f1 = True
    with state._heap.frame(state, (local_t2p_l20630_1c5261e299_0, local_t2p_l20631_a6d2a2e9c5_1, local_t2p_l20632_d10cb38e4f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20632_d10cb38e4f_2.get()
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
                        value_9 = local_t2p_l20632_d10cb38e4f_2.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l20630_1c5261e299_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l20631_a6d2a2e9c5_1.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_62a82590c1(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_62a82590c1, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_62a82590c1), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_21)
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l20632_d10cb38e4f_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l20630_1c5261e299_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l20631_a6d2a2e9c5_1.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_3af3e449cd(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_3af3e449cd, invoke, clone, state._function_code(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_3af3e449cd), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_76626fb41f = False
def fn_t2p_main_apps_desktop_src_welcome_window_76626fb41f(state, local_t2p_l20655_72484479c2_0, local_t2p_l20656_2a7f7ccfe9_1, local_t2p_l20657_b2824b23fb_2, local_t2p_l20658_7bebe82f63_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_76626fb41f"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_76626fb41f, unit_724c510fddfa, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_76626fb41f:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_76626fb41f = True
    with state._heap.frame(state, (local_t2p_l20655_72484479c2_0, local_t2p_l20656_2a7f7ccfe9_1, local_t2p_l20657_b2824b23fb_2, local_t2p_l20658_7bebe82f63_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20657_b2824b23fb_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20658_7bebe82f63_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l20659_4b44b5033f_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l20659_4b44b5033f_10.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell("@t2:async:5038:5043:parameterInput")
                            _roots.operands[-1].append(value_16)
                            value_17 = local_t2p_l20658_7bebe82f63_3.get()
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
                            value_23 = local_t2p_l20659_4b44b5033f_10.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("@t2:async:5045:5056:parameterInput")
                            _roots.operands[-1].append(value_25)
                            value_26 = local_t2p_l20658_7bebe82f63_3.get()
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
                            value_32 = local_t2p_l20659_4b44b5033f_10.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("event_5038")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("event")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(True)
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_33, value_34, value_35, value_36)
                        with _roots.heap.statement_context:
                            value_38 = local_t2p_l20659_4b44b5033f_10.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell("id_5045")
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell("id")
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(True)
                            _roots.operands[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_39, value_40, value_41, value_42)
                        with _roots.heap.statement_context:
                            value_44 = local_t2p_l20659_4b44b5033f_10.get()
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l20655_72484479c2_0.get()
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = local_t2p_l20656_2a7f7ccfe9_1.get()
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            def value_50(capture0, capture1):
                                def invoke(argument2):
                                    return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_ec3a529561(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_51 = capture0.get()
                                    value_52 = _Cell(value_51)
                                    value_53 = capture1.get()
                                    value_54 = _Cell(value_53)
                                    return value_50(value_52, value_54)
                                return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_ec3a529561, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_ec3a529561), (state, capture0, capture1,))
                            value_55 = _roots.keep(value_50(value_47, value_49))
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_45, value_56)
                            _roots.operands[-1].append(value_57)
                            raise _Return(value_57)
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20660_7fbcf11d3c_57 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_59 = local_t2p_l20659_4b44b5033f_10.get()
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _roots.operands[-1].append(value_60)
                                    value_61 = local_t2p_l20660_7fbcf11d3c_57.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_60, value_63)
                                with _roots.heap.statement_context:
                                    value_65 = local_t2p_l20659_4b44b5033f_10.get()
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_754545bb49 = False
def fn_t2p_main_apps_desktop_src_welcome_window_754545bb49(state, local_t2p_l20981_a9c508c569_0, local_t2p_l20982_a84b15e36b_1, local_t2p_l20983_8c8c969eea_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_754545bb49"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_754545bb49, unit_0df8c66bf139, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_754545bb49:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_4 as unit_0df8c66bf139
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_754545bb49 = True
    with state._heap.frame(state, (local_t2p_l20981_a9c508c569_0, local_t2p_l20982_a84b15e36b_1, local_t2p_l20983_8c8c969eea_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20983_8c8c969eea_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20981_a9c508c569_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20982_a84b15e36b_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_b5ec6014ba(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_b5ec6014ba, invoke, clone, state._function_code(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_b5ec6014ba), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_e6bc60ee66 = False
def fn_t2p_main_apps_desktop_src_welcome_window_e6bc60ee66(state, local_t2p_l21083_4ba45956ea_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_e6bc60ee66"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_e6bc60ee66, unit_0e7b8e6c438b, unit_a28d0c353178, unit_de618a50001c, unit_edcfcb5b6843
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_e6bc60ee66:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_7 as unit_0e7b8e6c438b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_e6bc60ee66 = True
    with state._heap.frame(state, (local_t2p_l21083_4ba45956ea_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21083_4ba45956ea_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("BrowserWindow")
                _roots.operands[-1].append(value_4)
                value_5 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l21083_4ba45956ea_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("options_2374")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_11], 1))
                        local_t2p_l21084_51a4f08bec_12 = _roots.bind(_Cell(value_12))
                    value_14 = _roots.keep(local_t2p_l21084_51a4f08bec_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_6, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l21083_4ba45956ea_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                def value_22():
                    def invoke(argument0):
                        return unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_ccc9702dc3(state, _Cell(argument0))
                    def clone():
                        return value_22()
                    return _Function(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_ccc9702dc3, invoke, clone, state._function_code(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_ccc9702dc3), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_21, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_96288bc30f = False
def fn_t2p_main_apps_desktop_src_welcome_window_96288bc30f(state, local_t2p_l21085_d8fc888125_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_96288bc30f"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_96288bc30f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_96288bc30f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_96288bc30f = True
    with state._heap.frame(state, (local_t2p_l21085_d8fc888125_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21085_d8fc888125_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("options_2374")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21085_d8fc888125_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21085_d8fc888125_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_welcome_window_e6bc60ee66(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_welcome_window_e6bc60ee66, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_welcome_window_e6bc60ee66), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_7d4a8066e7 = False
def fn_t2p_main_apps_desktop_src_welcome_window_7d4a8066e7(state, local_t2p_l21094_0f1439b1d0_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_7d4a8066e7"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_7d4a8066e7, unit_a28d0c353178, unit_f1a2a2acaf48
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_7d4a8066e7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_7d4a8066e7 = True
    with state._heap.frame(state, (local_t2p_l21094_0f1439b1d0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21094_0f1439b1d0_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l21094_0f1439b1d0_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:2309:2338:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21094_0f1439b1d0_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_5f1d25818a(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_5f1d25818a, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_5f1d25818a), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value
