# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9234e43d0f = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_9234e43d0f(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_9234e43d0f"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9234e43d0f, unit_5f1acd6a945c, unit_afd21d0d0bfb, unit_b457f8ac08ad
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9234e43d0f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src import fatal_recovery_fc9ab4840d as unit_afd21d0d0bfb
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9234e43d0f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("CRASH_REPORT_WAIT_MS")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("CRASH_REPORT_WAIT_MS_1085")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_ec98a4c8cc(state)
                    def clone():
                        return value_5()
                    return _Function(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_ec98a4c8cc, invoke, clone, state._function_code(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_ec98a4c8cc), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_6a3577135a(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("DesktopFatalRecovery")
                _roots.operands[-1].append(value_10)
                value_11 = state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("DesktopFatalRecovery_2520")
                _roots.operands[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_90bae5dfb2(state)
                    def clone():
                        return value_14()
                    return _Function(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_90bae5dfb2, invoke, clone, state._function_code(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_90bae5dfb2), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_6a3577135a(state, value_10, value_12, value_13, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _roots.keep(_Vector([value_9, value_18], 2))
                local_t2p_l21290_506ef9d73e_19 = _roots.bind(_Cell(value_19))
            try:
                value_21 = local_t2p_l21290_506ef9d73e_19
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089(state, local_t2p_l21303_56649729da_0, local_t2p_l21304_4d637f4783_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089, unit_96dfa04f272c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089 = True
    with state._heap.frame(state, (local_t2p_l21303_56649729da_0, local_t2p_l21304_4d637f4783_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21304_4d637f4783_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = True
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_5,))
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21304_4d637f4783_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21303_56649729da_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_76eaac3baf(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_76eaac3baf, invoke, clone, state._function_code(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_76eaac3baf), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_eb56a0643b = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_eb56a0643b(state, local_t2p_l21350_6b9c281148_0, local_t2p_l21351_0dfc042eac_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_eb56a0643b"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_eb56a0643b, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f119a8c31c2a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_eb56a0643b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_0 as unit_f119a8c31c2a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_eb56a0643b = True
    with state._heap.frame(state, (local_t2p_l21350_6b9c281148_0, local_t2p_l21351_0dfc042eac_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21351_0dfc042eac_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l21351_0dfc042eac_1.get()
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
                        local_t2p_l21352_9b0bc151f2_10 = _roots.bind(_Cell(value_10))
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l21352_9b0bc151f2_10.get()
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
                        local_t2p_l21353_360a759ba5_18 = _roots.bind(_Cell(value_18))
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l21352_9b0bc151f2_10.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l21353_360a759ba5_18.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_22, value_25)
                        _roots.operands[-1].append(value_26)
                        local_t2p_l21354_99b4cf9bd3_26 = _roots.bind(_Cell(value_26))
                    value_28 = local_t2p_l21354_99b4cf9bd3_26.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21352_9b0bc151f2_10.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = local_t2p_l21353_360a759ba5_18.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _roots.operands[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = _Vector([], 0)
                            local_t2p_l21355_a546e5af40_37 = _roots.bind(_Cell(value_37))
                        finally:
                            _roots.heap.poll()
                        value_39 = _roots.keep(local_t2p_l21355_a546e5af40_37)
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
                value_46 = local_t2p_l21351_0dfc042eac_1.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l21350_6b9c281148_0.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                def value_50(capture0):
                    def invoke(argument1):
                        return unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_2c08b7ce02(state, capture0, _Cell(argument1))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        return value_50(value_52)
                    return _Function(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_2c08b7ce02, invoke, clone, state._function_code(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_2c08b7ce02), (state, capture0,))
                value_53 = _roots.keep(value_50(value_49))
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_47, value_54)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9a0da07df = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c9a0da07df(state, local_t2p_l21430_ea663528f6_0, local_t2p_l21431_c34a3dd887_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c9a0da07df"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9a0da07df, unit_a28d0c353178, unit_b266d8be5fbd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9a0da07df:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_b as unit_b266d8be5fbd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9a0da07df = True
    with state._heap.frame(state, (local_t2p_l21430_ea663528f6_0, local_t2p_l21431_c34a3dd887_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21431_c34a3dd887_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21430_ea663528f6_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_e04add312b(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_e04add312b, invoke, clone, state._function_code(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_e04add312b), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_679c3b6b0c = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_679c3b6b0c(state, local_t2p_l21432_2da5ede32c_0, local_t2p_l21433_c29df7ed7e_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_679c3b6b0c"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_679c3b6b0c, unit_8374fdf7fdd7, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_679c3b6b0c:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_2 as unit_8374fdf7fdd7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_679c3b6b0c = True
    with state._heap.frame(state, (local_t2p_l21432_2da5ede32c_0, local_t2p_l21433_c29df7ed7e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21433_c29df7ed7e_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21432_2da5ede32c_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_f0227209f8(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_f0227209f8, invoke, clone, state._function_code(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_f0227209f8), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_4, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l21433_c29df7ed7e_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l21432_2da5ede32c_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return fn_t2p_main_apps_desktop_src_fatal_recovery_c9a0da07df(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(fn_t2p_main_apps_desktop_src_fatal_recovery_c9a0da07df, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_fatal_recovery_c9a0da07df), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_21)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2a3a76b939 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_2a3a76b939(state, local_t2p_l21486_b74326fc0c_0, local_t2p_l21487_c3d46f7bd0_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_2a3a76b939"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2a3a76b939, unit_7b3fe7ddb961, unit_a28d0c353178, unit_b457f8ac08ad, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2a3a76b939:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2a3a76b939 = True
    with state._heap.frame(state, (local_t2p_l21486_b74326fc0c_0, local_t2p_l21487_c3d46f7bd0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21487_c3d46f7bd0_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21487_c3d46f7bd0_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("reportButton_4138")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("undefined")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(True)
                _roots.operands[-1].append(value_11)
                value_12 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_9, value_13)
                value_15 = _roots.keep(not (value_14))
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l21487_c3d46f7bd0_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l21486_b74326fc0c_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1):
                        return unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_08a5d01aec(state, capture0, _Cell(argument1))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        return value_24(value_26)
                    return _Function(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_08a5d01aec, invoke, clone, state._function_code(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_08a5d01aec), (state, capture0,))
                value_27 = _roots.keep(value_24(value_23))
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_21, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_99aa37d8e5 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_99aa37d8e5(state, local_t2p_l21494_54b74355c1_0, local_t2p_l21495_bffdeda3ed_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_99aa37d8e5"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_99aa37d8e5, unit_7abfbabf4551, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_99aa37d8e5:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_c as unit_7abfbabf4551
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_99aa37d8e5 = True
    with state._heap.frame(state, (local_t2p_l21494_54b74355c1_0, local_t2p_l21495_bffdeda3ed_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21495_bffdeda3ed_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21495_bffdeda3ed_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("addressInUse_3871")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_9)
                if value_10:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l21495_bffdeda3ed_1.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell("messages_3632")
                            _roots.operands[-1].append(value_14)
                            value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_13, value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell("exitApplication")
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_16, value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = local_t2p_l21495_bffdeda3ed_1.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell("messages_3632")
                            _roots.operands[-1].append(value_22)
                            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_21, value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("restartApplication")
                            _roots.operands[-1].append(value_25)
                            value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_24, value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _roots.keep(_Vector([value_19, value_27], 2))
                            local_t2p_l21496_3e920af8c3_28 = _roots.bind(_Cell(value_28))
                        value_30 = _roots.keep(local_t2p_l21496_3e920af8c3_28)
                        value_31 = _roots.keep(value_30)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_32)
                    _roots.operands[-1].append(value_33)
                    value_11 = value_33
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l21495_bffdeda3ed_1.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("messages_3632")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("exitApplication")
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_38, value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = local_t2p_l21495_bffdeda3ed_1.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell("messages_3632")
                            _roots.operands[-1].append(value_44)
                            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_43, value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell("restartApplication")
                            _roots.operands[-1].append(value_47)
                            value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_46, value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = local_t2p_l21495_bffdeda3ed_1.get()
                            _roots.operands[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _roots.operands[-1].append(value_51)
                            value_52 = _Cell("messages_3632")
                            _roots.operands[-1].append(value_52)
                            value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_51, value_52)
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = _Cell("disableThirdPartyPlugins")
                            _roots.operands[-1].append(value_55)
                            value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_54, value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = _roots.keep(_Vector([value_41, value_49, value_57], 3))
                            local_t2p_l21497_162d2535bb_58 = _roots.bind(_Cell(value_58))
                        value_60 = _roots.keep(local_t2p_l21497_162d2535bb_58)
                        value_61 = _roots.keep(value_60)
                    value_62 = _Cell(value_61)
                    _roots.operands[-1].append(value_62)
                    value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_62)
                    _roots.operands[-1].append(value_63)
                    value_11 = value_63
                value_64 = _Cell(value_11)
                _roots.operands[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_64)
            with _roots.heap.statement_context:
                value_66 = local_t2p_l21495_bffdeda3ed_1.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l21494_54b74355c1_0.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                def value_70(capture0):
                    def invoke(argument1):
                        return unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_c8177efb19(state, capture0, _Cell(argument1))
                    def clone():
                        value_71 = capture0.get()
                        value_72 = _Cell(value_71)
                        return value_70(value_72)
                    return _Function(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_c8177efb19, invoke, clone, state._function_code(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_c8177efb19), (state, capture0,))
                value_73 = _roots.keep(value_70(value_69))
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_67, value_74)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6af7455945 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_6af7455945(state, local_t2p_l21525_a6ea93886a_0, local_t2p_l21526_1f4ebe0e16_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_6af7455945"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6af7455945, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f5fe2feceb55
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6af7455945:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_a as unit_f5fe2feceb55
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6af7455945 = True
    with state._heap.frame(state, (local_t2p_l21525_a6ea93886a_0, local_t2p_l21526_1f4ebe0e16_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21526_1f4ebe0e16_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l21526_1f4ebe0e16_1.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l21527_3470ab5e41_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l21527_3470ab5e41_7.get()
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
                        local_t2p_l21528_42759f846a_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l21527_3470ab5e41_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21528_42759f846a_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l21529_ed253529b0_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l21529_ed253529b0_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l21527_3470ab5e41_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21528_42759f846a_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l21526_1f4ebe0e16_1.get()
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
                            local_t2p_l21530_a71ef55d78_39 = _roots.bind(_Cell(value_39))
                        value_41 = _roots.keep(local_t2p_l21530_a71ef55d78_39)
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
                value_48 = local_t2p_l21526_1f4ebe0e16_1.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l21525_a6ea93886a_0.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                def value_52(capture0):
                    def invoke(argument1):
                        return unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_e297f5119f(state, capture0, _Cell(argument1))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _Cell(value_53)
                        return value_52(value_54)
                    return _Function(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_e297f5119f, invoke, clone, state._function_code(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_e297f5119f), (state, capture0,))
                value_55 = _roots.keep(value_52(value_51))
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_49, value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98(state, local_t2p_l21575_6267925ddd_0, local_t2p_l21576_94f569ee8a_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98, unit_7abfbabf4551, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_c as unit_7abfbabf4551
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98 = True
    with state._heap.frame(state, (local_t2p_l21575_6267925ddd_0, local_t2p_l21576_94f569ee8a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21576_94f569ee8a_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21575_6267925ddd_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_6424dd7f19(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_6424dd7f19, invoke, clone, state._function_code(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_6424dd7f19), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(0.0)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_4, value_11, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ff9781f40e = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_ff9781f40e(state, local_t2p_l21591_4ff7a2969e_0, local_t2p_l21592_64d4a33797_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_ff9781f40e"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ff9781f40e, unit_8374fdf7fdd7, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ff9781f40e:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_2 as unit_8374fdf7fdd7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ff9781f40e = True
    with state._heap.frame(state, (local_t2p_l21591_4ff7a2969e_0, local_t2p_l21592_64d4a33797_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21592_64d4a33797_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("failure_5952")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21592_64d4a33797_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21592_64d4a33797_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21591_4ff7a2969e_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_58809d4ef0(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_58809d4ef0, invoke, clone, state._function_code(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_58809d4ef0), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7eee4455a6 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_7eee4455a6(state, local_t2p_l21593_26909afcd7_0, local_t2p_l21594_29935967d0_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_7eee4455a6"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7eee4455a6, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7eee4455a6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7eee4455a6 = True
    with state._heap.frame(state, (local_t2p_l21593_26909afcd7_0, local_t2p_l21594_29935967d0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21594_29935967d0_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("failure_5952")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("failure")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_4, value_5, value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21594_29935967d0_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21593_26909afcd7_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return fn_t2p_main_apps_desktop_src_fatal_recovery_ff9781f40e(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(fn_t2p_main_apps_desktop_src_fatal_recovery_ff9781f40e, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_fatal_recovery_ff9781f40e), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c8246d6dca = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c8246d6dca(state, local_t2p_l21618_1af4c02f7c_0, local_t2p_l21619_bc24c4981a_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c8246d6dca"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c8246d6dca, unit_7abfbabf4551, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c8246d6dca:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_c as unit_7abfbabf4551
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c8246d6dca = True
    with state._heap.frame(state, (local_t2p_l21618_1af4c02f7c_0, local_t2p_l21619_bc24c4981a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21619_bc24c4981a_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("source_5726")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21619_bc24c4981a_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21619_bc24c4981a_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21618_1af4c02f7c_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_d76dcd1d98(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_d76dcd1d98, invoke, clone, state._function_code(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_d76dcd1d98), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e38ea0ff4f = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_e38ea0ff4f(state, local_t2p_l21626_c441a347cb_0, local_t2p_l21627_619e427620_1, local_t2p_l21628_ce969640f7_2):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_e38ea0ff4f"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e38ea0ff4f, unit_978244ecfe9e, unit_a28d0c353178, unit_b266d8be5fbd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e38ea0ff4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_b as unit_b266d8be5fbd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e38ea0ff4f = True
    with state._heap.frame(state, (local_t2p_l21626_c441a347cb_0, local_t2p_l21627_619e427620_1, local_t2p_l21628_ce969640f7_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l21627_619e427620_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l21628_ce969640f7_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l21629_d3f34ef1e1_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_13 = local_t2p_l21629_d3f34ef1e1_9.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell("@t2:async:5710:5724:parameterInput")
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l21628_ce969640f7_2.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(0.0)
                            _roots.operands[-1].append(value_18)
                            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_14, value_15, value_20)
                        with _roots.heap.statement_context:
                            value_22 = local_t2p_l21629_d3f34ef1e1_9.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell("@t2:async:5726:5751:parameterInput")
                            _roots.operands[-1].append(value_24)
                            value_25 = local_t2p_l21628_ce969640f7_2.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(1.0)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_26, value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_23, value_24, value_29)
                        with _roots.heap.statement_context:
                            value_31 = local_t2p_l21629_d3f34ef1e1_9.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("error_5710")
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("error")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(True)
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_32, value_33, value_34, value_35)
                        with _roots.heap.statement_context:
                            value_37 = local_t2p_l21629_d3f34ef1e1_9.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("source_5726")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell("source")
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(True)
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_38, value_39, value_40, value_41)
                        with _roots.heap.statement_context:
                            value_43 = local_t2p_l21629_d3f34ef1e1_9.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = local_t2p_l21626_c441a347cb_0.get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            def value_47(capture0):
                                def invoke(argument1):
                                    return unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_9ab541288d(state, capture0, _Cell(argument1))
                                def clone():
                                    value_48 = capture0.get()
                                    value_49 = _Cell(value_48)
                                    return value_47(value_49)
                                return _Function(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_9ab541288d, invoke, clone, state._function_code(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_9ab541288d), (state, capture0,))
                            value_50 = _roots.keep(value_47(value_46))
                            value_51 = _Cell(value_50)
                            _roots.operands[-1].append(value_51)
                            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_44, value_51)
                            _roots.operands[-1].append(value_52)
                            raise _Return(value_52)
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21630_d7b7d5ef3f_52 = _roots.bind(_Cell(value_12.value))
                                with _roots.heap.statement_context:
                                    value_54 = local_t2p_l21629_d3f34ef1e1_9.get()
                                    _roots.operands[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _roots.operands[-1].append(value_55)
                                    value_56 = local_t2p_l21630_d7b7d5ef3f_52.get()
                                    _roots.operands[-1].append(value_56)
                                    value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _roots.operands[-1].append(value_58)
                                    value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_55, value_58)
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l21629_d3f34ef1e1_9.get()
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_61)
                                    _roots.operands[-1].append(value_62)
                                    raise _Return(value_62)
                        else:
                            raise
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            return None
        except _Return as returned:
            return returned.value
