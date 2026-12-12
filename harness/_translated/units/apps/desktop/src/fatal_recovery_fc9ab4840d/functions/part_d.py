# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5116fbbee5 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_5116fbbee5(state, local_t2p_l21324_ab0e2378ff_0, local_t2p_l21325_2a42f18e3f_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_5116fbbee5"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5116fbbee5, unit_a28d0c353178, unit_fd4515f40dc6
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5116fbbee5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_6 as unit_fd4515f40dc6
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5116fbbee5 = True
    with state._heap.frame(state, (local_t2p_l21324_ab0e2378ff_0, local_t2p_l21325_2a42f18e3f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21325_2a42f18e3f_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("failure_5522")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21325_2a42f18e3f_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21325_2a42f18e3f_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21324_ab0e2378ff_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_7a85fd831b(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_7a85fd831b, invoke, clone, state._function_code(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_7a85fd831b), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ee6673f6c7 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_ee6673f6c7(state, local_t2p_l21336_ebda82c870_0, local_t2p_l21337_fbadab6278_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_ee6673f6c7"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ee6673f6c7, unit_a28d0c353178, unit_fd4515f40dc6
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ee6673f6c7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_6 as unit_fd4515f40dc6
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ee6673f6c7 = True
    with state._heap.frame(state, (local_t2p_l21336_ebda82c870_0, local_t2p_l21337_fbadab6278_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21337_fbadab6278_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21337_fbadab6278_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21336_ebda82c870_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8, invoke, clone, state._function_code(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_4, value_8, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9e0829af5 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c9e0829af5(state, local_t2p_l21422_39ae454452_0, local_t2p_l21423_d1bc24abc2_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c9e0829af5"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9e0829af5, unit_a28d0c353178, unit_f119a8c31c2a
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9e0829af5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_0 as unit_f119a8c31c2a
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9e0829af5 = True
    with state._heap.frame(state, (local_t2p_l21422_39ae454452_0, local_t2p_l21423_d1bc24abc2_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21423_d1bc24abc2_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21423_d1bc24abc2_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21422_39ae454452_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_783a38f7c9(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_783a38f7c9, invoke, clone, state._function_code(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_783a38f7c9), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_4, value_8, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_63963b957d = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_63963b957d(state, local_t2p_l21459_6a5f5eac85_0, local_t2p_l21460_10d0230f42_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_63963b957d"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_63963b957d, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f5fe2feceb55
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_63963b957d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_a as unit_f5fe2feceb55
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_63963b957d = True
    with state._heap.frame(state, (local_t2p_l21459_6a5f5eac85_0, local_t2p_l21460_10d0230f42_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21460_10d0230f42_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = "response"
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5,))
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21460_10d0230f42_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21459_6a5f5eac85_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_a34c8d2b94(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_a34c8d2b94, invoke, clone, state._function_code(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_a34c8d2b94), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_49024b6a27 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_49024b6a27(state, local_t2p_l21465_5935aa7ac4_0, local_t2p_l21466_9849e5340f_1, local_t2p_l21467_6c0b66eb07_2, local_t2p_l21468_6efd74bb3f_3):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_49024b6a27"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_49024b6a27, unit_978244ecfe9e, unit_f5fe2feceb55
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_49024b6a27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_a as unit_f5fe2feceb55
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_49024b6a27 = True
    with state._heap.frame(state, (local_t2p_l21465_5935aa7ac4_0, local_t2p_l21466_9849e5340f_1, local_t2p_l21467_6c0b66eb07_2, local_t2p_l21468_6efd74bb3f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21466_9849e5340f_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l21468_6efd74bb3f_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21465_5935aa7ac4_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21468_6efd74bb3f_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l21468_6efd74bb3f_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(1.0)
                _roots.operands[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l21468_6efd74bb3f_3.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(2.0)
                _roots.operands[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_24, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_56a8537d7f(state, value_7, value_9, value_12, value_17, value_22, value_27)
                _roots.operands[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4e818ad373 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_4e818ad373(state, local_t2p_l21506_250e758ec8_0, local_t2p_l21507_073a5b6c26_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_4e818ad373"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4e818ad373, unit_a28d0c353178, unit_f119a8c31c2a
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4e818ad373:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_0 as unit_f119a8c31c2a
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4e818ad373 = True
    with state._heap.frame(state, (local_t2p_l21506_250e758ec8_0, local_t2p_l21507_073a5b6c26_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21507_073a5b6c26_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("addressInUse_3871")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("addressInUse")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_4, value_5, value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21507_073a5b6c26_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("buttons_3936")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("buttons")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(False)
                _roots.operands[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_10, value_11, value_12, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l21507_073a5b6c26_1.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("reportButton_4138")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("reportButton")
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(False)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_16, value_17, value_18, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l21507_073a5b6c26_1.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("response_4312")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("response")
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(False)
                _roots.operands[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_22, value_23, value_24, value_25)
            with _roots.heap.statement_context:
                value_27 = local_t2p_l21507_073a5b6c26_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l21506_250e758ec8_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1):
                        return unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_fb9b2dff6d(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_fb9b2dff6d, invoke, clone, state._function_code(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_fb9b2dff6d), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_28, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b422def723 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_b422def723(state, local_t2p_l21622_3cdf7c0f57_0, local_t2p_l21623_68f5ae80a2_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_b422def723"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b422def723, unit_3d388330bb52, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b422def723:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_5 as unit_3d388330bb52
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b422def723 = True
    with state._heap.frame(state, (local_t2p_l21622_3cdf7c0f57_0, local_t2p_l21623_68f5ae80a2_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21623_68f5ae80a2_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("error_5710")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21623_68f5ae80a2_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21623_68f5ae80a2_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21622_3cdf7c0f57_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_4a66e95097(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_4a66e95097, invoke, clone, state._function_code(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_4a66e95097), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_8ee3f69f28 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_8ee3f69f28(state, local_t2p_l21652_889ba405a6_0, local_t2p_l21653_c86ef41f4c_1, local_t2p_l21654_e149df24fe_2, local_t2p_l21655_8eb6926f8d_3, local_t2p_l21656_b6dfc77d16_4, local_t2p_l21657_2c547f51e9_5):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_8ee3f69f28"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_8ee3f69f28, unit_978244ecfe9e, unit_b79ceab37471
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_8ee3f69f28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_f as unit_b79ceab37471
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_8ee3f69f28 = True
    with state._heap.frame(state, (local_t2p_l21652_889ba405a6_0, local_t2p_l21653_c86ef41f4c_1, local_t2p_l21654_e149df24fe_2, local_t2p_l21655_8eb6926f8d_3, local_t2p_l21656_b6dfc77d16_4, local_t2p_l21657_2c547f51e9_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l21652_889ba405a6_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21653_c86ef41f4c_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21657_2c547f51e9_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21654_e149df24fe_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l21655_8eb6926f8d_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l21657_2c547f51e9_5.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_66be2d2d0a(state, value_8, value_10, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value
