# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2c08b7ce02 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_2c08b7ce02(state, local_t2p_l21348_990b3c52f9_0, local_t2p_l21349_fb9411d21a_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_2c08b7ce02"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2c08b7ce02, unit_a28d0c353178, unit_b266d8be5fbd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2c08b7ce02:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_b as unit_b266d8be5fbd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2c08b7ce02 = True
    with state._heap.frame(state, (local_t2p_l21348_990b3c52f9_0, local_t2p_l21349_fb9411d21a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21349_fb9411d21a_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21349_fb9411d21a_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21348_990b3c52f9_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_e7ea1bbd97(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_e7ea1bbd97, invoke, clone, state._function_code(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_e7ea1bbd97), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_4, value_8, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_da85e78484 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_da85e78484(state, local_t2p_l21382_cd811463d7_0, local_t2p_l21383_f5e300d3df_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_da85e78484"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_da85e78484, unit_a28d0c353178, unit_b457f8ac08ad
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_da85e78484:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_da85e78484 = True
    with state._heap.frame(state, (local_t2p_l21382_cd811463d7_0, local_t2p_l21383_f5e300d3df_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21383_f5e300d3df_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21383_f5e300d3df_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21382_cd811463d7_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609, invoke, clone, state._function_code(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_4, value_8, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_992193cd0e = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_992193cd0e(state, local_t2p_l21390_6f39526935_0, local_t2p_l21391_d76439e837_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_992193cd0e"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_992193cd0e, unit_4ee3817c82d0, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_992193cd0e:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_992193cd0e = True
    with state._heap.frame(state, (local_t2p_l21390_6f39526935_0, local_t2p_l21391_d76439e837_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21391_d76439e837_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21390_6f39526935_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_d8e2e61073(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_d8e2e61073, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_d8e2e61073), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_783a38f7c9 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_783a38f7c9(state, local_t2p_l21419_e41866cd17_0, local_t2p_l21420_a3448725ae_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_783a38f7c9"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_783a38f7c9, unit_4ee3817c82d0, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_783a38f7c9:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_783a38f7c9 = True
    with state._heap.frame(state, (local_t2p_l21419_e41866cd17_0, local_t2p_l21420_a3448725ae_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_3 = local_t2p_l21420_a3448725ae_1.get()
                            _roots.operands[-1].append(value_3)
                            value_4 = _Cell(value_3)
                            _roots.operands[-1].append(value_4)
                            value_5 = _Cell("messages_3632")
                            _roots.operands[-1].append(value_5)
                            value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_4, value_5)
                            _roots.operands[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell("reportShareHint")
                            _roots.operands[-1].append(value_8)
                            value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                            _roots.operands[-1].append(value_9)
                            local_t2p_l21421_ea375ecfcd_9 = _roots.bind(_Cell(value_9))
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l21420_a3448725ae_1.get()
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell("message_3812")
                            _roots.operands[-1].append(value_13)
                            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_12, value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l21421_ea375ecfcd_9.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_15, value_18)
                        value_20 = local_t2p_l21421_ea375ecfcd_9.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _roots.keep(value_21)
                    value_23 = _roots.keep(value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l21420_a3448725ae_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l21419_e41866cd17_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c5450a0551 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c5450a0551(state, local_t2p_l21442_0343a6537a_0, local_t2p_l21443_6b09423639_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c5450a0551"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c5450a0551, unit_232313f05355, unit_a28d0c353178, unit_bdbf9f860e48, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c5450a0551:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_7 as unit_bdbf9f860e48
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c5450a0551 = True
    with state._heap.frame(state, (local_t2p_l21442_0343a6537a_0, local_t2p_l21443_6b09423639_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21443_6b09423639_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l21443_6b09423639_1.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l21444_183db28344_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l21444_183db28344_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "waitForReport"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l21445_1fd9db155c_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l21444_183db28344_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21445_1fd9db155c_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l21446_1a56c1e031_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l21446_1a56c1e031_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l21444_183db28344_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21445_1fd9db155c_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l21443_6b09423639_1.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("report_3680")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _roots.keep(_Vector([value_38], 1))
                            local_t2p_l21447_364a1d72d6_39 = _roots.bind(_Cell(value_39))
                        value_41 = _roots.keep(local_t2p_l21447_364a1d72d6_39)
                        value_42 = _roots.keep(value_41)
                    value_43 = _Cell(value_42)
                    _roots.operands[-1].append(value_43)
                    value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_43)
                    _roots.operands[-1].append(value_44)
                    value_45 = _roots.keep(value_44)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_46)
            with _roots.heap.statement_context:
                value_48 = local_t2p_l21443_6b09423639_1.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l21442_0343a6537a_0.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                def value_52(capture0):
                    def invoke(argument1):
                        return unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_1a918ba8ac(state, capture0, _Cell(argument1))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _Cell(value_53)
                        return value_52(value_54)
                    return _Function(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_1a918ba8ac, invoke, clone, state._function_code(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_1a918ba8ac), (state, capture0,))
                value_55 = _roots.keep(value_52(value_51))
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_49, value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4373d410c1 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_4373d410c1(state, local_t2p_l21452_7295f54669_0, local_t2p_l21453_9d483bd0dc_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_4373d410c1"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4373d410c1, unit_7b3fe7ddb961, unit_8374fdf7fdd7, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4373d410c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_2 as unit_8374fdf7fdd7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4373d410c1 = True
    with state._heap.frame(state, (local_t2p_l21452_7295f54669_0, local_t2p_l21453_9d483bd0dc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21453_9d483bd0dc_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21453_9d483bd0dc_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("response_4312")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21453_9d483bd0dc_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("reportButton_4138")
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_9, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l21453_9d483bd0dc_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l21452_7295f54669_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1):
                        return unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_4941e65908(state, capture0, _Cell(argument1))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        return value_24(value_26)
                    return _Function(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_4941e65908, invoke, clone, state._function_code(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_4941e65908), (state, capture0,))
                value_27 = _roots.keep(value_24(value_23))
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_21, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9be80596ec = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_9be80596ec(state, local_t2p_l21490_a0aecc7013_0, local_t2p_l21491_b779153c0b_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_9be80596ec"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9be80596ec, unit_3e30e0bfa87c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9be80596ec:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_4 as unit_3e30e0bfa87c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9be80596ec = True
    with state._heap.frame(state, (local_t2p_l21490_a0aecc7013_0, local_t2p_l21491_b779153c0b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21491_b779153c0b_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21491_b779153c0b_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("reportState")
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("kind")
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = "failed"
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_14, value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_19,))
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_21)
                if value_22:
                    value_24 = _Cell("undefined")
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(True)
                    _roots.operands[-1].append(value_25)
                    value_26 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_24, value_25)
                    _roots.operands[-1].append(value_26)
                    value_23 = value_26
                else:
                    value_27 = local_t2p_l21491_b779153c0b_1.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell("buttons_3936")
                    _roots.operands[-1].append(value_29)
                    value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_28, value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell("length")
                    _roots.operands[-1].append(value_32)
                    value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_31, value_32)
                    _roots.operands[-1].append(value_33)
                    value_23 = value_33
                value_34 = _Cell(value_23)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l21491_b779153c0b_1.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l21490_a0aecc7013_0.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                def value_40(capture0):
                    def invoke(argument1):
                        return unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_0f47d67cd8(state, capture0, _Cell(argument1))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        return value_40(value_42)
                    return _Function(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_0f47d67cd8, invoke, clone, state._function_code(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_0f47d67cd8), (state, capture0,))
                value_43 = _roots.keep(value_40(value_39))
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_37, value_44)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_fb9b2dff6d = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_fb9b2dff6d(state, local_t2p_l21500_704367a299_0, local_t2p_l21501_8653f37fb9_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_fb9b2dff6d"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_fb9b2dff6d, unit_232313f05355, unit_851cbb19034b, unit_a28d0c353178, unit_b266d8be5fbd, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_fb9b2dff6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_b as unit_b266d8be5fbd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_fb9b2dff6d = True
    with state._heap.frame(state, (local_t2p_l21500_704367a299_0, local_t2p_l21501_8653f37fb9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21501_8653f37fb9_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("/\\blisten EADDRINUSE\\b/u")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb(state, value_5)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l21502_2519e378b7_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l21502_2519e378b7_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = "test"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_10, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l21503_c9da44b113_14 = _roots.bind(_Cell(value_14))
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l21502_2519e378b7_6.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l21503_c9da44b113_14.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_18, value_21)
                        _roots.operands[-1].append(value_22)
                        local_t2p_l21504_dad3815179_22 = _roots.bind(_Cell(value_22))
                    value_24 = local_t2p_l21504_dad3815179_22.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l21502_2519e378b7_6.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l21503_c9da44b113_14.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_33 = local_t2p_l21501_8653f37fb9_1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("detail_3762")
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_37], 1))
                            local_t2p_l21505_3a544c3118_38 = _roots.bind(_Cell(value_38))
                        value_40 = _roots.keep(local_t2p_l21505_3a544c3118_38)
                        value_41 = _roots.keep(value_40)
                    value_42 = _Cell(value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_26, value_29, value_32, value_42)
                    _roots.operands[-1].append(value_43)
                    value_44 = _roots.keep(value_43)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_45)
            with _roots.heap.statement_context:
                value_47 = local_t2p_l21501_8653f37fb9_1.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l21500_704367a299_0.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                def value_51(capture0):
                    def invoke(argument1):
                        return unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_b4f0a64505(state, capture0, _Cell(argument1))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        return value_51(value_53)
                    return _Function(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_b4f0a64505, invoke, clone, state._function_code(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_b4f0a64505), (state, capture0,))
                value_54 = _roots.keep(value_51(value_50))
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_48, value_55)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0c5f356beb = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_0c5f356beb(state, local_t2p_l21539_6ba16e6302_0, local_t2p_l21540_39047a0371_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_0c5f356beb"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0c5f356beb, unit_3d388330bb52, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0c5f356beb:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_5 as unit_3d388330bb52
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0c5f356beb = True
    with state._heap.frame(state, (local_t2p_l21539_6ba16e6302_0, local_t2p_l21540_39047a0371_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21540_39047a0371_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("messages_3632")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21540_39047a0371_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21540_39047a0371_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21539_6ba16e6302_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_9e147490a1(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_9e147490a1, invoke, clone, state._function_code(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_9e147490a1), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9c4e29e55d = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_9c4e29e55d(state, local_t2p_l21552_a3dfe79b20_0, local_t2p_l21553_c786ed62d3_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_9c4e29e55d"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9c4e29e55d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9c4e29e55d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9c4e29e55d = True
    with state._heap.frame(state, (local_t2p_l21552_a3dfe79b20_0, local_t2p_l21553_c786ed62d3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21553_c786ed62d3_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_4, value_6)
            return None
        except _Return as returned:
            return returned.value
