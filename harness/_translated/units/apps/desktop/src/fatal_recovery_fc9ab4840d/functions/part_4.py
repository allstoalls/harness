# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b6e314311 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_6b6e314311(state, local_t2p_l21360_e717d15f0b_0, local_t2p_l21361_82462f88b5_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_6b6e314311"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b6e314311, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b6e314311:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6b6e314311 = True
    with state._heap.frame(state, (local_t2p_l21360_e717d15f0b_0, local_t2p_l21361_82462f88b5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21361_82462f88b5_1.get()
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

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5a01e47cbf = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_5a01e47cbf(state, local_t2p_l21362_b0d2f1b28c_0, local_t2p_l21363_49fa71cf8f_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_5a01e47cbf"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5a01e47cbf, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5a01e47cbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5a01e47cbf = True
    with state._heap.frame(state, (local_t2p_l21362_b0d2f1b28c_0, local_t2p_l21363_49fa71cf8f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l21363_49fa71cf8f_1.get()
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
                        local_t2p_l21364_5791df30df_8 = _roots.bind(_Cell(value_8))
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l21364_5791df30df_8.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = "exit"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_12, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l21365_b2ab7cd56f_16 = _roots.bind(_Cell(value_16))
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l21364_5791df30df_8.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l21365_b2ab7cd56f_16.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_20, value_23)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l21366_db273aefda_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l21366_db273aefda_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l21364_5791df30df_8.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l21365_b2ab7cd56f_16.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = _Vector([], 0)
                            local_t2p_l21367_24e7e4b923_35 = _roots.bind(_Cell(value_35))
                        finally:
                            _roots.heap.poll()
                        value_37 = _roots.keep(local_t2p_l21367_24e7e4b923_35)
                        value_38 = _roots.keep(value_37)
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_28, value_31, value_34, value_39)
                    _roots.operands[-1].append(value_40)
                    value_41 = _roots.keep(value_40)
            with _roots.heap.statement_context:
                value_42 = local_t2p_l21363_49fa71cf8f_1.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l21362_b0d2f1b28c_0.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                def value_46(capture0):
                    def invoke(argument1):
                        return fn_t2p_main_apps_desktop_src_fatal_recovery_6b6e314311(state, capture0, _Cell(argument1))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        return value_46(value_48)
                    return _Function(fn_t2p_main_apps_desktop_src_fatal_recovery_6b6e314311, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_fatal_recovery_6b6e314311), (state, capture0,))
                value_49 = _roots.keep(value_46(value_45))
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_43, value_50)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c26e3bfd51 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c26e3bfd51(state, local_t2p_l21438_06b181f303_0, local_t2p_l21439_25467a9366_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c26e3bfd51"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c26e3bfd51, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_b457f8ac08ad, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c26e3bfd51:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c26e3bfd51 = True
    with state._heap.frame(state, (local_t2p_l21438_06b181f303_0, local_t2p_l21439_25467a9366_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21439_25467a9366_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21439_25467a9366_1.get()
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
                value_15 = "ready"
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
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_21)
            with _roots.heap.statement_context:
                value_23 = local_t2p_l21439_25467a9366_1.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l21438_06b181f303_0.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0):
                    def invoke(argument1):
                        return unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_02758c9682(state, capture0, _Cell(argument1))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        return value_27(value_29)
                    return _Function(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_02758c9682, invoke, clone, state._function_code(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_02758c9682), (state, capture0,))
                value_30 = _roots.keep(value_27(value_26))
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_31)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0f47d67cd8 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_0f47d67cd8(state, local_t2p_l21488_f3487550fb_0, local_t2p_l21489_d2d291cd91_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_0f47d67cd8"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0f47d67cd8, unit_a28d0c353178, unit_e39819493e77
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0f47d67cd8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0f47d67cd8 = True
    with state._heap.frame(state, (local_t2p_l21488_f3487550fb_0, local_t2p_l21489_d2d291cd91_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21489_d2d291cd91_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("reportButton_4138")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21489_d2d291cd91_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21489_d2d291cd91_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21488_f3487550fb_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_2a3a76b939(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_2a3a76b939, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_2a3a76b939), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_aaa9a47133 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_aaa9a47133(state, local_t2p_l21518_054f38a899_0, local_t2p_l21519_58886b3b0d_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_aaa9a47133"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_aaa9a47133, unit_a28d0c353178, unit_b79ceab37471
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_aaa9a47133:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_f as unit_b79ceab37471
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_aaa9a47133 = True
    with state._heap.frame(state, (local_t2p_l21518_054f38a899_0, local_t2p_l21519_58886b3b0d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21519_58886b3b0d_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("detail_3762")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21519_58886b3b0d_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21519_58886b3b0d_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21518_054f38a899_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_6e4e4fb246(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_6e4e4fb246, invoke, clone, state._function_code(unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_6e4e4fb246), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b91b9579b5 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_b91b9579b5(state, local_t2p_l21583_84ce806058_0, local_t2p_l21584_f1a8395110_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_b91b9579b5"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b91b9579b5, unit_232313f05355, unit_a28d0c353178, unit_bdbf9f860e48, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b91b9579b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_7 as unit_bdbf9f860e48
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b91b9579b5 = True
    with state._heap.frame(state, (local_t2p_l21583_84ce806058_0, local_t2p_l21584_f1a8395110_1,)) as _roots:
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
                        local_t2p_l21585_49192137bc_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l21585_49192137bc_5.get()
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
                        local_t2p_l21586_5fb2c4e335_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l21585_49192137bc_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l21586_5fb2c4e335_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l21587_ec3293f771_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l21587_ec3293f771_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l21585_49192137bc_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l21586_5fb2c4e335_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = "dsh desktop: crash report failed"
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_32,))
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = local_t2p_l21584_f1a8395110_1.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell("failure_5952")
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_36, value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _roots.keep(_Vector([value_34, value_39], 2))
                            local_t2p_l21588_4bcc26edaf_40 = _roots.bind(_Cell(value_40))
                        value_42 = _roots.keep(local_t2p_l21588_4bcc26edaf_40)
                        value_43 = _roots.keep(value_42)
                    value_44 = _Cell(value_43)
                    _roots.operands[-1].append(value_44)
                    value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = _roots.keep(value_45)
            with _roots.heap.statement_context:
                value_47 = local_t2p_l21584_f1a8395110_1.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l21583_84ce806058_0.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                def value_51(capture0):
                    def invoke(argument1):
                        return unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_8d609dd440(state, capture0, _Cell(argument1))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        return value_51(value_53)
                    return _Function(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_8d609dd440, invoke, clone, state._function_code(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_8d609dd440), (state, capture0,))
                value_54 = _roots.keep(value_51(value_50))
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_48, value_55)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_cd70f48243 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_cd70f48243(state, local_t2p_l21666_26d5beaaf2_0, local_t2p_l21667_f0d3c4c977_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_cd70f48243"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_cd70f48243, unit_3d388330bb52, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_cd70f48243:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_5 as unit_3d388330bb52
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_cd70f48243 = True
    with state._heap.frame(state, (local_t2p_l21666_26d5beaaf2_0, local_t2p_l21667_f0d3c4c977_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21667_f0d3c4c977_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21666_26d5beaaf2_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_233accb236(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_233accb236, invoke, clone, state._function_code(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_233accb236), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_eb8ea6ac00 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_eb8ea6ac00(state, local_t2p_l21668_d358dae0c3_0, local_t2p_l21669_9881411695_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_eb8ea6ac00"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_eb8ea6ac00, unit_a28d0c353178, unit_f08feb880a07
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_eb8ea6ac00:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_3 as unit_f08feb880a07
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_eb8ea6ac00 = True
    with state._heap.frame(state, (local_t2p_l21668_d358dae0c3_0, local_t2p_l21669_9881411695_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21669_9881411695_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21668_d358dae0c3_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_4fba313bb0(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_4fba313bb0, invoke, clone, state._function_code(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_4fba313bb0), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_11469_4caf3c4e6b(state, value_4, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l21669_9881411695_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l21668_d358dae0c3_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return fn_t2p_main_apps_desktop_src_fatal_recovery_cd70f48243(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(fn_t2p_main_apps_desktop_src_fatal_recovery_cd70f48243, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_fatal_recovery_cd70f48243), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_21)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a617a342f = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_1a617a342f(state, local_t2p_l21674_b08e09896e_0, local_t2p_l21675_3d33590158_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_1a617a342f"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a617a342f, unit_a28d0c353178, unit_b457f8ac08ad
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a617a342f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a617a342f = True
    with state._heap.frame(state, (local_t2p_l21674_b08e09896e_0, local_t2p_l21675_3d33590158_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21675_3d33590158_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("report_6113")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21675_3d33590158_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21675_3d33590158_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21674_b08e09896e_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_c06772450a(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_c06772450a, invoke, clone, state._function_code(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_c06772450a), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value
