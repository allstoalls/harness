# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80(state, local_t2p_l21292_9f361b18cc_0, local_t2p_l21293_4881536a95_1, local_t2p_l21294_580b3e6562_2, local_t2p_l21295_93a67fbbb1_3):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80, unit_978244ecfe9e, unit_b266d8be5fbd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_b as unit_b266d8be5fbd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80 = True
    with state._heap.frame(state, (local_t2p_l21292_9f361b18cc_0, local_t2p_l21293_4881536a95_1, local_t2p_l21294_580b3e6562_2, local_t2p_l21295_93a67fbbb1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21293_4881536a95_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l21295_93a67fbbb1_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21292_9f361b18cc_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21295_93a67fbbb1_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l21295_93a67fbbb1_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(1.0)
                _roots.operands[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_7dde541ee9(state, value_7, value_9, value_12, value_17, value_22)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d278864c9e = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_d278864c9e(state, local_t2p_l21307_c0aadc37f3_0, local_t2p_l21308_836687ee00_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_d278864c9e"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d278864c9e, unit_a28d0c353178, unit_fd4515f40dc6
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d278864c9e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_6 as unit_fd4515f40dc6
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d278864c9e = True
    with state._heap.frame(state, (local_t2p_l21307_c0aadc37f3_0, local_t2p_l21308_836687ee00_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21308_836687ee00_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21307_c0aadc37f3_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_846ffa1f24(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_846ffa1f24, invoke, clone, state._function_code(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_846ffa1f24), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(0.0)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_4, value_11, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0d10e04562 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_0d10e04562(state, local_t2p_l21328_bd256c424d_0, local_t2p_l21329_5d27b77184_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_0d10e04562"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0d10e04562, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0d10e04562:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0d10e04562 = True
    with state._heap.frame(state, (local_t2p_l21328_bd256c424d_0, local_t2p_l21329_5d27b77184_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21329_5d27b77184_1.get()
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

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d8e2e61073 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_d8e2e61073(state, local_t2p_l21384_83f4b889e8_0, local_t2p_l21385_eec35871b5_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_d8e2e61073"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d8e2e61073, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f119a8c31c2a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d8e2e61073:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_0 as unit_f119a8c31c2a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d8e2e61073 = True
    with state._heap.frame(state, (local_t2p_l21384_83f4b889e8_0, local_t2p_l21385_eec35871b5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21385_eec35871b5_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l21385_eec35871b5_1.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("operations")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        local_t2p_l21386_c0dc0f7b0b_10 = _roots.bind(_Cell(value_10))
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l21386_c0dc0f7b0b_10.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = "stop"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_14, value_17)
                        _roots.operands[-1].append(value_18)
                        local_t2p_l21387_35d2c2e1f4_18 = _roots.bind(_Cell(value_18))
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l21386_c0dc0f7b0b_10.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l21387_35d2c2e1f4_18.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_22, value_25)
                        _roots.operands[-1].append(value_26)
                        local_t2p_l21388_26181ffeb2_26 = _roots.bind(_Cell(value_26))
                    value_28 = local_t2p_l21388_26181ffeb2_26.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21386_c0dc0f7b0b_10.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = local_t2p_l21387_35d2c2e1f4_18.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _roots.operands[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = _Vector([], 0)
                            local_t2p_l21389_b9d26f445b_37 = _roots.bind(_Cell(value_37))
                        finally:
                            _roots.heap.poll()
                        value_39 = _roots.keep(local_t2p_l21389_b9d26f445b_37)
                        value_40 = _roots.keep(value_39)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_30, value_33, value_36, value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = _roots.keep(value_42)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_44)
            with _roots.heap.statement_context:
                value_46 = local_t2p_l21385_eec35871b5_1.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l21384_83f4b889e8_0.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                def value_50(capture0):
                    def invoke(argument1):
                        return unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_da85e78484(state, capture0, _Cell(argument1))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        return value_50(value_52)
                    return _Function(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_da85e78484, invoke, clone, state._function_code(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_da85e78484), (state, capture0,))
                value_53 = _roots.keep(value_50(value_49))
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_47, value_54)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b0b5c69941 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_b0b5c69941(state, local_t2p_l21392_db8dcca670_0, local_t2p_l21393_19b0ff969b_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_b0b5c69941"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b0b5c69941, unit_a28d0c353178, unit_f119a8c31c2a, unit_f5fe2feceb55
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b0b5c69941:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_0 as unit_f119a8c31c2a
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_a as unit_f5fe2feceb55
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b0b5c69941 = True
    with state._heap.frame(state, (local_t2p_l21392_db8dcca670_0, local_t2p_l21393_19b0ff969b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21393_19b0ff969b_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21392_db8dcca670_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_5bf7b9e792(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_5bf7b9e792, invoke, clone, state._function_code(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_5bf7b9e792), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_4, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l21393_19b0ff969b_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l21392_db8dcca670_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_992193cd0e(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_992193cd0e, invoke, clone, state._function_code(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_992193cd0e), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_21)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9e3ff00955 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_9e3ff00955(state, local_t2p_l21402_4ec559f274_0, local_t2p_l21403_03cafd37b3_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_9e3ff00955"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9e3ff00955, unit_3d388330bb52, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9e3ff00955:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_5 as unit_3d388330bb52
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9e3ff00955 = True
    with state._heap.frame(state, (local_t2p_l21402_4ec559f274_0, local_t2p_l21403_03cafd37b3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21403_03cafd37b3_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21402_4ec559f274_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7, invoke, clone, state._function_code(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(0.0)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_4, value_11, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2b0a730bf4 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_2b0a730bf4(state, local_t2p_l21454_ad8ecaa628_0, local_t2p_l21455_6c45413d49_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_2b0a730bf4"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2b0a730bf4, unit_a28d0c353178, unit_f119a8c31c2a
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2b0a730bf4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_0 as unit_f119a8c31c2a
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2b0a730bf4 = True
    with state._heap.frame(state, (local_t2p_l21454_ad8ecaa628_0, local_t2p_l21455_6c45413d49_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21455_6c45413d49_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("response_4312")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21455_6c45413d49_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21455_6c45413d49_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21454_ad8ecaa628_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_4373d410c1(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_4373d410c1, invoke, clone, state._function_code(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_4373d410c1), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d(state, local_t2p_l21469_5df1d26130_0, local_t2p_l21470_76f821a86e_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d, unit_232313f05355, unit_27c4b0f4dc35, unit_51fda80c043a, unit_8bbb157562b1, unit_96dfa04f272c, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_d as unit_27c4b0f4dc35
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d = True
    with state._heap.frame(state, (local_t2p_l21469_5df1d26130_0, local_t2p_l21470_76f821a86e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21470_76f821a86e_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l21470_76f821a86e_1.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("operations")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        local_t2p_l21471_232f77a2d1_10 = _roots.bind(_Cell(value_10))
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l21471_232f77a2d1_10.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = "show"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_14, value_17)
                        _roots.operands[-1].append(value_18)
                        local_t2p_l21472_07300f5dc7_18 = _roots.bind(_Cell(value_18))
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l21471_232f77a2d1_10.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l21472_07300f5dc7_18.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_22, value_25)
                        _roots.operands[-1].append(value_26)
                        local_t2p_l21473_fc0e546076_26 = _roots.bind(_Cell(value_26))
                    value_28 = local_t2p_l21473_fc0e546076_26.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21471_232f77a2d1_10.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = local_t2p_l21472_07300f5dc7_18.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _roots.operands[-1].append(value_36)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_37)
                                    local_t2p_l21474_6ddc36c949_37 = _roots.bind(_Cell(value_37))
                                with _roots.heap.statement_context:
                                    value_39 = local_t2p_l21474_6ddc36c949_37.get()
                                    _roots.operands[-1].append(value_39)
                                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                    _roots.operands[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _Cell("type")
                                    _roots.operands[-1].append(value_42)
                                    value_43 = "error"
                                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_43,))
                                    _roots.operands[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _roots.operands[-1].append(value_45)
                                    value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_41, value_42, value_45)
                                with _roots.heap.statement_context:
                                    value_47 = local_t2p_l21474_6ddc36c949_37.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell("title")
                                    _roots.operands[-1].append(value_50)
                                    value_51 = local_t2p_l21470_76f821a86e_1.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _Cell("messages_3632")
                                    _roots.operands[-1].append(value_53)
                                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_52, value_53)
                                    _roots.operands[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _Cell("startupFailed")
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_55, value_56)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _roots.operands[-1].append(value_58)
                                    value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_49, value_50, value_58)
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l21474_6ddc36c949_37.get()
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell("message")
                                    _roots.operands[-1].append(value_63)
                                    value_64 = local_t2p_l21470_76f821a86e_1.get()
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _Cell("message_3812")
                                    _roots.operands[-1].append(value_66)
                                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_65, value_66)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_62, value_63, value_68)
                                with _roots.heap.statement_context:
                                    value_70 = local_t2p_l21474_6ddc36c949_37.get()
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _roots.operands[-1].append(value_72)
                                    value_73 = _Cell("detail")
                                    _roots.operands[-1].append(value_73)
                                    value_74 = local_t2p_l21470_76f821a86e_1.get()
                                    _roots.operands[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = _Cell("addressInUse_3871")
                                    _roots.operands[-1].append(value_76)
                                    value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_75, value_76)
                                    _roots.operands[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _roots.operands[-1].append(value_78)
                                    value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_78)
                                    if value_79:
                                        value_81 = local_t2p_l21470_76f821a86e_1.get()
                                        _roots.operands[-1].append(value_81)
                                        value_82 = _Cell(value_81)
                                        _roots.operands[-1].append(value_82)
                                        value_83 = _Cell("messages_3632")
                                        _roots.operands[-1].append(value_83)
                                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_82, value_83)
                                        _roots.operands[-1].append(value_84)
                                        value_85 = _Cell(value_84)
                                        _roots.operands[-1].append(value_85)
                                        value_86 = _Cell("startupAddressInUse")
                                        _roots.operands[-1].append(value_86)
                                        value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_85, value_86)
                                        _roots.operands[-1].append(value_87)
                                        value_88 = _Cell(value_87)
                                        _roots.operands[-1].append(value_88)
                                        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, value_88)
                                        value_90 = "" + value_89
                                        value_91 = value_90 + ""
                                        value_92 = _Cell("t2p_main_apps_desktop_src_fatal_recovery_ts:2113")
                                        _roots.operands[-1].append(value_92)
                                        value_93 = _Cell("reportLine")
                                        _roots.operands[-1].append(value_93)
                                        value_94 = _Cell(2.0)
                                        _roots.operands[-1].append(value_94)
                                        value_95 = _Cell("")
                                        _roots.operands[-1].append(value_95)
                                        value_96 = _Cell(True)
                                        _roots.operands[-1].append(value_96)
                                        value_97 = _Cell(True)
                                        _roots.operands[-1].append(value_97)
                                        def value_98():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_98()
                                            return _Function(fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80), (state, ))
                                        value_99 = _roots.keep(value_98())
                                        value_100 = _Cell(value_99)
                                        _roots.operands[-1].append(value_100)
                                        value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_92, value_93, value_94, value_95, value_96, value_97, value_100)
                                        _roots.operands[-1].append(value_101)
                                        value_102 = _Cell(value_101)
                                        _roots.operands[-1].append(value_102)
                                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        _roots.operands[-1].append(value_103)
                                        value_104 = _Cell(value_103)
                                        _roots.operands[-1].append(value_104)
                                        def value_105():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_106 = local_t2p_l21470_76f821a86e_1.get()
                                                    _roots.operands[-1].append(value_106)
                                                    value_107 = _Cell(value_106)
                                                    _roots.operands[-1].append(value_107)
                                                    value_108 = _Cell("messages_3632")
                                                    _roots.operands[-1].append(value_108)
                                                    value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_107, value_108)
                                                    _roots.operands[-1].append(value_109)
                                                    value_110 = _Cell(value_109)
                                                    _roots.operands[-1].append(value_110)
                                                    value_111 = local_t2p_l21470_76f821a86e_1.get()
                                                    _roots.operands[-1].append(value_111)
                                                    value_112 = _Cell(value_111)
                                                    _roots.operands[-1].append(value_112)
                                                    value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_112)
                                                    _roots.operands[-1].append(value_113)
                                                    value_114 = _Cell(value_113)
                                                    _roots.operands[-1].append(value_114)
                                                    value_115 = _Cell("reportState")
                                                    _roots.operands[-1].append(value_115)
                                                    value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_114, value_115)
                                                    _roots.operands[-1].append(value_116)
                                                    value_117 = _Cell(value_116)
                                                    _roots.operands[-1].append(value_117)
                                                    value_118 = _roots.keep(_Vector([value_110, value_117], 2))
                                                    local_t2p_l21475_c689775d51_118 = _roots.bind(_Cell(value_118))
                                                value_120 = _roots.keep(local_t2p_l21475_c689775d51_118)
                                                value_121 = _roots.keep(value_120)
                                            return value_121
                                        value_122 = _roots.keep(value_105())
                                        value_123 = _Cell(value_122)
                                        _roots.operands[-1].append(value_123)
                                        value_124 = _Cell("reportLine")
                                        _roots.operands[-1].append(value_124)
                                        value_125 = _Cell(True)
                                        _roots.operands[-1].append(value_125)
                                        value_126 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_102, value_104, value_123, value_124, value_125)
                                        _roots.operands[-1].append(value_126)
                                        value_127 = _Cell(value_126)
                                        _roots.operands[-1].append(value_127)
                                        value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, value_127)
                                        value_129 = value_91 + value_128
                                        value_130 = value_129 + ""
                                        value_131 = value_130
                                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_131,))
                                        _roots.operands[-1].append(value_132)
                                        value_80 = value_132
                                    else:
                                        value_133 = _Cell("t2p_main_apps_desktop_src_fatal_recovery_ts:1521")
                                        _roots.operands[-1].append(value_133)
                                        value_134 = _Cell("dialogDetail")
                                        _roots.operands[-1].append(value_134)
                                        value_135 = _Cell(3.0)
                                        _roots.operands[-1].append(value_135)
                                        value_136 = _Cell("")
                                        _roots.operands[-1].append(value_136)
                                        value_137 = _Cell(True)
                                        _roots.operands[-1].append(value_137)
                                        value_138 = _Cell(True)
                                        _roots.operands[-1].append(value_138)
                                        def value_139():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_49024b6a27(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_139()
                                            return _Function(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_49024b6a27, invoke, clone, state._function_code(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_49024b6a27), (state, ))
                                        value_140 = _roots.keep(value_139())
                                        value_141 = _Cell(value_140)
                                        _roots.operands[-1].append(value_141)
                                        value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_133, value_134, value_135, value_136, value_137, value_138, value_141)
                                        _roots.operands[-1].append(value_142)
                                        value_143 = _Cell(value_142)
                                        _roots.operands[-1].append(value_143)
                                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        _roots.operands[-1].append(value_144)
                                        value_145 = _Cell(value_144)
                                        _roots.operands[-1].append(value_145)
                                        def value_146():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_147 = local_t2p_l21470_76f821a86e_1.get()
                                                    _roots.operands[-1].append(value_147)
                                                    value_148 = _Cell(value_147)
                                                    _roots.operands[-1].append(value_148)
                                                    value_149 = _Cell("detail_3762")
                                                    _roots.operands[-1].append(value_149)
                                                    value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_148, value_149)
                                                    _roots.operands[-1].append(value_150)
                                                    value_151 = _Cell(value_150)
                                                    _roots.operands[-1].append(value_151)
                                                    value_152 = local_t2p_l21470_76f821a86e_1.get()
                                                    _roots.operands[-1].append(value_152)
                                                    value_153 = _Cell(value_152)
                                                    _roots.operands[-1].append(value_153)
                                                    value_154 = _Cell("messages_3632")
                                                    _roots.operands[-1].append(value_154)
                                                    value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_153, value_154)
                                                    _roots.operands[-1].append(value_155)
                                                    value_156 = _Cell(value_155)
                                                    _roots.operands[-1].append(value_156)
                                                    value_157 = local_t2p_l21470_76f821a86e_1.get()
                                                    _roots.operands[-1].append(value_157)
                                                    value_158 = _Cell(value_157)
                                                    _roots.operands[-1].append(value_158)
                                                    value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_158)
                                                    _roots.operands[-1].append(value_159)
                                                    value_160 = _Cell(value_159)
                                                    _roots.operands[-1].append(value_160)
                                                    value_161 = _Cell("reportState")
                                                    _roots.operands[-1].append(value_161)
                                                    value_162 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_160, value_161)
                                                    _roots.operands[-1].append(value_162)
                                                    value_163 = _Cell(value_162)
                                                    _roots.operands[-1].append(value_163)
                                                    value_164 = _roots.keep(_Vector([value_151, value_156, value_163], 3))
                                                    local_t2p_l21476_8428f1dcac_164 = _roots.bind(_Cell(value_164))
                                                value_166 = _roots.keep(local_t2p_l21476_8428f1dcac_164)
                                                value_167 = _roots.keep(value_166)
                                            return value_167
                                        value_168 = _roots.keep(value_146())
                                        value_169 = _Cell(value_168)
                                        _roots.operands[-1].append(value_169)
                                        value_170 = _Cell("dialogDetail")
                                        _roots.operands[-1].append(value_170)
                                        value_171 = _Cell(True)
                                        _roots.operands[-1].append(value_171)
                                        value_172 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_143, value_145, value_169, value_170, value_171)
                                        _roots.operands[-1].append(value_172)
                                        value_80 = value_172
                                    value_173 = _Cell(value_80)
                                    _roots.operands[-1].append(value_173)
                                    value_174 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_72, value_73, value_173)
                                with _roots.heap.statement_context:
                                    value_175 = local_t2p_l21474_6ddc36c949_37.get()
                                    _roots.operands[-1].append(value_175)
                                    value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                                    _roots.operands[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _roots.operands[-1].append(value_177)
                                    value_178 = _Cell("buttons")
                                    _roots.operands[-1].append(value_178)
                                    value_179 = local_t2p_l21470_76f821a86e_1.get()
                                    _roots.operands[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _roots.operands[-1].append(value_180)
                                    value_181 = _Cell("buttons_3936")
                                    _roots.operands[-1].append(value_181)
                                    value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_180, value_181)
                                    _roots.operands[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _roots.operands[-1].append(value_183)
                                    value_184 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_177, value_178, value_183)
                                with _roots.heap.statement_context:
                                    value_185 = local_t2p_l21474_6ddc36c949_37.get()
                                    _roots.operands[-1].append(value_185)
                                    value_186 = _storage._copy_37f69ecb266d05(value_185, False)
                                    _roots.operands[-1].append(value_186)
                                    value_187 = _Cell(value_186)
                                    _roots.operands[-1].append(value_187)
                                    value_188 = _Cell("defaultId")
                                    _roots.operands[-1].append(value_188)
                                    value_189 = 1.0
                                    value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_189,))
                                    _roots.operands[-1].append(value_190)
                                    value_191 = _Cell(value_190)
                                    _roots.operands[-1].append(value_191)
                                    value_192 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_187, value_188, value_191)
                                with _roots.heap.statement_context:
                                    value_193 = local_t2p_l21474_6ddc36c949_37.get()
                                    _roots.operands[-1].append(value_193)
                                    value_194 = _storage._copy_37f69ecb266d05(value_193, False)
                                    _roots.operands[-1].append(value_194)
                                    value_195 = _Cell(value_194)
                                    _roots.operands[-1].append(value_195)
                                    value_196 = _Cell("cancelId")
                                    _roots.operands[-1].append(value_196)
                                    value_197 = 0.0
                                    value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_197,))
                                    _roots.operands[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _roots.operands[-1].append(value_199)
                                    value_200 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_195, value_196, value_199)
                                with _roots.heap.statement_context:
                                    value_201 = local_t2p_l21474_6ddc36c949_37.get()
                                    _roots.operands[-1].append(value_201)
                                    value_202 = _storage._copy_37f69ecb266d05(value_201, False)
                                    _roots.operands[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _roots.operands[-1].append(value_203)
                                    value_204 = _Cell("noLink")
                                    _roots.operands[-1].append(value_204)
                                    value_205 = True
                                    value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_205,))
                                    _roots.operands[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _roots.operands[-1].append(value_207)
                                    value_208 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_203, value_204, value_207)
                                value_209 = local_t2p_l21474_6ddc36c949_37.get()
                                _roots.operands[-1].append(value_209)
                                value_210 = _storage._copy_37f69ecb266d05(value_209, False)
                                _roots.operands[-1].append(value_210)
                                value_211 = _roots.keep(value_210)
                            value_212 = _Cell(value_211)
                            _roots.operands[-1].append(value_212)
                            value_213 = _roots.keep(_Vector([value_212], 1))
                            local_t2p_l21477_176fa06b9c_213 = _roots.bind(_Cell(value_213))
                        value_215 = _roots.keep(local_t2p_l21477_176fa06b9c_213)
                        value_216 = _roots.keep(value_215)
                    value_217 = _Cell(value_216)
                    _roots.operands[-1].append(value_217)
                    value_218 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_30, value_33, value_36, value_217)
                    _roots.operands[-1].append(value_218)
                    value_219 = _roots.keep(value_218)
                value_220 = _Cell(value_219)
                _roots.operands[-1].append(value_220)
                value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_220)
            with _roots.heap.statement_context:
                value_222 = local_t2p_l21470_76f821a86e_1.get()
                _roots.operands[-1].append(value_222)
                value_223 = _Cell(value_222)
                _roots.operands[-1].append(value_223)
                value_224 = local_t2p_l21469_5df1d26130_0.get()
                _roots.operands[-1].append(value_224)
                value_225 = _Cell(value_224)
                _roots.operands[-1].append(value_225)
                def value_226(capture0):
                    def invoke(argument1):
                        return unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_7a863e3d7d(state, capture0, _Cell(argument1))
                    def clone():
                        value_227 = capture0.get()
                        value_228 = _Cell(value_227)
                        return value_226(value_228)
                    return _Function(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_7a863e3d7d, invoke, clone, state._function_code(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_7a863e3d7d), (state, capture0,))
                value_229 = _roots.keep(value_226(value_225))
                value_230 = _Cell(value_229)
                _roots.operands[-1].append(value_230)
                value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_223, value_230)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_bda44558b8 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_bda44558b8(state, local_t2p_l21531_a70462397d_0, local_t2p_l21532_538904c042_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_bda44558b8"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_bda44558b8, unit_a28d0c353178, unit_e39819493e77
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_bda44558b8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_bda44558b8 = True
    with state._heap.frame(state, (local_t2p_l21531_a70462397d_0, local_t2p_l21532_538904c042_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21532_538904c042_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("report_3680")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21532_538904c042_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21532_538904c042_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21531_a70462397d_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_6af7455945(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_6af7455945, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_6af7455945), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_889ec8721f = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_889ec8721f(state, local_t2p_l21602_1a01e00ea7_0, local_t2p_l21603_13cadbc3f3_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_889ec8721f"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_889ec8721f, unit_7abfbabf4551, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_889ec8721f:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_c as unit_7abfbabf4551
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_889ec8721f = True
    with state._heap.frame(state, (local_t2p_l21602_1a01e00ea7_0, local_t2p_l21603_13cadbc3f3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21603_13cadbc3f3_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("path_5792")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21603_13cadbc3f3_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21603_13cadbc3f3_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21602_1a01e00ea7_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_f86cf30758(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_f86cf30758, invoke, clone, state._function_code(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_f86cf30758), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f7dfb6fff5 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_f7dfb6fff5(state, local_t2p_l21606_0dbc3b905b_0, local_t2p_l21607_8682af8502_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_f7dfb6fff5"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f7dfb6fff5, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_b266d8be5fbd, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f7dfb6fff5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_b as unit_b266d8be5fbd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f7dfb6fff5 = True
    with state._heap.frame(state, (local_t2p_l21606_0dbc3b905b_0, local_t2p_l21607_8682af8502_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21607_8682af8502_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l21607_8682af8502_1.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("operations")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        local_t2p_l21608_67cbbccb17_10 = _roots.bind(_Cell(value_10))
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l21608_67cbbccb17_10.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = "writeReport"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_14, value_17)
                        _roots.operands[-1].append(value_18)
                        local_t2p_l21609_19f9a57ebf_18 = _roots.bind(_Cell(value_18))
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l21608_67cbbccb17_10.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l21609_19f9a57ebf_18.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_22, value_25)
                        _roots.operands[-1].append(value_26)
                        local_t2p_l21610_0eb929bb14_26 = _roots.bind(_Cell(value_26))
                    value_28 = local_t2p_l21610_0eb929bb14_26.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21608_67cbbccb17_10.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = local_t2p_l21609_19f9a57ebf_18.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _roots.operands[-1].append(value_36)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_37 = local_t2p_l21607_8682af8502_1.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("error_5710")
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_38, value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = local_t2p_l21607_8682af8502_1.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell("source_5726")
                            _roots.operands[-1].append(value_44)
                            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_43, value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = _roots.keep(_Vector([value_41, value_46], 2))
                            local_t2p_l21611_645fa4de1d_47 = _roots.bind(_Cell(value_47))
                        value_49 = _roots.keep(local_t2p_l21611_645fa4de1d_47)
                        value_50 = _roots.keep(value_49)
                    value_51 = _Cell(value_50)
                    _roots.operands[-1].append(value_51)
                    value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_30, value_33, value_36, value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = _roots.keep(value_52)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_54)
            with _roots.heap.statement_context:
                value_56 = local_t2p_l21607_8682af8502_1.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l21606_0dbc3b905b_0.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                def value_60(capture0):
                    def invoke(argument1):
                        return unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_27d5e738bc(state, capture0, _Cell(argument1))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _Cell(value_61)
                        return value_60(value_62)
                    return _Function(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_27d5e738bc, invoke, clone, state._function_code(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_27d5e738bc), (state, capture0,))
                value_63 = _roots.keep(value_60(value_59))
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_57, value_64)
            return None
        except _Return as returned:
            return returned.value
