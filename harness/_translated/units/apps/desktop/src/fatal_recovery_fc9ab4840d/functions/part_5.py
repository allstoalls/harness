# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7d23b19b69 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_7d23b19b69(state, local_t2p_l21298_767382da95_0, local_t2p_l21299_6ff90d4fa0_1, local_t2p_l21300_c981a33379_2):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_7d23b19b69"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7d23b19b69, unit_96dfa04f272c
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7d23b19b69:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7d23b19b69 = True
    with state._heap.frame(state, (local_t2p_l21298_767382da95_0, local_t2p_l21299_6ff90d4fa0_1, local_t2p_l21300_c981a33379_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l21298_767382da95_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21299_6ff90d4fa0_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_3ab1f5e4d6(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7(state, local_t2p_l21400_da57b0a01c_0, local_t2p_l21401_1726a0c3ce_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7, unit_a28d0c353178, unit_fd4515f40dc6
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_6 as unit_fd4515f40dc6
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7 = True
    with state._heap.frame(state, (local_t2p_l21400_da57b0a01c_0, local_t2p_l21401_1726a0c3ce_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21401_1726a0c3ce_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21400_da57b0a01c_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a7581e1f29 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_a7581e1f29(state, local_t2p_l21413_1b55c1e252_0, local_t2p_l21414_d9773fd818_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_a7581e1f29"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a7581e1f29, unit_96dfa04f272c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a7581e1f29:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a7581e1f29 = True
    with state._heap.frame(state, (local_t2p_l21413_1b55c1e252_0, local_t2p_l21414_d9773fd818_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21414_d9773fd818_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21413_1b55c1e252_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_c1c1726cb7(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_c1c1726cb7, invoke, clone, state._function_code(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_c1c1726cb7), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_78d099b376 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_78d099b376(state, local_t2p_l21448_17fcd568bc_0, local_t2p_l21449_eb8550b096_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_78d099b376"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_78d099b376, unit_a28d0c353178, unit_f119a8c31c2a
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_78d099b376:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_0 as unit_f119a8c31c2a
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_78d099b376 = True
    with state._heap.frame(state, (local_t2p_l21448_17fcd568bc_0, local_t2p_l21449_eb8550b096_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21449_eb8550b096_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21448_17fcd568bc_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_c5450a0551(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_c5450a0551, invoke, clone, state._function_code(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_c5450a0551), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9e147490a1 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_9e147490a1(state, local_t2p_l21533_945127dc27_0, local_t2p_l21534_ba1fc76554_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_9e147490a1"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9e147490a1, unit_232313f05355, unit_4ee3817c82d0, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9e147490a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_9e147490a1 = True
    with state._heap.frame(state, (local_t2p_l21533_945127dc27_0, local_t2p_l21534_ba1fc76554_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21534_ba1fc76554_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l21534_ba1fc76554_1.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l21535_a698922b13_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l21535_a698922b13_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "persist"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l21536_17c4e5f348_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l21535_a698922b13_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21536_17c4e5f348_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l21537_1ab9b1dd10_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l21537_1ab9b1dd10_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l21535_a698922b13_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21536_17c4e5f348_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l21534_ba1fc76554_1.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("error_3507")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = local_t2p_l21534_ba1fc76554_1.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell("source_3523")
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_40, value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_38, value_43], 2))
                            local_t2p_l21538_cb7ee3fddc_44 = _roots.bind(_Cell(value_44))
                        value_46 = _roots.keep(local_t2p_l21538_cb7ee3fddc_44)
                        value_47 = _roots.keep(value_46)
                    value_48 = _Cell(value_47)
                    _roots.operands[-1].append(value_48)
                    value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = _roots.keep(value_49)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_51)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l21534_ba1fc76554_1.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l21533_945127dc27_0.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                def value_57(capture0):
                    def invoke(argument1):
                        return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_bda44558b8(state, capture0, _Cell(argument1))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _Cell(value_58)
                        return value_57(value_59)
                    return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_bda44558b8, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_bda44558b8), (state, capture0,))
                value_60 = _roots.keep(value_57(value_56))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_54, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5110f8adc1 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_5110f8adc1(state, local_t2p_l21547_cee464f97d_0, local_t2p_l21548_9230e651ce_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_5110f8adc1"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5110f8adc1, unit_a28d0c353178, unit_b266d8be5fbd, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5110f8adc1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_b as unit_b266d8be5fbd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5110f8adc1 = True
    with state._heap.frame(state, (local_t2p_l21547_cee464f97d_0, local_t2p_l21548_9230e651ce_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l21548_9230e651ce_1.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l21549_5c0a40f754_5 = _roots.bind(_Cell(value_5))
                    try:
                        value_7 = "reported"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_7,))
                        local_t2p_l21550_5cbbd0729f_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        try:
                            value_10 = True
                            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_10,))
                            local_t2p_l21551_b2d9389abd_11 = _roots.bind(_Cell(value_11))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_13 = local_t2p_l21549_5c0a40f754_5.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l21550_5cbbd0729f_8.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = local_t2p_l21551_b2d9389abd_11.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(True)
                            _roots.operands[-1].append(value_22)
                            value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_15, value_18, value_21, value_22)
                        value_24 = local_t2p_l21551_b2d9389abd_11.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_26 = _roots.keep(value_25)
                    value_27 = _roots.keep(value_26)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l21548_9230e651ce_1.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l21547_cee464f97d_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0):
                    def invoke(argument1):
                        return unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_b887d6baaf(state, capture0, _Cell(argument1))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        return value_32(value_34)
                    return _Function(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_b887d6baaf, invoke, clone, state._function_code(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_b887d6baaf), (state, capture0,))
                value_35 = _roots.keep(value_32(value_31))
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_29, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a1f1c00b0c = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_a1f1c00b0c(state, local_t2p_l21558_808e9364e0_0, local_t2p_l21559_9565e6337d_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_a1f1c00b0c"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a1f1c00b0c, unit_a28d0c353178, unit_bdbf9f860e48
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a1f1c00b0c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_7 as unit_bdbf9f860e48
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a1f1c00b0c = True
    with state._heap.frame(state, (local_t2p_l21558_808e9364e0_0, local_t2p_l21559_9565e6337d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21559_9565e6337d_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("messages_3632")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("messages")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_4, value_5, value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21559_9565e6337d_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("report_3680")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("report")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(False)
                _roots.operands[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_10, value_11, value_12, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l21559_9565e6337d_1.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("detail_3762")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("detail")
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_16, value_17, value_18, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l21559_9565e6337d_1.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("message_3812")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("message")
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(True)
                _roots.operands[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_22, value_23, value_24, value_25)
            with _roots.heap.statement_context:
                value_27 = local_t2p_l21559_9565e6337d_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l21558_808e9364e0_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1):
                        return unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_25954aa19f(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_25954aa19f, invoke, clone, state._function_code(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_25954aa19f), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_28, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4a66e95097 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_4a66e95097(state, local_t2p_l21620_a517617bd1_0, local_t2p_l21621_0906708c79_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_4a66e95097"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4a66e95097, unit_a28d0c353178, unit_e39819493e77
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4a66e95097:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_4a66e95097 = True
    with state._heap.frame(state, (local_t2p_l21620_a517617bd1_0, local_t2p_l21621_0906708c79_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21621_0906708c79_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21621_0906708c79_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("@t2:async:5726:5751:parameterInput")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21621_0906708c79_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21620_a517617bd1_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_c8246d6dca(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_c8246d6dca, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_c8246d6dca), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_233accb236 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_233accb236(state, local_t2p_l21658_36aa293b70_0, local_t2p_l21659_9b5218a4b2_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_233accb236"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_233accb236, unit_232313f05355, unit_27c4b0f4dc35, unit_8bbb157562b1, unit_96dfa04f272c, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_233accb236:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_d as unit_27c4b0f4dc35
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_233accb236 = True
    with state._heap.frame(state, (local_t2p_l21658_36aa293b70_0, local_t2p_l21659_9b5218a4b2_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21659_9b5218a4b2_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("Promise")
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(True)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l21660_9b4c6ca277_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l21660_9b4c6ca277_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "race"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l21661_afdf44579b_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l21660_9b4c6ca277_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21661_afdf44579b_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l21662_9ec082afec_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l21662_9ec082afec_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l21660_9b4c6ca277_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21661_afdf44579b_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_34 = local_t2p_l21659_9b5218a4b2_1.get()
                                    _roots.operands[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _roots.operands[-1].append(value_35)
                                    value_36 = _Cell("report_6113")
                                    _roots.operands[-1].append(value_36)
                                    value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_35, value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _roots.operands[-1].append(value_38)
                                    value_39 = _Cell("Promise")
                                    _roots.operands[-1].append(value_39)
                                    value_40 = _Cell(True)
                                    _roots.operands[-1].append(value_40)
                                    value_41 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_39, value_40)
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _roots.operands[-1].append(value_42)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_43 = _Cell("")
                                            _roots.operands[-1].append(value_43)
                                            value_44 = _Cell(1.0)
                                            _roots.operands[-1].append(value_44)
                                            value_45 = _Cell("")
                                            _roots.operands[-1].append(value_45)
                                            value_46 = _Cell(False)
                                            _roots.operands[-1].append(value_46)
                                            value_47 = _Cell(True)
                                            _roots.operands[-1].append(value_47)
                                            value_48 = local_t2p_l21658_36aa293b70_0.get()
                                            _roots.operands[-1].append(value_48)
                                            value_49 = _Cell(value_48)
                                            _roots.operands[-1].append(value_49)
                                            value_50 = local_t2p_l21659_9b5218a4b2_1.get()
                                            _roots.operands[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _roots.operands[-1].append(value_51)
                                            value_52 = _Cell("timer_6161")
                                            _roots.operands[-1].append(value_52)
                                            value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_51, value_52)
                                            _roots.operands[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _roots.operands[-1].append(value_54)
                                            def value_55(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_8ee3f69f28(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_56 = capture0.get()
                                                    value_57 = _Cell(value_56)
                                                    value_58 = capture1.get()
                                                    value_59 = _Cell(value_58)
                                                    return value_55(value_57, value_59)
                                                return _Function(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_8ee3f69f28, invoke, clone, state._function_code(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_8ee3f69f28), (state, capture0, capture1,))
                                            value_60 = _roots.keep(value_55(value_49, value_54))
                                            value_61 = _Cell(value_60)
                                            _roots.operands[-1].append(value_61)
                                            value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_43, value_44, value_45, value_46, value_47, value_61)
                                            _roots.operands[-1].append(value_62)
                                            value_63 = _Cell(value_62)
                                            _roots.operands[-1].append(value_63)
                                            value_64 = _roots.keep(_Vector([value_63], 1))
                                            local_t2p_l21663_a8bf55c232_64 = _roots.bind(_Cell(value_64))
                                        value_66 = _roots.keep(local_t2p_l21663_a8bf55c232_64)
                                        value_67 = _roots.keep(value_66)
                                    value_68 = _Cell(value_67)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_42, value_68)
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _roots.keep(_Vector([value_38, value_70], 2))
                                    local_t2p_l21664_4bd5e24d24_71 = _roots.bind(_Cell(value_71))
                                value_73 = _roots.keep(local_t2p_l21664_4bd5e24d24_71)
                                value_74 = _roots.keep(value_73)
                            value_75 = _Cell(value_74)
                            _roots.operands[-1].append(value_75)
                            value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_75)
                            _roots.operands[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _roots.operands[-1].append(value_77)
                            value_78 = _roots.keep(_Vector([value_77], 1))
                            local_t2p_l21665_1f02c1b7a6_78 = _roots.bind(_Cell(value_78))
                        value_80 = _roots.keep(local_t2p_l21665_1f02c1b7a6_78)
                        value_81 = _roots.keep(value_80)
                    value_82 = _Cell(value_81)
                    _roots.operands[-1].append(value_82)
                    value_83 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_82)
                    _roots.operands[-1].append(value_83)
                    value_84 = _roots.keep(value_83)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_85)
            with _roots.heap.statement_context:
                value_87 = local_t2p_l21659_9b5218a4b2_1.get()
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = local_t2p_l21658_36aa293b70_0.get()
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                def value_91(capture0):
                    def invoke(argument1):
                        return unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_5e81626ee5(state, capture0, _Cell(argument1))
                    def clone():
                        value_92 = capture0.get()
                        value_93 = _Cell(value_92)
                        return value_91(value_93)
                    return _Function(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_5e81626ee5, invoke, clone, state._function_code(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_5e81626ee5), (state, capture0,))
                value_94 = _roots.keep(value_91(value_90))
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_88, value_95)
            return None
        except _Return as returned:
            return returned.value
