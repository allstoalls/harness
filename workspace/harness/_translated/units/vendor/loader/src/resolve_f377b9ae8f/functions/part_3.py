# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_module__126f28d485 = False
def fn_vendor_loader_src_resolve_ts_t2p_module__126f28d485(state) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__126f28d485"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__126f28d485, unit_18fc1bd940ca, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__126f28d485:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__126f28d485 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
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
                value_4 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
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
                value_7 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0 = False
def fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0:
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_cf84773897 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_cf84773897(state, local_t2p_l109_9cb708f1bd_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_cf84773897"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_cf84773897, unit_a28d0c353178, unit_d0dc761b53e7
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_cf84773897:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_8 as unit_d0dc761b53e7
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_cf84773897 = True
    with state._heap.frame(state, (local_t2p_l109_9cb708f1bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l109_9cb708f1bd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3, invoke, clone, state._function_code(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3), (state, ))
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_713d06ad5a = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_713d06ad5a(state, local_t2p_l110_ea352cdc7a_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_713d06ad5a"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_713d06ad5a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_713d06ad5a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_713d06ad5a = True
    with state._heap.frame(state, (local_t2p_l110_ea352cdc7a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l110_ea352cdc7a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("error_2459")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l110_ea352cdc7a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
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
                value_10 = local_t2p_l110_ea352cdc7a_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_vendor_loader_src_resolve_ts_t2p_async_1_cf84773897(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_loader_src_resolve_ts_t2p_async_1_cf84773897, invoke, clone, state._function_code(fn_vendor_loader_src_resolve_ts_t2p_async_1_cf84773897), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_7dec2d0e74 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_7dec2d0e74(state, local_t2p_l112_d2555c70f0_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_7dec2d0e74"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_7dec2d0e74, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_7dec2d0e74:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_7dec2d0e74 = True
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l112_d2555c70f0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12(state, local_t2p_l113_2af19f2002_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12 = True
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return fn_vendor_loader_src_resolve_ts_t2p_async_1_7dec2d0e74(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(fn_vendor_loader_src_resolve_ts_t2p_async_1_7dec2d0e74, invoke, clone, state._function_code(fn_vendor_loader_src_resolve_ts_t2p_async_1_7dec2d0e74), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_7, value_10)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c7de6c8ea0 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_c7de6c8ea0(state, local_t2p_l133_93c8fd8dd5_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_c7de6c8ea0"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c7de6c8ea0, unit_a28d0c353178, unit_c6d0a8d45985
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c7de6c8ea0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_f as unit_c6d0a8d45985
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c7de6c8ea0 = True
    with state._heap.frame(state, (local_t2p_l133_93c8fd8dd5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l133_93c8fd8dd5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("temp_2258")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l133_93c8fd8dd5_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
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
                value_10 = local_t2p_l133_93c8fd8dd5_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_1_4dd6b10775(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_1_4dd6b10775, invoke, clone, state._function_code(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_1_4dd6b10775), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_26e2eb31f8 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_26e2eb31f8(state, local_t2p_l163_2b47db7f96_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_26e2eb31f8"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_26e2eb31f8, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_26e2eb31f8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_26e2eb31f8 = True
    with state._heap.frame(state, (local_t2p_l163_2b47db7f96_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l163_2b47db7f96_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l163_2b47db7f96_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_7)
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

_linked_fn_vendor_loader_src_resolve_ts_RENAME_BACK_811194fe9f = False
def fn_vendor_loader_src_resolve_ts_RENAME_BACK_811194fe9f(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_RENAME_BACK_811194fe9f"
    global _linked_fn_vendor_loader_src_resolve_ts_RENAME_BACK_811194fe9f, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_RENAME_BACK_811194fe9f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_RENAME_BACK_811194fe9f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("RENAME_BACKOFF")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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
