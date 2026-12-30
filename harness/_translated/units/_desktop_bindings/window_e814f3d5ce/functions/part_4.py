# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0d1bd05171 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_0d1bd05171(state, local_t2p_l37209_69a7728a4f_0, local_t2p_l37210_4067d86a11_1, local_t2p_l37211_c795a2d319_2, local_t2p_l37212_22770daaa1_3, local_t2p_l37213_ec6c630996_4):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_0d1bd05171"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0d1bd05171, unit_a28d0c353178, unit_a8eea383906b
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0d1bd05171:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_a as unit_a8eea383906b
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0d1bd05171 = True
    with state._heap.frame(state, (local_t2p_l37209_69a7728a4f_0, local_t2p_l37210_4067d86a11_1, local_t2p_l37211_c795a2d319_2, local_t2p_l37212_22770daaa1_3, local_t2p_l37213_ec6c630996_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l37212_22770daaa1_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l37213_ec6c630996_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l37214_eb5ad5a39e_11 = value_11
                _roots.scopes[-1].append(local_t2p_l37214_eb5ad5a39e_11)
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
                value_13 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l37214_eb5ad5a39e_11
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l37209_69a7728a4f_0.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _storage._copy_722c8d56560652(value_17, False)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l37210_4067d86a11_1.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _storage._copy_722c8d56560652(value_20, False)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l37211_c795a2d319_2.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _storage._copy_722c8d56560652(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            def value_26(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return unit_a8eea383906b.fn_t2p_main__desktop_bindings_window_ts_t2p_5d71e443e8(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_27 = capture0.get()
                                    value_28 = _storage._copy_722c8d56560652(value_27, True)
                                    value_29 = _Cell(value_28)
                                    value_30 = capture1.get()
                                    value_31 = _storage._copy_722c8d56560652(value_30, True)
                                    value_32 = _Cell(value_31)
                                    value_33 = capture2.get()
                                    value_34 = _storage._copy_722c8d56560652(value_33, True)
                                    value_35 = _Cell(value_34)
                                    return value_26(value_29, value_32, value_35)
                                return _Function(unit_a8eea383906b.fn_t2p_main__desktop_bindings_window_ts_t2p_5d71e443e8, invoke, clone, state._function_code(unit_a8eea383906b.fn_t2p_main__desktop_bindings_window_ts_t2p_5d71e443e8), (state, capture0, capture1, capture2,))
                            value_36 = _roots.keep(value_26(value_19, value_22, value_25))
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_37)
                            _stmt_stack[-1].append(value_38)
                            raise _Return(value_38)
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
                    except _Thrown as value_14:
                        if value_14.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l37215_5192b3dc0d_38 = _roots.bind(_Cell(value_14.value))
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l37214_eb5ad5a39e_11
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l37215_5192b3dc0d_38.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _storage._copy_722c8d56560652(value_42, False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_41, value_44)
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
                                    value_46 = local_t2p_l37214_eb5ad5a39e_11
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    raise _Return(value_48)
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
                        else:
                            raise
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            pass
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_06b817c43b = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_06b817c43b(state, local_t2p_l37263_bd7d689322_0, local_t2p_l37264_53ff487fce_1, local_t2p_l37265_b5e46bb206_2, local_t2p_l37266_e4c773f654_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_06b817c43b"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_06b817c43b, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_06b817c43b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_06b817c43b = True
    with state._heap.frame(state, (local_t2p_l37263_bd7d689322_0, local_t2p_l37264_53ff487fce_1, local_t2p_l37265_b5e46bb206_2, local_t2p_l37266_e4c773f654_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37266_e4c773f654_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37266_e4c773f654_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_6, value_10)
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_f2f0963b0c = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_f2f0963b0c(state, local_t2p_l37291_0913ddffb2_0, local_t2p_l37292_e4dcdaa2fb_1, local_t2p_l37293_f3a45d12af_2, local_t2p_l37294_280f62272b_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_f2f0963b0c"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_f2f0963b0c, unit_253d8bd39d4a, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_f2f0963b0c:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_1 as unit_253d8bd39d4a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_f2f0963b0c = True
    with state._heap.frame(state, (local_t2p_l37291_0913ddffb2_0, local_t2p_l37292_e4dcdaa2fb_1, local_t2p_l37293_f3a45d12af_2, local_t2p_l37294_280f62272b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37294_280f62272b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37294_280f62272b_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l37291_0913ddffb2_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l37292_e4dcdaa2fb_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l37293_f3a45d12af_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_90c92006e4(state, capture0, capture1, capture2, _Cell(argument3))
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
                    return _Function(unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_90c92006e4, invoke, clone, state._function_code(unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_90c92006e4), (state, capture0, capture1, capture2,))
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
