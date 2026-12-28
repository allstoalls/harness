# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca(state, local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, local_t2p_l532_691e756ac2_2, local_t2p_l533_ecda6dd5e5_3, local_t2p_l534_4bfc2a95c8_4, local_t2p_l535_ce7ac7303c_5, local_t2p_l536_9efe786c56_6):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca, unit_4d89f1d7a209, unit_51791948b70b
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_b as unit_51791948b70b
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca = True
    with state._heap.frame(state, (local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, local_t2p_l532_691e756ac2_2, local_t2p_l533_ecda6dd5e5_3, local_t2p_l534_4bfc2a95c8_4, local_t2p_l535_ce7ac7303c_5, local_t2p_l536_9efe786c56_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l530_ba9203539e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l531_fc838e851f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l532_691e756ac2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l536_9efe786c56_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l533_ecda6dd5e5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l534_4bfc2a95c8_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l535_ce7ac7303c_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l536_9efe786c56_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l536_9efe786c56_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(1.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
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

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6 = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_types_ts_hexToArrayB_0a8fb61ef6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
