# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4 = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4:
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_9445__a4eba0d527 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_9445__a4eba0d527(state, local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2, local_t2p_l107_4e12ac27c8_3, local_t2p_l108_d9cd7b3475_4, local_t2p_l109_9cb708f1bd_5, local_t2p_l110_ea352cdc7a_6):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_9445__a4eba0d527"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9445__a4eba0d527, unit_978244ecfe9e, unit_97e3fc1394c8
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9445__a4eba0d527:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9445__a4eba0d527 = True
    with state._heap.frame(state, (local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2, local_t2p_l107_4e12ac27c8_3, local_t2p_l108_d9cd7b3475_4, local_t2p_l109_9cb708f1bd_5, local_t2p_l110_ea352cdc7a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l104_7e36effbcb_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l105_94afa48e74_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l106_ce297db04e_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l110_ea352cdc7a_6.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_945_ddc7059d2c(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture3.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        return value_21(value_23, value_26, value_28, value_31)
                    return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_945_ddc7059d2c, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_945_ddc7059d2c), (state, capture0, capture1, capture2, capture3,))
                value_32 = _roots.keep(value_21(value_14, value_16, value_18, value_20))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_8, value_9, value_10, value_11, value_12, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_98_b55d886153 = False
def fn_vendor_cordis_src_events_ts_t2p_async_98_b55d886153(state, local_t2p_l266_fee92970db_0, local_t2p_l267_652bd99482_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_98_b55d886153"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_b55d886153, unit_835ed3e487d3, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_b55d886153:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_b55d886153 = True
    with state._heap.frame(state, (local_t2p_l266_fee92970db_0, local_t2p_l267_652bd99482_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l267_652bd99482_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("thisArg_9915")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("thisArg")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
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
                value_9 = local_t2p_l267_652bd99482_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("hooks_9924")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("hooks")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_10, value_11, value_12, value_13)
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
                value_15 = local_t2p_l267_652bd99482_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("name_9931")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("name")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_16, value_17, value_18, value_19)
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
                value_21 = local_t2p_l267_652bd99482_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("results_9981")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("results")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_22, value_23, value_24, value_25)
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
                value_27 = local_t2p_l267_652bd99482_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("errors_10138")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("errors")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_28, value_29, value_30, value_31)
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
                value_33 = local_t2p_l267_652bd99482_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l266_fee92970db_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0):
                    def invoke(argument1):
                        return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_98_838fbe3075(state, capture0, _Cell(argument1))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        return value_37(value_39)
                    return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_98_838fbe3075, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_98_838fbe3075), (state, capture0,))
                value_40 = _roots.keep(value_37(value_36))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_41)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_11036_5d9826422b = False
def fn_vendor_cordis_src_events_ts_t2p_fn_11036_5d9826422b(state, local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2, local_t2p_l280_ccb2842d97_3, local_t2p_l281_864fd093f5_4, local_t2p_l282_eccd916f33_5):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_11036_5d9826422b"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_11036_5d9826422b, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_11036_5d9826422b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_11036_5d9826422b = True
    with state._heap.frame(state, (local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2, local_t2p_l280_ccb2842d97_3, local_t2p_l281_864fd093f5_4, local_t2p_l282_eccd916f33_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l278_ed361bf816_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("ctx")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("logger")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l283_a60f7df81f_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_13)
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
                        value_15 = local_t2p_l283_a60f7df81f_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "error"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l284_dfa7d30a39_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_20)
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
                        value_22 = local_t2p_l283_a60f7df81f_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l284_dfa7d30a39_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l285_2425caa580_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l285_2425caa580_26)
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
                    value_28 = local_t2p_l285_2425caa580_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l283_a60f7df81f_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l284_dfa7d30a39_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l282_eccd916f33_5.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_35], 1)
                            local_t2p_l286_8dc26dbca8_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l286_8dc26dbca8_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_29, value_31, value_33, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                _roots.operands[0].append(value_42)
                return value_42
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_86a136487c = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_86a136487c(state, local_t2p_l389_3da7494dc8_0, local_t2p_l390_a7b6cdc305_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_86a136487c"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_86a136487c, unit_a28d0c353178, unit_b23a9ebe5ff3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_86a136487c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_86a136487c = True
    with state._heap.frame(state, (local_t2p_l389_3da7494dc8_0, local_t2p_l390_a7b6cdc305_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l390_a7b6cdc305_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("hook_11531")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("hook")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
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
                value_9 = local_t2p_l390_a7b6cdc305_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l389_3da7494dc8_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_185d499272(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_185d499272, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_185d499272), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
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
