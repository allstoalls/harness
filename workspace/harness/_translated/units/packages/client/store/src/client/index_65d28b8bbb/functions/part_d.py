# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_src_client_index_t_0dbef2ae65 = False
def fn_packages_client_store_src_client_index_t_0dbef2ae65(state, local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1, local_t2p_l359_4d42653e51_2, local_t2p_l360_0fb3d2e78f_3, local_t2p_l361_5f6d7b4964_4):
    "Generated function: fn_packages_client_store_src_client_index_t_0dbef2ae65"
    global _linked_fn_packages_client_store_src_client_index_t_0dbef2ae65, unit_a2e5f9424655
    if not _linked_fn_packages_client_store_src_client_index_t_0dbef2ae65:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_e as unit_a2e5f9424655
        _linked_fn_packages_client_store_src_client_index_t_0dbef2ae65 = True
    with state._heap.frame(state, (local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1, local_t2p_l359_4d42653e51_2, local_t2p_l360_0fb3d2e78f_3, local_t2p_l361_5f6d7b4964_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l357_942e417ea2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l361_5f6d7b4964_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l358_0a0b7adb78_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l359_4d42653e51_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a2e5f9424655.fn_packages_client_store_src_client_index_t_440d471162(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_packages_client_store_src_client_index_t_8437a29d95 = False
def fn_packages_client_store_src_client_index_t_8437a29d95(state, local_t2p_l472_0e053d156a_0, local_t2p_l473_c953517ffb_1, local_t2p_l474_1c07885d0b_2, local_t2p_l475_7e914a0058_3, local_t2p_l476_ffeb3cef7b_4, local_t2p_l477_c38470c0d3_5):
    "Generated function: fn_packages_client_store_src_client_index_t_8437a29d95"
    global _linked_fn_packages_client_store_src_client_index_t_8437a29d95, unit_11a149723aa0, unit_f27a6b9cd6f7
    if not _linked_fn_packages_client_store_src_client_index_t_8437a29d95:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_0 as unit_11a149723aa0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_packages_client_store_src_client_index_t_8437a29d95 = True
    with state._heap.frame(state, (local_t2p_l472_0e053d156a_0, local_t2p_l473_c953517ffb_1, local_t2p_l474_1c07885d0b_2, local_t2p_l475_7e914a0058_3, local_t2p_l476_ffeb3cef7b_4, local_t2p_l477_c38470c0d3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l472_0e053d156a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l473_c953517ffb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l477_c38470c0d3_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l474_1c07885d0b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l475_7e914a0058_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l477_c38470c0d3_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArgsFrom_100569____7ec8c85c6d(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_11a149723aa0.fn_packages_client_store_src_client_index_t_bd8277b593(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_packages_client_store_src_client_index_t_c3ce89934b = False
def fn_packages_client_store_src_client_index_t_c3ce89934b(state):
    "Generated function: fn_packages_client_store_src_client_index_t_c3ce89934b"
    global _linked_fn_packages_client_store_src_client_index_t_c3ce89934b, unit_5f0f0cb32e4c, unit_c5fed1039dd5
    if not _linked_fn_packages_client_store_src_client_index_t_c3ce89934b:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_1 as unit_5f0f0cb32e4c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_store_src_client_index_t_c3ce89934b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_store_src_client_index_ts:2783")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("shallowEqual")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_5f0f0cb32e4c.fn_packages_client_store_src_client_index_t_ac06811a03(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_5f0f0cb32e4c.fn_packages_client_store_src_client_index_t_ac06811a03, invoke, clone, state._function_code(unit_5f0f0cb32e4c.fn_packages_client_store_src_client_index_t_ac06811a03), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_packages_client_store_src_client_index_t_fdb3841540 = False
def fn_packages_client_store_src_client_index_t_fdb3841540(state):
    "Generated function: fn_packages_client_store_src_client_index_t_fdb3841540"
    global _linked_fn_packages_client_store_src_client_index_t_fdb3841540, unit_11a149723aa0, unit_c5fed1039dd5
    if not _linked_fn_packages_client_store_src_client_index_t_fdb3841540:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_0 as unit_11a149723aa0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_store_src_client_index_t_fdb3841540 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_store_src_client_index_ts:5154")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("createSnapshotStore")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_11a149723aa0.fn_packages_client_store_src_client_index_t_106f68ee95(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_11a149723aa0.fn_packages_client_store_src_client_index_t_106f68ee95, invoke, clone, state._function_code(unit_11a149723aa0.fn_packages_client_store_src_client_index_t_106f68ee95), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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
