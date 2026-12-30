# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772 = False
def fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772(state, local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1, local_t2p_l191_cb775d94fb_2, local_t2p_l192_b4c235048b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772, unit_dee645e4c6e9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_3 as unit_dee645e4c6e9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772 = True
    with state._heap.frame(state, (local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1, local_t2p_l191_cb775d94fb_2, local_t2p_l192_b4c235048b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l191_cb775d94fb_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l190_f685e4f0ec_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l192_b4c235048b_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l189_8a5c294126_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_dee645e4c6e9.fn____npm_cache_packages_e149b34141797f1bdf_a2b07b6e24(state, value_6, value_8, value_10, value_12)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1, unit_53c53f76f3c5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_c as unit_53c53f76f3c5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1 = True
    with state._heap.frame(state, (local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l195_c327a541d6_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l194_cfeac37c04_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l196_c7afb23433_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l193_447a231ebb_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l196_c7afb23433_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_53c53f76f3c5.fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af = False
def fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af(state, local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af = True
    with state._heap.frame(state, (local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l281_864fd093f5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("message")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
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
