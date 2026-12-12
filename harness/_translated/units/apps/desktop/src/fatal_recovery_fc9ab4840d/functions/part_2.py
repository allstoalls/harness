# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_afd87c6a4e = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_afd87c6a4e(state, local_t2p_l21313_e8bf979e42_0, local_t2p_l21314_f04a50d606_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_afd87c6a4e"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_afd87c6a4e, unit_8bbb157562b1, unit_a28d0c353178, unit_b457f8ac08ad
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_afd87c6a4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_afd87c6a4e = True
    with state._heap.frame(state, (local_t2p_l21313_e8bf979e42_0, local_t2p_l21314_f04a50d606_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_3 = local_t2p_l21314_f04a50d606_1.get()
                            _roots.operands[-1].append(value_3)
                            value_4 = _Cell(value_3)
                            _roots.operands[-1].append(value_4)
                            value_5 = _Cell("messages_3632")
                            _roots.operands[-1].append(value_5)
                            value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_4, value_5)
                            _roots.operands[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell("recoveryOperationFailed")
                            _roots.operands[-1].append(value_8)
                            value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                            _roots.operands[-1].append(value_9)
                            local_t2p_l21315_98e5581e45_9 = _roots.bind(_Cell(value_9))
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l21314_f04a50d606_1.get()
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell("message_3812")
                            _roots.operands[-1].append(value_13)
                            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_12, value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l21315_98e5581e45_9.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_15, value_18)
                        value_20 = local_t2p_l21315_98e5581e45_9.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _roots.keep(value_21)
                    value_23 = _roots.keep(value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l21314_f04a50d606_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l21313_e8bf979e42_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                def value_28(capture0):
                    def invoke(argument1):
                        return unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_dd06ee9bb7(state, capture0, _Cell(argument1))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        return value_28(value_30)
                    return _Function(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_dd06ee9bb7, invoke, clone, state._function_code(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_dd06ee9bb7), (state, capture0,))
                value_31 = _roots.keep(value_28(value_27))
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_32)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e79143cf73 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_e79143cf73(state, local_t2p_l21326_15645a6039_0, local_t2p_l21327_4271e703fc_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_e79143cf73"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e79143cf73, unit_27c4b0f4dc35, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e79143cf73:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_d as unit_27c4b0f4dc35
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e79143cf73 = True
    with state._heap.frame(state, (local_t2p_l21326_15645a6039_0, local_t2p_l21327_4271e703fc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21327_4271e703fc_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("failure_5522")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("failure")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_4, value_5, value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21327_4271e703fc_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21326_15645a6039_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_5116fbbee5(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_5116fbbee5, invoke, clone, state._function_code(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_5116fbbee5), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c4f8be2adb = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c4f8be2adb(state, local_t2p_l21370_12e9c3d760_0, local_t2p_l21371_5322a9bca1_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c4f8be2adb"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c4f8be2adb, unit_232313f05355, unit_a28d0c353178, unit_b457f8ac08ad, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c4f8be2adb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c4f8be2adb = True
    with state._heap.frame(state, (local_t2p_l21370_12e9c3d760_0, local_t2p_l21371_5322a9bca1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("console")
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(True)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l21372_407e80d58a_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l21372_407e80d58a_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "error"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l21373_6cea36b939_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l21372_407e80d58a_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l21373_6cea36b939_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l21374_e0b8597911_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l21374_e0b8597911_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l21372_407e80d58a_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l21373_6cea36b939_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = local_t2p_l21371_5322a9bca1_1.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("failure_5252")
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_33, value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _roots.keep(_Vector([value_36], 1))
                            local_t2p_l21375_3ff8842c99_37 = _roots.bind(_Cell(value_37))
                        value_39 = _roots.keep(local_t2p_l21375_3ff8842c99_37)
                        value_40 = _roots.keep(value_39)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = _roots.keep(value_42)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l21371_5322a9bca1_1.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l21370_12e9c3d760_0.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0):
                    def invoke(argument1):
                        return unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609(state, capture0, _Cell(argument1))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        return value_48(value_50)
                    return _Function(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609, invoke, clone, state._function_code(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609), (state, capture0,))
                value_51 = _roots.keep(value_48(value_47))
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_45, value_52)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c83aef54e8 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c83aef54e8(state, local_t2p_l21404_c6a2456040_0, local_t2p_l21405_c717dcc750_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c83aef54e8"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c83aef54e8, unit_4ee3817c82d0, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c83aef54e8:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c83aef54e8 = True
    with state._heap.frame(state, (local_t2p_l21404_c6a2456040_0, local_t2p_l21405_c717dcc750_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_3 = local_t2p_l21405_c717dcc750_1.get()
                            _roots.operands[-1].append(value_3)
                            value_4 = _Cell(value_3)
                            _roots.operands[-1].append(value_4)
                            value_5 = _Cell("messages_3632")
                            _roots.operands[-1].append(value_5)
                            value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_4, value_5)
                            _roots.operands[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell("reportRevealFailed")
                            _roots.operands[-1].append(value_8)
                            value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                            _roots.operands[-1].append(value_9)
                            local_t2p_l21406_6fb92ab8f5_9 = _roots.bind(_Cell(value_9))
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l21405_c717dcc750_1.get()
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell("message_3812")
                            _roots.operands[-1].append(value_13)
                            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_12, value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l21406_6fb92ab8f5_9.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_15, value_18)
                        value_20 = local_t2p_l21406_6fb92ab8f5_9.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _roots.keep(value_21)
                    value_23 = _roots.keep(value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l21405_c717dcc750_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l21404_c6a2456040_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                def value_28(capture0):
                    def invoke(argument1):
                        return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_9e3ff00955(state, capture0, _Cell(argument1))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        return value_28(value_30)
                    return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_9e3ff00955, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_9e3ff00955), (state, capture0,))
                value_31 = _roots.keep(value_28(value_27))
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_32)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f0227209f8 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_f0227209f8(state, local_t2p_l21417_99921780f2_0, local_t2p_l21418_32f8420281_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_f0227209f8"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f0227209f8, unit_a28d0c353178, unit_bdbf9f860e48
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f0227209f8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_7 as unit_bdbf9f860e48
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f0227209f8 = True
    with state._heap.frame(state, (local_t2p_l21417_99921780f2_0, local_t2p_l21418_32f8420281_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21418_32f8420281_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("failure_4983")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("failure")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_4, value_5, value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21418_32f8420281_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21417_99921780f2_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_2a82fe65ee(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_2a82fe65ee, invoke, clone, state._function_code(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_2a82fe65ee), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4941e65908 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_4941e65908(state, local_t2p_l21450_eebdb1437c_0, local_t2p_l21451_a979181dab_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_4941e65908"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4941e65908, unit_3d388330bb52, unit_978244ecfe9e, unit_a28d0c353178, unit_f08feb880a07
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4941e65908:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_5 as unit_3d388330bb52
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_3 as unit_f08feb880a07
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4941e65908 = True
    with state._heap.frame(state, (local_t2p_l21450_eebdb1437c_0, local_t2p_l21451_a979181dab_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21451_a979181dab_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_6)
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l21451_a979181dab_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l21450_eebdb1437c_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_78d099b376(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_78d099b376, invoke, clone, state._function_code(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_78d099b376), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_16)
                else:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l21451_a979181dab_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21450_eebdb1437c_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_5f14a062ec(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_5f14a062ec, invoke, clone, state._function_code(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_5f14a062ec), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e5fca2789f = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_e5fca2789f(state, local_t2p_l21554_8c22a64bd6_0, local_t2p_l21555_aab2924ae2_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_e5fca2789f"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e5fca2789f, unit_3d388330bb52, unit_978244ecfe9e, unit_a28d0c353178, unit_f119a8c31c2a
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e5fca2789f:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_5 as unit_3d388330bb52
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_0 as unit_f119a8c31c2a
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e5fca2789f = True
    with state._heap.frame(state, (local_t2p_l21554_8c22a64bd6_0, local_t2p_l21555_aab2924ae2_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21555_aab2924ae2_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_6)
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l21555_aab2924ae2_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l21554_8c22a64bd6_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_9c4e29e55d(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_9c4e29e55d, invoke, clone, state._function_code(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_9c4e29e55d), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_16)
                else:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l21555_aab2924ae2_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21554_8c22a64bd6_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_5110f8adc1(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_5110f8adc1, invoke, clone, state._function_code(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_5110f8adc1), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_58809d4ef0 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_58809d4ef0(state, local_t2p_l21589_d9ca45b4ac_0, local_t2p_l21590_6e36c449bb_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_58809d4ef0"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_58809d4ef0, unit_3e30e0bfa87c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_58809d4ef0:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_4 as unit_3e30e0bfa87c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_58809d4ef0 = True
    with state._heap.frame(state, (local_t2p_l21589_d9ca45b4ac_0, local_t2p_l21590_6e36c449bb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21590_6e36c449bb_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21589_d9ca45b4ac_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_b91b9579b5(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_b91b9579b5, invoke, clone, state._function_code(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_b91b9579b5), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value
