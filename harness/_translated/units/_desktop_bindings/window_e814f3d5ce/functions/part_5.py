# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_659586f034 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_659586f034(state, local_t2p_l37111_9a17ece92b_0, local_t2p_l37112_84998eba5b_1, local_t2p_l37113_15e6890307_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_659586f034"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_659586f034, unit_a28d0c353178, unit_c3b156efb70d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_659586f034:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_8 as unit_c3b156efb70d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_659586f034 = True
    with state._heap.frame(state, (local_t2p_l37111_9a17ece92b_0, local_t2p_l37112_84998eba5b_1, local_t2p_l37113_15e6890307_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37113_15e6890307_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("event_369")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37113_15e6890307_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l37113_15e6890307_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l37111_9a17ece92b_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l37112_84998eba5b_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1):
                    def invoke(argument2):
                        return unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_91c3cb96a7(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_722c8d56560652(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        return value_19(value_22, value_24)
                    return _Function(unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_91c3cb96a7, invoke, clone, state._function_code(unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_91c3cb96a7), (state, capture0, capture1,))
                value_25 = _roots.keep(value_19(value_16, value_18))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b56629cc64 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_b56629cc64(state, local_t2p_l37128_5e5c3b0aac_0, local_t2p_l37129_792500a6bb_1, local_t2p_l37130_988bb40fc2_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_b56629cc64"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b56629cc64, unit_8eb27bc6fd63, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b56629cc64:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_b as unit_8eb27bc6fd63
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b56629cc64 = True
    with state._heap.frame(state, (local_t2p_l37128_5e5c3b0aac_0, local_t2p_l37129_792500a6bb_1, local_t2p_l37130_988bb40fc2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37130_988bb40fc2_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l37130_988bb40fc2_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("@t2:async:307:337:parameterInput")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l37130_988bb40fc2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l37128_5e5c3b0aac_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l37129_792500a6bb_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1):
                    def invoke(argument2):
                        return unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_03e39d4ad1(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_722c8d56560652(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        return value_19(value_22, value_24)
                    return _Function(unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_03e39d4ad1, invoke, clone, state._function_code(unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_03e39d4ad1), (state, capture0, capture1,))
                value_25 = _roots.keep(value_19(value_16, value_18))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_38ee3efde9 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_38ee3efde9(state, local_t2p_l37201_565be9dfb8_0, local_t2p_l37202_38a22df2d3_1, local_t2p_l37203_1fb317c76c_2, local_t2p_l37204_31e1146697_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_38ee3efde9"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_38ee3efde9, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e775cce15a84, unit_e99ee3ce0b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_38ee3efde9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_e as unit_e775cce15a84
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_38ee3efde9 = True
    with state._heap.frame(state, (local_t2p_l37201_565be9dfb8_0, local_t2p_l37202_38a22df2d3_1, local_t2p_l37203_1fb317c76c_2, local_t2p_l37204_31e1146697_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37204_31e1146697_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37201_565be9dfb8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("undefined")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l37204_31e1146697_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l37201_565be9dfb8_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l37202_38a22df2d3_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l37203_1fb317c76c_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_34c894ce82(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_722c8d56560652(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _storage._copy_722c8d56560652(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture2.get()
                        value_38 = _storage._copy_722c8d56560652(value_37, True)
                        value_39 = _Cell(value_38)
                        return value_30(value_33, value_36, value_39)
                    return _Function(unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_34c894ce82, invoke, clone, state._function_code(unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_34c894ce82), (state, capture0, capture1, capture2,))
                value_40 = _roots.keep(value_30(value_23, value_26, value_29))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_73027770ea = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_73027770ea(state, local_t2p_l37250_e4c4e9c319_0, local_t2p_l37251_f5e315db00_1, local_t2p_l37252_2e012b075f_2, local_t2p_l37253_44de51e120_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_73027770ea"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_73027770ea, unit_a28d0c353178, unit_a8eea383906b
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_73027770ea:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_a as unit_a8eea383906b
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_73027770ea = True
    with state._heap.frame(state, (local_t2p_l37250_e4c4e9c319_0, local_t2p_l37251_f5e315db00_1, local_t2p_l37252_2e012b075f_2, local_t2p_l37253_44de51e120_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37253_44de51e120_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37253_44de51e120_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l37250_e4c4e9c319_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l37251_f5e315db00_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l37252_2e012b075f_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_a8eea383906b.fn_t2p_main__desktop_bindings_window_ts_t2p_0ba4653184(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_722c8d56560652(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _storage._copy_722c8d56560652(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, True)
                        value_29 = _Cell(value_28)
                        return value_20(value_23, value_26, value_29)
                    return _Function(unit_a8eea383906b.fn_t2p_main__desktop_bindings_window_ts_t2p_0ba4653184, invoke, clone, state._function_code(unit_a8eea383906b.fn_t2p_main__desktop_bindings_window_ts_t2p_0ba4653184), (state, capture0, capture1, capture2,))
                value_30 = _roots.keep(value_20(value_13, value_16, value_19))
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_6, value_10, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_222d657719 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_222d657719(state, local_t2p_l37280_f971f14465_0, local_t2p_l37281_f671b577bb_1, local_t2p_l37282_3c9112db1e_2, local_t2p_l37283_e7318aaff5_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_222d657719"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_222d657719, unit_1c5c281f5933, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_222d657719:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_9 as unit_1c5c281f5933
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_222d657719 = True
    with state._heap.frame(state, (local_t2p_l37280_f971f14465_0, local_t2p_l37281_f671b577bb_1, local_t2p_l37282_3c9112db1e_2, local_t2p_l37283_e7318aaff5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37283_e7318aaff5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l37283_e7318aaff5_3.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = _Cell("state_1485")
                                _stmt_stack[-1].append(value_9)
                                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                                _stmt_stack[-1].append(value_10)
                                local_t2p_l37284_a2d6d1898e_10 = value_10
                                _roots.scopes[-1].append(local_t2p_l37284_a2d6d1898e_10)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_12 = local_t2p_l37284_a2d6d1898e_10
                            value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                            value_14 = value_13 == 0
                            value_15 = value_14
                            if not value_14:
                                value_16 = local_t2p_l37284_a2d6d1898e_10
                                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                                value_18 = value_17 == 1
                                value_15 = value_18
                            if value_15:
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_20)
                                value_19 = value_20
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_21 = local_t2p_l37284_a2d6d1898e_10
                                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = _Cell(value_22)
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = _Cell("attempt")
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, value_24)
                                        _stmt_stack[-1].append(value_25)
                                        local_t2p_l37285_d3b3e4037c_25 = value_25
                                        _roots.scopes[-1].append(local_t2p_l37285_d3b3e4037c_25)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_27 = local_t2p_l37285_d3b3e4037c_25
                                    value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                                    value_29 = value_28 == 0
                                    value_30 = value_29
                                    if not value_29:
                                        value_31 = local_t2p_l37285_d3b3e4037c_25
                                        value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                                        value_33 = value_32 == 1
                                        value_30 = value_33
                                    if value_30:
                                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_35)
                                        value_34 = value_35
                                    else:
                                        value_36 = local_t2p_l37285_d3b3e4037c_25
                                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell("id")
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_34 = value_40
                                    value_41 = _roots.keep(value_34)
                                value_19 = value_41
                            value_42 = _roots.keep(value_19)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l37283_e7318aaff5_3.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("id_1460")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_43, value_48)
                        value_50 = not (value_49)
                        value_51 = value_50
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l37286_ee5ce8609c_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_54 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_54:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_55 = local_t2p_l37286_ee5ce8609c_52.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _storage._copy_722c8d56560652(value_55, False)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57)
                                    value_59 = not (value_58)
                                    if value_59:
                                        def value_60():
                                            with _roots.heap.statement_context:
                                                value_61 = local_t2p_l37283_e7318aaff5_3.get()
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = _Cell("state_1485")
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_62, value_63)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = _Cell(value_64)
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = _Cell("attempt")
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, value_66)
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = _Cell(value_67)
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = _Cell("phase")
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, value_69)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = "waiting-browser"
                                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_71, value_74)
                                                value_76 = not (value_75)
                                                value_77 = value_76
                                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
                                                _stmt_stack[-1].append(value_78)
                                                local_t2p_l37286_ee5ce8609c_52.value = _storage._store_722c8d56560652(local_t2p_l37286_ee5ce8609c_52.value, value_78)
                                        value_60()
                                    else:
                                        def value_79():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_79()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l37286_ee5ce8609c_52.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _storage._copy_722c8d56560652(value_80, False)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82)
                                    value_84 = not (value_83)
                                    if value_84:
                                        def value_85():
                                            with _roots.heap.statement_context:
                                                value_86 = local_t2p_l37283_e7318aaff5_3.get()
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = _Cell("state_1485")
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_87, value_88)
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = _Cell("attempt")
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, value_91)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = _Cell(value_92)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = _Cell("authorizeUrl")
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, value_94)
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = _Cell("undefined")
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = _Cell(True)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_97, value_98)
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_96, value_100)
                                                value_102 = value_101
                                                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                                                _stmt_stack[-1].append(value_103)
                                                local_t2p_l37286_ee5ce8609c_52.value = _storage._store_722c8d56560652(local_t2p_l37286_ee5ce8609c_52.value, value_103)
                                        value_85()
                                    else:
                                        def value_104():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_104()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_105 = local_t2p_l37286_ee5ce8609c_52.get()
                    _stmt_stack[-1].append(value_105)
                    value_106 = _storage._copy_722c8d56560652(value_105, False)
                    _stmt_stack[-1].append(value_106)
                    value_107 = value_106
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l37283_e7318aaff5_3.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l37280_f971f14465_0.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _storage._copy_722c8d56560652(value_112, False)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l37281_f671b577bb_1.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _storage._copy_722c8d56560652(value_115, False)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l37282_3c9112db1e_2.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _storage._copy_722c8d56560652(value_118, False)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                def value_121(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_1c5c281f5933.fn_t2p_main__desktop_bindings_window_ts_t2p_c071b04d35(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_122 = capture0.get()
                        value_123 = _storage._copy_722c8d56560652(value_122, True)
                        value_124 = _Cell(value_123)
                        value_125 = capture1.get()
                        value_126 = _storage._copy_722c8d56560652(value_125, True)
                        value_127 = _Cell(value_126)
                        value_128 = capture2.get()
                        value_129 = _storage._copy_722c8d56560652(value_128, True)
                        value_130 = _Cell(value_129)
                        return value_121(value_124, value_127, value_130)
                    return _Function(unit_1c5c281f5933.fn_t2p_main__desktop_bindings_window_ts_t2p_c071b04d35, invoke, clone, state._function_code(unit_1c5c281f5933.fn_t2p_main__desktop_bindings_window_ts_t2p_c071b04d35), (state, capture0, capture1, capture2,))
                value_131 = _roots.keep(value_121(value_114, value_117, value_120))
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_111, value_132)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b888f90f30 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_b888f90f30(state, local_t2p_l37340_f49d5b7248_0, local_t2p_l37341_9a50157a87_1, local_t2p_l37342_d559a329bb_2, local_t2p_l37343_9de15b1b21_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_b888f90f30"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b888f90f30, unit_8eb27bc6fd63, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b888f90f30:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_b as unit_8eb27bc6fd63
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b888f90f30 = True
    with state._heap.frame(state, (local_t2p_l37340_f49d5b7248_0, local_t2p_l37341_9a50157a87_1, local_t2p_l37342_d559a329bb_2, local_t2p_l37343_9de15b1b21_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37343_9de15b1b21_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37342_d559a329bb_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l37344_9cf6f0e555_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l37344_9cf6f0e555_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("enterWorkspace")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_11, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l37343_9de15b1b21_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l37340_f49d5b7248_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l37341_9a50157a87_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l37342_d559a329bb_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_5145712e91(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_722c8d56560652(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _storage._copy_722c8d56560652(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _storage._copy_722c8d56560652(value_40, True)
                        value_42 = _Cell(value_41)
                        return value_33(value_36, value_39, value_42)
                    return _Function(unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_5145712e91, invoke, clone, state._function_code(unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_5145712e91), (state, capture0, capture1, capture2,))
                value_43 = _roots.keep(value_33(value_26, value_29, value_32))
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
