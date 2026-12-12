# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0df94f521d = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_0df94f521d(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_0df94f521d"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0df94f521d, unit_5f1acd6a945c, unit_afd21d0d0bfb, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0df94f521d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src import fatal_recovery_fc9ab4840d as unit_afd21d0d0bfb
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0df94f521d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_15b68ee82b = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_15b68ee82b(state, local_t2p_l21338_385775f6bb_0, local_t2p_l21339_d1043df4da_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_15b68ee82b"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_15b68ee82b, unit_232313f05355, unit_27c4b0f4dc35, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_15b68ee82b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_d as unit_27c4b0f4dc35
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_15b68ee82b = True
    with state._heap.frame(state, (local_t2p_l21338_385775f6bb_0, local_t2p_l21339_d1043df4da_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21339_d1043df4da_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l21339_d1043df4da_1.get()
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
                        local_t2p_l21340_bfb48b9827_10 = _roots.bind(_Cell(value_10))
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l21340_bfb48b9827_10.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = "disablePlugins"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_14, value_17)
                        _roots.operands[-1].append(value_18)
                        local_t2p_l21341_dd1e7387ec_18 = _roots.bind(_Cell(value_18))
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l21340_bfb48b9827_10.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l21341_dd1e7387ec_18.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_22, value_25)
                        _roots.operands[-1].append(value_26)
                        local_t2p_l21342_b3d2e441b1_26 = _roots.bind(_Cell(value_26))
                    value_28 = local_t2p_l21342_b3d2e441b1_26.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21340_bfb48b9827_10.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = local_t2p_l21341_dd1e7387ec_18.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _roots.operands[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = _Vector([], 0)
                            local_t2p_l21343_52e4e5a664_37 = _roots.bind(_Cell(value_37))
                        finally:
                            _roots.heap.poll()
                        value_39 = _roots.keep(local_t2p_l21343_52e4e5a664_37)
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
                value_46 = local_t2p_l21339_d1043df4da_1.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l21338_385775f6bb_0.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                def value_50(capture0):
                    def invoke(argument1):
                        return unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_ee6673f6c7(state, capture0, _Cell(argument1))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        return value_50(value_52)
                    return _Function(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_ee6673f6c7, invoke, clone, state._function_code(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_ee6673f6c7), (state, capture0,))
                value_53 = _roots.keep(value_50(value_49))
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_47, value_54)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5f14a062ec = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_5f14a062ec(state, local_t2p_l21398_2cb624ec51_0, local_t2p_l21399_977f763e26_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_5f14a062ec"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5f14a062ec, unit_7b3fe7ddb961, unit_a28d0c353178, unit_b79ceab37471, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5f14a062ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_f as unit_b79ceab37471
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5f14a062ec = True
    with state._heap.frame(state, (local_t2p_l21398_2cb624ec51_0, local_t2p_l21399_977f763e26_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21399_977f763e26_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21399_977f763e26_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("response_4312")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = 0.0
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_10,))
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_9, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_14,))
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_16)
            with _roots.heap.statement_context:
                value_18 = local_t2p_l21399_977f763e26_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l21398_2cb624ec51_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                def value_22(capture0):
                    def invoke(argument1):
                        return unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_6b772f57b8(state, capture0, _Cell(argument1))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _Cell(value_23)
                        return value_22(value_24)
                    return _Function(unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_6b772f57b8, invoke, clone, state._function_code(unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_6b772f57b8), (state, capture0,))
                value_25 = _roots.keep(value_22(value_21))
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b55b23c06 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_6b55b23c06(state, local_t2p_l21461_e0cc410179_0, local_t2p_l21462_f601b4e1f7_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_6b55b23c06"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b55b23c06, unit_232313f05355, unit_27c4b0f4dc35, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b55b23c06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_d as unit_27c4b0f4dc35
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b55b23c06 = True
    with state._heap.frame(state, (local_t2p_l21461_e0cc410179_0, local_t2p_l21462_f601b4e1f7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21462_f601b4e1f7_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("@t2:async:4310:4322:objectPattern")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21462_f601b4e1f7_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_4, value_5, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l21462_f601b4e1f7_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("@t2:async:4310:4322:excludedKeys")
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_6752_c2589d141a(state, value_14, value_15)
            with _roots.heap.statement_context:
                value_17 = local_t2p_l21462_f601b4e1f7_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l21461_e0cc410179_0.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0):
                    def invoke(argument1):
                        return unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_63963b957d(state, capture0, _Cell(argument1))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        return value_21(value_23)
                    return _Function(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_63963b957d, invoke, clone, state._function_code(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_63963b957d), (state, capture0,))
                value_24 = _roots.keep(value_21(value_20))
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_18, value_25)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0055b1061c = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_0055b1061c(state, local_t2p_l21562_8a6fcb1fac_0, local_t2p_l21563_f457707e96_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_0055b1061c"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0055b1061c, unit_96dfa04f272c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0055b1061c:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0055b1061c = True
    with state._heap.frame(state, (local_t2p_l21562_8a6fcb1fac_0, local_t2p_l21563_f457707e96_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21563_f457707e96_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21563_f457707e96_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("@t2:async:3523:3548:parameterInput")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21563_f457707e96_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21562_8a6fcb1fac_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_ef5788e68e(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_ef5788e68e, invoke, clone, state._function_code(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_ef5788e68e), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6fd64a320e = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_6fd64a320e(state, local_t2p_l21614_819adf36d1_0, local_t2p_l21615_c0abdbfd07_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_6fd64a320e"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6fd64a320e, unit_a28d0c353178, unit_e39819493e77, unit_fd4515f40dc6
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6fd64a320e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_6 as unit_fd4515f40dc6
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6fd64a320e = True
    with state._heap.frame(state, (local_t2p_l21614_819adf36d1_0, local_t2p_l21615_c0abdbfd07_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21615_c0abdbfd07_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21614_819adf36d1_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_7eee4455a6(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_7eee4455a6, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_7eee4455a6), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_4, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l21615_c0abdbfd07_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l21614_819adf36d1_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_04958408ad(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_04958408ad, invoke, clone, state._function_code(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_04958408ad), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_21)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4fba313bb0 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_4fba313bb0(state, local_t2p_l21640_ee588eb7c0_0, local_t2p_l21641_cd21143bf4_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_4fba313bb0"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4fba313bb0, unit_a28d0c353178, unit_f5fe2feceb55
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4fba313bb0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_a as unit_f5fe2feceb55
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4fba313bb0 = True
    with state._heap.frame(state, (local_t2p_l21640_ee588eb7c0_0, local_t2p_l21641_cd21143bf4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21641_cd21143bf4_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21640_ee588eb7c0_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_7a076ab6de(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_7a076ab6de, invoke, clone, state._function_code(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_7a076ab6de), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e28580d0f5 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_e28580d0f5(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_e28580d0f5"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e28580d0f5, unit_afd21d0d0bfb
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e28580d0f5:
        from harness._translated.units.apps.desktop.src import fatal_recovery_fc9ab4840d as unit_afd21d0d0bfb
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e28580d0f5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_fcc234efb1 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_fcc234efb1(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_fcc234efb1"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_fcc234efb1, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_fcc234efb1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_fcc234efb1 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("CRASH_REPORT_WAIT_MS")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value
