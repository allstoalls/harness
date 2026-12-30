# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29(state, local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, local_t2p_l1239_e2d518f83b_2, local_t2p_l1240_56958605a0_3, local_t2p_l1241_07ee27cf61_4, local_t2p_l1242_d079ed5c2a_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29, unit_168f5efb5441, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_4 as unit_168f5efb5441
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29 = True
    with state._heap.frame(state, (local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, local_t2p_l1239_e2d518f83b_2, local_t2p_l1240_56958605a0_3, local_t2p_l1241_07ee27cf61_4, local_t2p_l1242_d079ed5c2a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1237_51684aa8a9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1238_cfe46f1cdd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1242_d079ed5c2a_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1239_e2d518f83b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1240_56958605a0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1242_d079ed5c2a_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_8d95045146(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3(state, local_t2p_l1296_9c730cf0af_0, local_t2p_l1297_92a6578337_1, local_t2p_l1298_908198bfe8_2, local_t2p_l1299_edf5fcfe9a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3, unit_168f5efb5441, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_4 as unit_168f5efb5441
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3 = True
    with state._heap.frame(state, (local_t2p_l1296_9c730cf0af_0, local_t2p_l1297_92a6578337_1, local_t2p_l1298_908198bfe8_2, local_t2p_l1299_edf5fcfe9a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1297_92a6578337_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1299_edf5fcfe9a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1296_9c730cf0af_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1299_edf5fcfe9a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4(state, value_6, value_8, value_10, value_15)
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
