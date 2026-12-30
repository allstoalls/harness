# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_355900d0d9 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_355900d0d9(state, local_t2p_l37105_c0f5d758bd_0, local_t2p_l37106_4612480f8c_1, local_t2p_l37107_224462ee7d_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_355900d0d9"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_355900d0d9, unit_a28d0c353178, unit_c3b156efb70d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_355900d0d9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_8 as unit_c3b156efb70d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_355900d0d9 = True
    with state._heap.frame(state, (local_t2p_l37105_c0f5d758bd_0, local_t2p_l37106_4612480f8c_1, local_t2p_l37107_224462ee7d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37107_224462ee7d_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l37105_c0f5d758bd_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l37106_4612480f8c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0, capture1):
                    def invoke(argument2):
                        return unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_66d84433e3(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _storage._copy_722c8d56560652(value_12, True)
                        value_14 = _Cell(value_13)
                        value_15 = capture1.get()
                        value_16 = _Cell(value_15)
                        return value_11(value_14, value_16)
                    return _Function(unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_66d84433e3, invoke, clone, state._function_code(unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_66d84433e3), (state, capture0, capture1,))
                value_17 = _roots.keep(value_11(value_8, value_10))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_18)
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_10525080d6 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_10525080d6(state, local_t2p_l37151_c910beec7d_0, local_t2p_l37152_94d5ed95e5_1, local_t2p_l37153_8213fe5ec5_2, local_t2p_l37154_c15dbde0e8_3, local_t2p_l37155_c5f0eafc7f_4):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_10525080d6"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_10525080d6, unit_e775cce15a84
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_10525080d6:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_e as unit_e775cce15a84
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_10525080d6 = True
    with state._heap.frame(state, (local_t2p_l37151_c910beec7d_0, local_t2p_l37152_94d5ed95e5_1, local_t2p_l37153_8213fe5ec5_2, local_t2p_l37154_c15dbde0e8_3, local_t2p_l37155_c5f0eafc7f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l37151_c910beec7d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l37155_c5f0eafc7f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l37152_94d5ed95e5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l37153_8213fe5ec5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_999e2fd01a(state, value_7, value_9, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b25343e8b4 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_b25343e8b4(state, local_t2p_l37399_80af6c4ae8_0, local_t2p_l37400_421ab5394e_1, local_t2p_l37401_576cca45c9_2, local_t2p_l37402_af6082b299_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_b25343e8b4"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b25343e8b4, unit_1c5c281f5933, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b25343e8b4:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_9 as unit_1c5c281f5933
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b25343e8b4 = True
    with state._heap.frame(state, (local_t2p_l37399_80af6c4ae8_0, local_t2p_l37400_421ab5394e_1, local_t2p_l37401_576cca45c9_2, local_t2p_l37402_af6082b299_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37402_af6082b299_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("apiKey_1869")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l37402_af6082b299_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_11)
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
                value_13 = local_t2p_l37402_af6082b299_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l37399_80af6c4ae8_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l37400_421ab5394e_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l37401_576cca45c9_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_1c5c281f5933.fn_t2p_main__desktop_bindings_window_ts_t2p_c48b841e1a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_722c8d56560652(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_722c8d56560652(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _storage._copy_722c8d56560652(value_31, True)
                        value_33 = _Cell(value_32)
                        return value_24(value_27, value_30, value_33)
                    return _Function(unit_1c5c281f5933.fn_t2p_main__desktop_bindings_window_ts_t2p_c48b841e1a, invoke, clone, state._function_code(unit_1c5c281f5933.fn_t2p_main__desktop_bindings_window_ts_t2p_c48b841e1a), (state, capture0, capture1, capture2,))
                value_34 = _roots.keep(value_24(value_17, value_20, value_23))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_35)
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
