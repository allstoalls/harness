# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_ca45b8427e = False
def fn_t2p_main_apps_desktop_src_welcome_window_ca45b8427e(state):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ca45b8427e"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca45b8427e, unit_27b754acc311
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca45b8427e:
        from harness._translated.units.apps.desktop.src import welcome_api_25c3099369 as unit_27b754acc311
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca45b8427e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l20518_39191710a8_3 = _roots.bind(_Cell(value_3))
            finally:
                _roots.heap.poll()
            try:
                value_5 = local_t2p_l20518_39191710a8_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_22ea2e26d0 = False
def fn_t2p_main_apps_desktop_src_welcome_window_22ea2e26d0(state):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_22ea2e26d0"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_22ea2e26d0, unit_41ac5c69043b, unit_5f1acd6a945c
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_22ea2e26d0:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_5 as unit_41ac5c69043b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_22ea2e26d0 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("WELCOME_IPC")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("./welcome-api.ts")
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_45d3c6b36e(state)
                    def clone():
                        return value_3()
                    return _Function(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_45d3c6b36e, invoke, clone, state._function_code(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_45d3c6b36e), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_1, value_2, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(_Vector([value_7], 1))
                local_t2p_l20520_ed9e43edf0_8 = _roots.bind(_Cell(value_8))
            try:
                value_10 = local_t2p_l20520_ed9e43edf0_8
                _roots.operands[0].append(value_10)
                return value_10
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_0bef285ea4 = False
def fn_t2p_main_apps_desktop_src_welcome_window_0bef285ea4(state, local_t2p_l20782_4d7da32066_0, local_t2p_l20783_1c41f2edf6_1, local_t2p_l20784_37ea26d39e_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_0bef285ea4"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bef285ea4, unit_86e89513907c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bef285ea4:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bef285ea4 = True
    with state._heap.frame(state, (local_t2p_l20782_4d7da32066_0, local_t2p_l20783_1c41f2edf6_1, local_t2p_l20784_37ea26d39e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20784_37ea26d39e_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20784_37ea26d39e_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:4572:4577:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20784_37ea26d39e_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20782_4d7da32066_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20783_1c41f2edf6_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_ab6e459522(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_ab6e459522, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_ab6e459522), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_8a421f9c06 = False
def fn_t2p_main_apps_desktop_src_welcome_window_8a421f9c06(state, local_t2p_l20874_254c8828d0_0, local_t2p_l20875_675d2e8aa5_1, local_t2p_l20876_ae54e0e078_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_8a421f9c06"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_8a421f9c06, unit_0471400225de, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_8a421f9c06:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_8a421f9c06 = True
    with state._heap.frame(state, (local_t2p_l20874_254c8828d0_0, local_t2p_l20875_675d2e8aa5_1, local_t2p_l20876_ae54e0e078_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20876_ae54e0e078_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20874_254c8828d0_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20875_675d2e8aa5_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_6316c56793(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_6316c56793, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_6316c56793), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_ea3fbef742 = False
def fn_t2p_main_apps_desktop_src_welcome_window_ea3fbef742(state, local_t2p_l21030_dd90ccdad4_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ea3fbef742"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ea3fbef742, unit_232313f05355, unit_27b754acc311, unit_41ac5c69043b, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f1a2a2acaf48, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ea3fbef742:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src import welcome_api_25c3099369 as unit_27b754acc311
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_5 as unit_41ac5c69043b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ea3fbef742 = True
    with state._heap.frame(state, (local_t2p_l21030_dd90ccdad4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("ipcMain")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l21031_d5c5863d8d_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l21031_d5c5863d8d_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = "handle"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_8,))
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_7, value_10)
                        _roots.operands[-1].append(value_11)
                        local_t2p_l21032_60c16fd3b5_11 = _roots.bind(_Cell(value_11))
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l21031_d5c5863d8d_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l21032_60c16fd3b5_11.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_15, value_18)
                        _roots.operands[-1].append(value_19)
                        local_t2p_l21033_eab46b1072_19 = _roots.bind(_Cell(value_19))
                    value_21 = local_t2p_l21033_eab46b1072_19.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = local_t2p_l21031_d5c5863d8d_3.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l21032_60c16fd3b5_11.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_30 = state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_33)
                            value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_31, value_32, value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("analyticsEnabled")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(1.0)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell("(event) => {\n    assertSender(event)\n    return operations.analyticsEnabled()\n  }")
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(False)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(True)
                            _roots.operands[-1].append(value_43)
                            value_44 = local_t2p_l21030_dd90ccdad4_0.get()
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell("operations_2309")
                            _roots.operands[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_45, value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = local_t2p_l21030_dd90ccdad4_0.get()
                            _roots.operands[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _roots.operands[-1].append(value_50)
                            value_51 = _Cell("assertSender_2970")
                            _roots.operands[-1].append(value_51)
                            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_50, value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _roots.operands[-1].append(value_53)
                            def value_54(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_bb205054f1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_55 = capture0.get()
                                    value_56 = _Cell(value_55)
                                    value_57 = capture1.get()
                                    value_58 = _Cell(value_57)
                                    return value_54(value_56, value_58)
                                return _Function(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_bb205054f1, invoke, clone, state._function_code(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_bb205054f1), (state, capture0, capture1,))
                            value_59 = _roots.keep(value_54(value_48, value_53))
                            value_60 = _Cell(value_59)
                            _roots.operands[-1].append(value_60)
                            value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_39, value_40, value_41, value_42, value_43, value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _roots.operands[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_38, value_62], 2))
                            local_t2p_l21034_f088470e83_63 = _roots.bind(_Cell(value_63))
                        value_65 = _roots.keep(local_t2p_l21034_f088470e83_63)
                        value_66 = _roots.keep(value_65)
                    value_67 = _Cell(value_66)
                    _roots.operands[-1].append(value_67)
                    value_68 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_23, value_26, value_29, value_67)
                    _roots.operands[-1].append(value_68)
                    value_69 = _roots.keep(value_68)
            with _roots.heap.statement_context:
                value_70 = local_t2p_l21030_dd90ccdad4_0.get()
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                def value_72():
                    def invoke(argument0):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_67b2317c8e(state, _Cell(argument0))
                    def clone():
                        return value_72()
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_67b2317c8e, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_67b2317c8e), (state, ))
                value_73 = _roots.keep(value_72())
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_71, value_74)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_1e3f72eb8c = False
def fn_t2p_main_apps_desktop_src_welcome_window_1e3f72eb8c(state, local_t2p_l21076_070aa38225_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_1e3f72eb8c"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_1e3f72eb8c, unit_724c510fddfa, unit_803c31a50557, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_1e3f72eb8c:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_3 as unit_803c31a50557
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_1e3f72eb8c = True
    with state._heap.frame(state, (local_t2p_l21076_070aa38225_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21076_070aa38225_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21076_070aa38225_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("active_2509")
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_da85813ca6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        return value_14(value_16)
                    return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_da85813ca6, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_da85813ca6), (state, capture0,))
                value_17 = _roots.keep(value_14(value_13))
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_4, value_5, value_6, value_7, value_8, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l21076_070aa38225_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24():
                    def invoke(argument0):
                        return unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_f4ed6c3c93(state, _Cell(argument0))
                    def clone():
                        return value_24()
                    return _Function(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_f4ed6c3c93, invoke, clone, state._function_code(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_f4ed6c3c93), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_23, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_ccc9702dc3 = False
def fn_t2p_main_apps_desktop_src_welcome_window_ccc9702dc3(state, local_t2p_l21082_a2d7682526_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ccc9702dc3"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ccc9702dc3, unit_86e89513907c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ccc9702dc3:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ccc9702dc3 = True
    with state._heap.frame(state, (local_t2p_l21082_a2d7682526_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21082_a2d7682526_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("window_2439")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21082_a2d7682526_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21082_a2d7682526_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_1cd1e1030a(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_1cd1e1030a, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_1cd1e1030a), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_b3cc1c83e2 = False
def fn_t2p_main_apps_desktop_src_welcome_window_b3cc1c83e2(state, local_t2p_l21092_2e5dbfeac5_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_b3cc1c83e2"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_b3cc1c83e2, unit_6cc3b33a9887, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_b3cc1c83e2:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_9 as unit_6cc3b33a9887
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_b3cc1c83e2 = True
    with state._heap.frame(state, (local_t2p_l21092_2e5dbfeac5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21092_2e5dbfeac5_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("options_2374")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("options")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l21092_2e5dbfeac5_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("window_2439")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("window")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(False)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_9, value_10, value_11, value_12)
            with _roots.heap.statement_context:
                value_14 = local_t2p_l21092_2e5dbfeac5_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("active_2509")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("active")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_15, value_16, value_17, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l21092_2e5dbfeac5_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("disposeHandlers_2531")
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("disposeHandlers")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(False)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_21, value_22, value_23, value_24)
            with _roots.heap.statement_context:
                value_26 = local_t2p_l21092_2e5dbfeac5_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("assertSender_2970")
                _roots.operands[-1].append(value_28)
                value_29 = _Cell("assertSender")
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(False)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_27, value_28, value_29, value_30)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l21092_2e5dbfeac5_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                def value_34():
                    def invoke(argument0):
                        return unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_2a3fcc93fa(state, _Cell(argument0))
                    def clone():
                        return value_34()
                    return _Function(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_2a3fcc93fa, invoke, clone, state._function_code(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_2a3fcc93fa), (state, ))
                value_35 = _roots.keep(value_34())
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_33, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_fb0662a0e5 = False
def fn_t2p_main_apps_desktop_src_welcome_window_fb0662a0e5(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_fb0662a0e5"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_fb0662a0e5, unit_b874a295ff45
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_fb0662a0e5:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_1 as unit_b874a295ff45
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_fb0662a0e5 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_ca7a2fb0b2(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_welcome_window_370aa269c4(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_370aa269c4"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_welcome_window_fb0662a0e5(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
