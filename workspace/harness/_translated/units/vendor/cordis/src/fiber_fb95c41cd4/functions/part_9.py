# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0(state, local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0 = True
    with state._heap.frame(state, (local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l249_fdaedc4341_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l250_56655f14ae_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_method_12_4d77ccf905(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc = True
    with state._heap.frame(state, (local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l264_f5e4a8caf5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("_disposed")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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
            try:
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965(state, local_t2p_l285_2425caa580_0, local_t2p_l286_8dc26dbca8_1, local_t2p_l287_01dde00aec_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965 = True
    with state._heap.frame(state, (local_t2p_l285_2425caa580_0, local_t2p_l286_8dc26dbca8_1, local_t2p_l287_01dde00aec_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l285_2425caa580_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l286_8dc26dbca8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03(state, local_t2p_l600_fe6a3b0fe8_0, local_t2p_l601_17bd24895f_1, local_t2p_l602_35ad8f350d_2, local_t2p_l603_659002e41b_3, local_t2p_l604_5c73495b6a_4, local_t2p_l605_f3210bc4db_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03, unit_5bbac5f8a3a6
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03 = True
    with state._heap.frame(state, (local_t2p_l600_fe6a3b0fe8_0, local_t2p_l601_17bd24895f_1, local_t2p_l602_35ad8f350d_2, local_t2p_l603_659002e41b_3, local_t2p_l604_5c73495b6a_4, local_t2p_l605_f3210bc4db_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l600_fe6a3b0fe8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l601_17bd24895f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l605_f3210bc4db_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l602_35ad8f350d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l603_659002e41b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be(state, local_t2p_l1298_908198bfe8_0, local_t2p_l1299_edf5fcfe9a_1, local_t2p_l1300_e1827f414e_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be, unit_11ed6c08da3e, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be = True
    with state._heap.frame(state, (local_t2p_l1298_908198bfe8_0, local_t2p_l1299_edf5fcfe9a_1, local_t2p_l1300_e1827f414e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1298_908198bfe8_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1299_edf5fcfe9a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1300_e1827f414e_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c(state, local_t2p_l1325_1b71715160_0, local_t2p_l1326_d8536add1b_1, local_t2p_l1327_535037eea0_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c, unit_2f3b6f3333d2, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c = True
    with state._heap.frame(state, (local_t2p_l1325_1b71715160_0, local_t2p_l1326_d8536add1b_1, local_t2p_l1327_535037eea0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1325_1b71715160_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1326_d8536add1b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1327_535037eea0_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385(state, local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1, local_t2p_l1348_742556e8e3_2, local_t2p_l1349_ff749b0420_3, local_t2p_l1350_ddfdc68450_4, local_t2p_l1351_23c3010850_5, local_t2p_l1352_e7558644dc_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385 = True
    with state._heap.frame(state, (local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1, local_t2p_l1348_742556e8e3_2, local_t2p_l1349_ff749b0420_3, local_t2p_l1350_ddfdc68450_4, local_t2p_l1351_23c3010850_5, local_t2p_l1352_e7558644dc_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1346_ad29a86e6d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1347_9a48aa4f2f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1348_742556e8e3_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1352_e7558644dc_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1349_ff749b0420_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1350_ddfdc68450_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5(state, local_t2p_l1401_297f19986d_0, local_t2p_l1402_bacab908d2_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5, unit_232313f05355, unit_4d00454b338b, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5 = True
    with state._heap.frame(state, (local_t2p_l1401_297f19986d_0, local_t2p_l1402_bacab908d2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1402_bacab908d2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1402_bacab908d2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("_runner")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("epoch")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1402_bacab908d2_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("oldEpoch_25798")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_14, value_19)
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_23)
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
                value_25 = local_t2p_l1402_bacab908d2_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1401_297f19986d_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_33)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1(state, local_t2p_l1519_3a6d5b8c39_0, local_t2p_l1520_c39725d8eb_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1 = True
    with state._heap.frame(state, (local_t2p_l1519_3a6d5b8c39_0, local_t2p_l1520_c39725d8eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1520_c39725d8eb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1519_3a6d5b8c39_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2(state, local_t2p_l1554_cf2f9aaa97_0, local_t2p_l1555_c640b6518d_1, local_t2p_l1556_7a531d00b9_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2 = True
    with state._heap.frame(state, (local_t2p_l1554_cf2f9aaa97_0, local_t2p_l1555_c640b6518d_1, local_t2p_l1556_7a531d00b9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1556_7a531d00b9_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1554_cf2f9aaa97_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1555_c640b6518d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                        value_13 = _Cell(value_12)
                        value_14 = capture1.get()
                        value_15 = _Cell(value_14)
                        return value_10(value_13, value_15)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e), (state, capture0, capture1,))
                value_16 = _roots.keep(value_10(value_7, value_9))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_17)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff(state, local_t2p_l1560_43509ccb20_0, local_t2p_l1561_edcb7472f4_1, local_t2p_l1562_371ed14b4b_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff, unit_a28d0c353178, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff = True
    with state._heap.frame(state, (local_t2p_l1560_43509ccb20_0, local_t2p_l1561_edcb7472f4_1, local_t2p_l1562_371ed14b4b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1562_371ed14b4b_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("reason_27713")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("reason")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, value_6, value_7, value_8)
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
                value_10 = local_t2p_l1562_371ed14b4b_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1560_43509ccb20_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1561_edcb7472f4_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        return value_16(value_19, value_21)
                    return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df), (state, capture0, capture1,))
                value_22 = _roots.keep(value_16(value_13, value_15))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_23)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c(state, local_t2p_l1681_d4ba3146b3_0, local_t2p_l1682_9317f877b3_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c = True
    with state._heap.frame(state, (local_t2p_l1681_d4ba3146b3_0, local_t2p_l1682_9317f877b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1682_9317f877b3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1682_9317f877b3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1681_d4ba3146b3_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9(state, local_t2p_l1714_0656b8ade9_0, local_t2p_l1715_87f095d5a5_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9 = True
    with state._heap.frame(state, (local_t2p_l1714_0656b8ade9_0, local_t2p_l1715_87f095d5a5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1715_87f095d5a5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1715_87f095d5a5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1714_0656b8ade9_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca(state, local_t2p_l1733_9f592727ef_0, local_t2p_l1734_7752b93034_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_4b01381cca = True
    with state._heap.frame(state, (local_t2p_l1733_9f592727ef_0, local_t2p_l1734_7752b93034_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1734_7752b93034_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729(state, local_t2p_l1755_fd2098fd46_0, local_t2p_l1756_25fbec2ec3_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729, unit_514c3ba0a3be, unit_978244ecfe9e, unit_a28d0c353178, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729 = True
    with state._heap.frame(state, (local_t2p_l1755_fd2098fd46_0, local_t2p_l1756_25fbec2ec3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1756_25fbec2ec3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1756_25fbec2ec3_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1755_fd2098fd46_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e16173ecdf), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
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
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1756_25fbec2ec3_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1755_fd2098fd46_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5(state, local_t2p_l1786_18075c2c29_0, local_t2p_l1787_4c4167fdca_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5 = True
    with state._heap.frame(state, (local_t2p_l1786_18075c2c29_0, local_t2p_l1787_4c4167fdca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1787_4c4167fdca_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1787_4c4167fdca_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_4, value_8)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe(state, local_t2p_l1799_9a9d270da1_0, local_t2p_l1800_9f6d11f8b0_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe = True
    with state._heap.frame(state, (local_t2p_l1799_9a9d270da1_0, local_t2p_l1800_9f6d11f8b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1800_9f6d11f8b0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("fiber_28889")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("fiber")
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
                value_9 = local_t2p_l1800_9f6d11f8b0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1799_9a9d270da1_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17(state, local_t2p_l1925_6dd74d721f_0, local_t2p_l1926_14e96e0839_1, local_t2p_l1927_99582d3672_2, local_t2p_l1928_f233828936_3, local_t2p_l1929_4085aa7148_4, local_t2p_l1930_d101fcf8e2_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17, unit_5af20307eeeb, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17 = True
    with state._heap.frame(state, (local_t2p_l1925_6dd74d721f_0, local_t2p_l1926_14e96e0839_1, local_t2p_l1927_99582d3672_2, local_t2p_l1928_f233828936_3, local_t2p_l1929_4085aa7148_4, local_t2p_l1930_d101fcf8e2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1925_6dd74d721f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1926_14e96e0839_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1930_d101fcf8e2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1927_99582d3672_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1928_f233828936_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1930_d101fcf8e2_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_fn_9445___e004b76ca5(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02(state, local_t2p_l1931_a8be34675c_0, local_t2p_l1932_807f741944_1, local_t2p_l1933_0e7d03d5a6_2, local_t2p_l1934_a5aa7af499_3, local_t2p_l1935_873eb7d470_4, local_t2p_l1936_768769824c_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9728___5b46e07d02 = True
    with state._heap.frame(state, (local_t2p_l1931_a8be34675c_0, local_t2p_l1932_807f741944_1, local_t2p_l1933_0e7d03d5a6_2, local_t2p_l1934_a5aa7af499_3, local_t2p_l1935_873eb7d470_4, local_t2p_l1936_768769824c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("config")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1937_6f7a999de9_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1937_6f7a999de9_9)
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
                value_11 = local_t2p_l1937_6f7a999de9_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l1936_768769824c_5.get()
                        local_t2p_l1938_52ba017917_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1938_52ba017917_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1938_52ba017917_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "resolveConfig"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1939_9246affe1b_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1939_9246affe1b_20)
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
                        value_22 = local_t2p_l1938_52ba017917_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1939_9246affe1b_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l1940_2435d75da1_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l1940_2435d75da1_26)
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
                    value_28 = local_t2p_l1940_2435d75da1_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1938_52ba017917_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1939_9246affe1b_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l1936_768769824c_5.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("config")
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _roots.keep(_Vector([value_38], 1))
                            local_t2p_l1941_e81d1b1fb1_39 = _roots.bind(_Cell(value_39))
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
                        value_41 = _roots.keep(local_t2p_l1941_e81d1b1fb1_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_46)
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
                with _roots.heap.scope_context:
                    try:
                        value_48 = local_t2p_l1936_768769824c_5.get()
                        local_t2p_l1942_30afcc0432_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l1942_30afcc0432_48)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_50 = "_effectiveConfig"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        local_t2p_l1943_6e28042bce_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l1943_6e28042bce_51)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l1937_6f7a999de9_9
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                            _stmt_stack[-1].append(value_55)
                            local_t2p_l1944_e286f8afbd_55 = value_55
                            _roots.scopes[-1].append(local_t2p_l1944_e286f8afbd_55)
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
                            value_57 = local_t2p_l1942_30afcc0432_48
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l1943_6e28042bce_51
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l1944_e286f8afbd_55
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(True)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_58, value_60, value_62, value_63)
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
                        value_65 = local_t2p_l1944_e286f8afbd_55
                        value_66 = value_65
                    value_67 = _roots.keep(value_66)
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
            with _roots.heap.statement_context:
                value_68 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("isConstructor")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("isConstructor")
                _stmt_stack[-1].append(value_71)
                value_72 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_69, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l1932_807f741944_1.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("callback")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _roots.keep(_Vector([value_80], 1))
                        local_t2p_l1945_c177fcdab3_81 = _roots.bind(_Cell(value_81))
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
                    value_83 = _roots.keep(local_t2p_l1945_c177fcdab3_81)
                    value_84 = value_83
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("isConstructor")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_73, value_75, value_85, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_89)
                if value_90:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_91 = _Cell("instance")
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(False)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_91, value_92)
                            _stmt_stack[-1].append(value_93)
                            local_t2p_l1946_3867da3718_93 = _roots.bind(_Cell(value_93))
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
                            value_95 = local_t2p_l1946_3867da3718_93.get()
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l1932_807f741944_1.get()
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell("callback")
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_98, value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l1936_768769824c_5.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell("ctx")
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_103, value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = local_t2p_l1937_6f7a999de9_9
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _roots.keep(_Vector([value_106, value_110], 2))
                                    local_t2p_l1947_7d23d56ec0_111 = _roots.bind(_Cell(value_111))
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
                                value_113 = _roots.keep(local_t2p_l1947_7d23d56ec0_111)
                                value_114 = value_113
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_101, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_117)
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
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_119():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_120 = local_t2p_l1946_3867da3718_93.get()
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        local_t2p_l1948_3a6e1f72a0_122 = value_122
                                                        _roots.scopes[-1].append(local_t2p_l1948_3a6e1f72a0_122)
                                                    value_124 = local_t2p_l1948_3a6e1f72a0_122
                                                    value_125 = value_124.tag
                                                    value_126 = value_125 == 0
                                                    value_127 = value_126
                                                    if not value_126:
                                                        value_128 = local_t2p_l1948_3a6e1f72a0_122
                                                        value_129 = value_128.tag
                                                        value_130 = value_129 == 1
                                                        value_127 = value_130
                                                    if value_127:
                                                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_132)
                                                        value_131 = value_132
                                                    else:
                                                        value_133 = local_t2p_l1948_3a6e1f72a0_122
                                                        value_134 = _Cell(value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = _Cell(value_135)
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _Cell("symbols")
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell("symbols")
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_136, value_137, value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = _Cell("initHooks")
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_140, value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell(value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_134, value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        value_131 = value_144
                                                    value_145 = _roots.keep(value_131)
                                                return value_145
                                            value_146 = _roots.keep(value_119())
                                            local_t2p_l1949_63bca7a4ee_146 = value_146
                                            _roots.scopes[-1].append(local_t2p_l1949_63bca7a4ee_146)
                                        value_148 = local_t2p_l1949_63bca7a4ee_146
                                        value_149 = value_148.tag
                                        value_150 = value_149 == 0
                                        value_151 = value_150
                                        if not value_150:
                                            value_152 = local_t2p_l1949_63bca7a4ee_146
                                            value_153 = value_152.tag
                                            value_154 = value_153 == 1
                                            value_151 = value_154
                                        if value_151:
                                            def value_156():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_157 = _Vector([], 0)
                                                        local_t2p_l1950_d33c759ad1_157 = _roots.bind(_Cell(value_157))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_159 = _roots.keep(local_t2p_l1950_d33c759ad1_157)
                                                    value_160 = value_159
                                                return value_160
                                            value_161 = _roots.keep(value_156())
                                            value_162 = _Cell(value_161)
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_162)
                                            _stmt_stack[-1].append(value_163)
                                            value_155 = value_163
                                        else:
                                            value_164 = local_t2p_l1949_63bca7a4ee_146
                                            value_155 = value_164
                                        value_165 = _roots.keep(value_155)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_166)
                                    _stmt_stack[-1].append(value_167)
                                    local_t2p_l1951_7cd0ef6037_167 = _roots.bind(_Cell(value_167))
                                _stmt_stack.append([])
                                try:
                                    value_169 = local_t2p_l1951_7cd0ef6037_167.get()
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_170, value_171)
                                    local_t2p_l1952_f207d3ada9_172 = value_172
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
                                with _roots.heap.statement_context:
                                    value_174 = None
                                    try:
                                        try:
                                            def value_176():
                                                nonlocal local_t2p_l1952_f207d3ada9_172
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_177 = local_t2p_l1952_f207d3ada9_172
                                                            value_178 = value_177 >= 0.0
                                                            value_179 = value_178
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_179:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_180 = local_t2p_l1951_7cd0ef6037_167.get()
                                                                    _stmt_stack[-1].append(value_180)
                                                                    value_181 = _Cell(value_180)
                                                                    _stmt_stack[-1].append(value_181)
                                                                    value_182 = local_t2p_l1952_f207d3ada9_172
                                                                    value_183 = _Cell(value_182)
                                                                    _stmt_stack[-1].append(value_183)
                                                                    value_184 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_181, value_183)
                                                                    _stmt_stack[-1].append(value_184)
                                                                    local_t2p_l1953_75368baa4c_184 = value_184
                                                                    _roots.scopes[-1].append(local_t2p_l1953_75368baa4c_184)
                                                                with _roots.heap.statement_context:
                                                                    value_186 = local_t2p_l1953_75368baa4c_184
                                                                    value_187 = _Cell(value_186)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = _Cell(value_188)
                                                                    _stmt_stack[-1].append(value_189)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_190 = _Vector([], 0)
                                                                            local_t2p_l1954_9e156839e7_190 = _roots.bind(_Cell(value_190))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_192 = _roots.keep(local_t2p_l1954_9e156839e7_190)
                                                                        value_193 = value_192
                                                                    value_194 = _Cell(value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = _Cell("hook")
                                                                    _stmt_stack[-1].append(value_195)
                                                                    value_196 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_187, value_189, value_194, value_195, value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_198 = local_t2p_l1951_7cd0ef6037_167.get()
                                                                _stmt_stack[-1].append(value_198)
                                                                value_199 = _Cell(value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = local_t2p_l1952_f207d3ada9_172
                                                                value_201 = value_200 + 1.0
                                                                value_202 = _Cell(value_201)
                                                                _stmt_stack[-1].append(value_202)
                                                                value_203 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_199, value_202)
                                                                local_t2p_l1952_f207d3ada9_172 = value_203
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_176()
                                        except _Thrown as value_175:
                                            if value_175.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l1955_a305959a88_203 = _roots.bind(_Cell(value_175.value))
                                                    with _roots.heap.statement_context:
                                                        value_205 = None
                                                        try:
                                                            try:
                                                                def value_207():
                                                                    nonlocal local_t2p_l1952_f207d3ada9_172
                                                                    with _roots.heap.statement_context:
                                                                        value_208 = local_t2p_l1951_7cd0ef6037_167.get()
                                                                        _stmt_stack[-1].append(value_208)
                                                                        value_209 = _Cell(value_208)
                                                                        _stmt_stack[-1].append(value_209)
                                                                        value_210 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_209)
                                                                value_207()
                                                            except _Thrown as value_206:
                                                                if value_206.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1956_42b7cc1990_210 = _roots.bind(_Cell(value_206.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_206:
                                                            value_205 = value_206
                                                        if not isinstance(value_205, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_205):
                                                                    pass
                                                            except BaseException as value_206:
                                                                value_205 = value_206
                                                        if value_205 is not None:
                                                            raise value_205
                                                    with _roots.heap.statement_context:
                                                        value_212 = local_t2p_l1955_a305959a88_203.get()
                                                        _stmt_stack[-1].append(value_212)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_212, True)
                                            else:
                                                raise
                                    except BaseException as value_175:
                                        value_174 = value_175
                                    if not isinstance(value_174, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_174):
                                                def value_213():
                                                    nonlocal local_t2p_l1952_f207d3ada9_172
                                                    with _roots.heap.statement_context:
                                                        value_214 = local_t2p_l1951_7cd0ef6037_167.get()
                                                        _stmt_stack[-1].append(value_214)
                                                        value_215 = _Cell(value_214)
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_215)
                                                value_213()
                                        except BaseException as value_175:
                                            value_174 = value_175
                                    if value_174 is not None:
                                        raise value_174
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_217 = local_t2p_l1946_3867da3718_93.get()
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                                    _stmt_stack[-1].append(value_219)
                                    local_t2p_l1957_1d4b5b89c9_219 = value_219
                                    _roots.scopes[-1].append(local_t2p_l1957_1d4b5b89c9_219)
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
                                value_221 = local_t2p_l1957_1d4b5b89c9_219
                                value_222 = value_221.tag
                                value_223 = value_222 == 0
                                value_224 = value_223
                                if not value_223:
                                    value_225 = local_t2p_l1957_1d4b5b89c9_219
                                    value_226 = value_225.tag
                                    value_227 = value_226 == 1
                                    value_224 = value_227
                                if value_224:
                                    value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_229)
                                    value_228 = value_229
                                else:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_230 = local_t2p_l1957_1d4b5b89c9_219
                                            local_t2p_l1958_64a041347a_230 = value_230
                                            _roots.scopes[-1].append(local_t2p_l1958_64a041347a_230)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_232 = local_t2p_l1958_64a041347a_230
                                            value_233 = _Cell(value_232)
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = _Cell(value_234)
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = _Cell("symbols")
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell("symbols")
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_235, value_236, value_237)
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = _Cell(value_238)
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = _Cell("init")
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_239, value_240)
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = _Cell(value_241)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_233, value_242)
                                            _stmt_stack[-1].append(value_243)
                                            local_t2p_l1959_956617fd9c_243 = value_243
                                            _roots.scopes[-1].append(local_t2p_l1959_956617fd9c_243)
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
                                            value_245 = local_t2p_l1958_64a041347a_230
                                            value_246 = _Cell(value_245)
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = local_t2p_l1959_956617fd9c_243
                                            value_248 = _Cell(value_247)
                                            _stmt_stack[-1].append(value_248)
                                            value_249 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_246, value_248)
                                            _stmt_stack[-1].append(value_249)
                                            local_t2p_l1960_1baf76544d_249 = value_249
                                            _roots.scopes[-1].append(local_t2p_l1960_1baf76544d_249)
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
                                        value_251 = local_t2p_l1960_1baf76544d_249
                                        value_252 = value_251.tag
                                        value_253 = value_252 == 0
                                        value_254 = value_253
                                        if not value_253:
                                            value_255 = local_t2p_l1960_1baf76544d_249
                                            value_256 = value_255.tag
                                            value_257 = value_256 == 1
                                            value_254 = value_257
                                        if value_254:
                                            value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_259)
                                            value_258 = value_259
                                        else:
                                            value_260 = local_t2p_l1960_1baf76544d_249
                                            value_261 = _Cell(value_260)
                                            _stmt_stack[-1].append(value_261)
                                            value_262 = local_t2p_l1958_64a041347a_230
                                            value_263 = _Cell(value_262)
                                            _stmt_stack[-1].append(value_263)
                                            value_264 = local_t2p_l1959_956617fd9c_243
                                            value_265 = _Cell(value_264)
                                            _stmt_stack[-1].append(value_265)
                                            def value_266():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_267 = _Vector([], 0)
                                                        local_t2p_l1961_2b72974e14_267 = _roots.bind(_Cell(value_267))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_269 = _roots.keep(local_t2p_l1961_2b72974e14_267)
                                                    value_270 = value_269
                                                return value_270
                                            value_271 = _roots.keep(value_266())
                                            value_272 = _Cell(value_271)
                                            _stmt_stack[-1].append(value_272)
                                            value_273 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_261, value_263, value_265, value_272)
                                            _stmt_stack[-1].append(value_273)
                                            value_258 = value_273
                                        value_274 = _roots.keep(value_258)
                                    value_228 = value_274
                                value_275 = _roots.keep(value_228)
                            raise _Return(value_275)
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_276 = local_t2p_l1932_807f741944_1.get()
                                local_t2p_l1962_a090753d35_276 = value_276
                                _roots.scopes[-1].append(local_t2p_l1962_a090753d35_276)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_278 = local_t2p_l1962_a090753d35_276
                                value_279 = _Cell(value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = "callback"
                                value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                                _stmt_stack[-1].append(value_281)
                                value_282 = _Cell(value_281)
                                _stmt_stack[-1].append(value_282)
                                value_283 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_279, value_282)
                                _stmt_stack[-1].append(value_283)
                                local_t2p_l1963_76f0b6ca26_283 = value_283
                                _roots.scopes[-1].append(local_t2p_l1963_76f0b6ca26_283)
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
                                value_285 = local_t2p_l1962_a090753d35_276
                                value_286 = _Cell(value_285)
                                _stmt_stack[-1].append(value_286)
                                value_287 = local_t2p_l1963_76f0b6ca26_283
                                value_288 = _Cell(value_287)
                                _stmt_stack[-1].append(value_288)
                                value_289 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_286, value_288)
                                _stmt_stack[-1].append(value_289)
                                local_t2p_l1964_7d83f17a53_289 = value_289
                                _roots.scopes[-1].append(local_t2p_l1964_7d83f17a53_289)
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
                            value_291 = local_t2p_l1964_7d83f17a53_289
                            value_292 = _Cell(value_291)
                            _stmt_stack[-1].append(value_292)
                            value_293 = local_t2p_l1962_a090753d35_276
                            value_294 = _Cell(value_293)
                            _stmt_stack[-1].append(value_294)
                            value_295 = local_t2p_l1963_76f0b6ca26_283
                            value_296 = _Cell(value_295)
                            _stmt_stack[-1].append(value_296)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_297 = local_t2p_l1936_768769824c_5.get()
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell("ctx")
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_298, value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = _Cell(value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = local_t2p_l1937_6f7a999de9_9
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = _roots.keep(_Vector([value_301, value_305], 2))
                                    local_t2p_l1965_cec1d26e1f_306 = _roots.bind(_Cell(value_306))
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
                                value_308 = _roots.keep(local_t2p_l1965_cec1d26e1f_306)
                                value_309 = value_308
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_292, value_294, value_296, value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = value_311
                        raise _Return(value_312)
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
                value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_313)
                raise _Return(value_313)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386(state, local_t2p_l2005_5e6587bdf0_0, local_t2p_l2006_4eeafad773_1, local_t2p_l2007_8fcd3faea7_2, local_t2p_l2008_5f870fe065_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386 = True
    with state._heap.frame(state, (local_t2p_l2005_5e6587bdf0_0, local_t2p_l2006_4eeafad773_1, local_t2p_l2007_8fcd3faea7_2, local_t2p_l2008_5f870fe065_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2008_5f870fe065_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2005_5e6587bdf0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2006_4eeafad773_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2007_8fcd3faea7_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture2.get()
                        value_21 = _Cell(value_20)
                        return value_13(value_16, value_19, value_21)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36), (state, capture0, capture1, capture2,))
                value_22 = _roots.keep(value_13(value_8, value_10, value_12))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_23)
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
