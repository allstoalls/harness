# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_846ffa1f24 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_846ffa1f24(state, local_t2p_l21305_1e0895ad2d_0, local_t2p_l21306_e4b21473f2_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_846ffa1f24"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_846ffa1f24, unit_a28d0c353178, unit_e39819493e77
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_846ffa1f24:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_846ffa1f24 = True
    with state._heap.frame(state, (local_t2p_l21305_1e0895ad2d_0, local_t2p_l21306_e4b21473f2_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21306_e4b21473f2_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21305_1e0895ad2d_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7209e1baef = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_7209e1baef(state, local_t2p_l21316_4e0c5e0ae6_0, local_t2p_l21317_747245a57a_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_7209e1baef"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7209e1baef, unit_232313f05355, unit_8374fdf7fdd7, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7209e1baef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_2 as unit_8374fdf7fdd7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7209e1baef = True
    with state._heap.frame(state, (local_t2p_l21316_4e0c5e0ae6_0, local_t2p_l21317_747245a57a_1,)) as _roots:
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
                        local_t2p_l21318_31fce2c1c6_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l21318_31fce2c1c6_5.get()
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
                        local_t2p_l21319_2194089780_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l21318_31fce2c1c6_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l21319_2194089780_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l21320_fbab31b07a_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l21320_fbab31b07a_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l21318_31fce2c1c6_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l21319_2194089780_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = local_t2p_l21317_747245a57a_1.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("failure_5522")
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_33, value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _roots.keep(_Vector([value_36], 1))
                            local_t2p_l21321_cdd3041ae3_37 = _roots.bind(_Cell(value_37))
                        value_39 = _roots.keep(local_t2p_l21321_cdd3041ae3_37)
                        value_40 = _roots.keep(value_39)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = _roots.keep(value_42)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l21317_747245a57a_1.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l21316_4e0c5e0ae6_0.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0):
                    def invoke(argument1):
                        return unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_afd87c6a4e(state, capture0, _Cell(argument1))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        return value_48(value_50)
                    return _Function(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_afd87c6a4e, invoke, clone, state._function_code(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_afd87c6a4e), (state, capture0,))
                value_51 = _roots.keep(value_48(value_47))
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_45, value_52)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a85fd831b = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_7a85fd831b(state, local_t2p_l21322_1e987c39f1_0, local_t2p_l21323_3dd2243326_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_7a85fd831b"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a85fd831b, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a85fd831b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a85fd831b = True
    with state._heap.frame(state, (local_t2p_l21322_1e987c39f1_0, local_t2p_l21323_3dd2243326_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21323_3dd2243326_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21322_1e987c39f1_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return fn_t2p_main_apps_desktop_src_fatal_recovery_7209e1baef(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(fn_t2p_main_apps_desktop_src_fatal_recovery_7209e1baef, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_fatal_recovery_7209e1baef), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8(state, local_t2p_l21330_091672041f_0, local_t2p_l21331_7a5810d91a_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8, unit_232313f05355, unit_4ee3817c82d0, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8 = True
    with state._heap.frame(state, (local_t2p_l21330_091672041f_0, local_t2p_l21331_7a5810d91a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l21331_7a5810d91a_1.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell("operations")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l21332_4d2c8c9121_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l21332_4d2c8c9121_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "restart"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l21333_91a19a920c_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l21332_4d2c8c9121_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l21333_91a19a920c_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l21334_105f6136f6_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l21334_105f6136f6_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l21332_4d2c8c9121_8.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l21333_91a19a920c_16.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = _Vector([], 0)
                            local_t2p_l21335_8439801815_35 = _roots.bind(_Cell(value_35))
                        finally:
                            _roots.heap.poll()
                        value_37 = _roots.keep(local_t2p_l21335_8439801815_35)
                        value_38 = _roots.keep(value_37)
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_28, value_31, value_34, value_39)
                    _roots.operands[-1].append(value_40)
                    value_41 = _roots.keep(value_40)
            with _roots.heap.statement_context:
                value_42 = local_t2p_l21331_7a5810d91a_1.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l21330_091672041f_0.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                def value_46(capture0):
                    def invoke(argument1):
                        return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_0d10e04562(state, capture0, _Cell(argument1))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        return value_46(value_48)
                    return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_0d10e04562, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_0d10e04562), (state, capture0,))
                value_49 = _roots.keep(value_46(value_45))
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_43, value_50)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2207a81ec9 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_2207a81ec9(state, local_t2p_l21478_100120c224_0, local_t2p_l21479_bbf57351b1_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_2207a81ec9"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2207a81ec9, unit_232313f05355, unit_4ee3817c82d0, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2207a81ec9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2207a81ec9 = True
    with state._heap.frame(state, (local_t2p_l21478_100120c224_0, local_t2p_l21479_bbf57351b1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l21479_bbf57351b1_1.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell("buttons_3936")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_4, value_5)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l21480_cdb58f266e_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l21480_cdb58f266e_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = "push"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_10, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l21481_5acce61615_14 = _roots.bind(_Cell(value_14))
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l21480_cdb58f266e_6.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l21481_5acce61615_14.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_18, value_21)
                        _roots.operands[-1].append(value_22)
                        local_t2p_l21482_5c9b1354bc_22 = _roots.bind(_Cell(value_22))
                    value_24 = local_t2p_l21482_5c9b1354bc_22.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l21480_cdb58f266e_6.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l21481_5acce61615_14.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_33 = local_t2p_l21479_bbf57351b1_1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("messages_3632")
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("getDiagnosticReport")
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l21483_ab0faa21bb_41 = _roots.bind(_Cell(value_41))
                        value_43 = _roots.keep(local_t2p_l21483_ab0faa21bb_41)
                        value_44 = _roots.keep(value_43)
                    value_45 = _Cell(value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_26, value_29, value_32, value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = _roots.keep(value_46)
            with _roots.heap.statement_context:
                value_48 = local_t2p_l21479_bbf57351b1_1.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l21478_100120c224_0.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                def value_52(capture0):
                    def invoke(argument1):
                        return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d(state, capture0, _Cell(argument1))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _Cell(value_53)
                        return value_52(value_54)
                    return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d), (state, capture0,))
                value_55 = _roots.keep(value_52(value_51))
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_49, value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_04958408ad = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_04958408ad(state, local_t2p_l21612_208555bdf8_0, local_t2p_l21613_3dfe35df15_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_04958408ad"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_04958408ad, unit_4ee3817c82d0, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_04958408ad:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_04958408ad = True
    with state._heap.frame(state, (local_t2p_l21612_208555bdf8_0, local_t2p_l21613_3dfe35df15_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21613_3dfe35df15_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("path_5792")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("path")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_4, value_5, value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21613_3dfe35df15_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21612_208555bdf8_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_f7dfb6fff5(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_f7dfb6fff5, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_f7dfb6fff5), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_17)
            return None
        except _Return as returned:
            return returned.value
