# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c = False
def fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c(state, local_t2p_l378_4cbf8bf8ea_0, local_t2p_l379_bc5cb47596_1, local_t2p_l380_2a14d53fa9_2, local_t2p_l381_1f63369ed3_3, local_t2p_l382_eec980ca0d_4, local_t2p_l383_c3ad26a57c_5, local_t2p_l384_0b8bfe78f7_6):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c, unit_8280125bd534
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_0 as unit_8280125bd534
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c = True
    with state._heap.frame(state, (local_t2p_l378_4cbf8bf8ea_0, local_t2p_l379_bc5cb47596_1, local_t2p_l380_2a14d53fa9_2, local_t2p_l381_1f63369ed3_3, local_t2p_l382_eec980ca0d_4, local_t2p_l383_c3ad26a57c_5, local_t2p_l384_0b8bfe78f7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l378_4cbf8bf8ea_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l379_bc5cb47596_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l380_2a14d53fa9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l384_0b8bfe78f7_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l381_1f63369ed3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l382_eec980ca0d_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8280125bd534.fn_vendor_cordis_src_utils_ts_t2p_fn_525____9ef0497bac(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5 = False
def fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5(state, local_t2p_l463_04970c883d_0) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5, unit_6411b0b63bec, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5 = True
    with state._heap.frame(state, (local_t2p_l463_04970c883d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l463_04970c883d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7, invoke, clone, state._function_code(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_6)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de = False
def fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de(state, local_t2p_l736_ceda6febf0_0, local_t2p_l737_ae3796d40f_1, local_t2p_l738_fd51c84d26_2, local_t2p_l739_4aee615c49_3, local_t2p_l740_230f100a43_4, local_t2p_l741_e8080ec6eb_5):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de, unit_309c3ac679f3
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1116_65226f95de = True
    with state._heap.frame(state, (local_t2p_l736_ceda6febf0_0, local_t2p_l737_ae3796d40f_1, local_t2p_l738_fd51c84d26_2, local_t2p_l739_4aee615c49_3, local_t2p_l740_230f100a43_4, local_t2p_l741_e8080ec6eb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l736_ceda6febf0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l737_ae3796d40f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l741_e8080ec6eb_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l738_fd51c84d26_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l739_4aee615c49_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_fn_11166__9b7cb7bad9(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd(state, local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd, unit_c5fed1039dd5, unit_e747652a7159
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd = True
    with state._heap.frame(state, (local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l751_0ff01b33b6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l753_373fe7cb50_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l750_a99328a5cb_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l753_373fe7cb50_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l753_373fe7cb50_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e747652a7159.fn_vendor_cordis_src_utils_ts_composeError__cdb0d5eba0(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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
