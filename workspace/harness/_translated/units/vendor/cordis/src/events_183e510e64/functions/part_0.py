# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_async_98_ec09155827 = False
def fn_vendor_cordis_src_events_ts_t2p_async_98_ec09155827(state, local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_98_ec09155827"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_ec09155827, unit_a28d0c353178, unit_f04bce8feb40
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_ec09155827:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_ec09155827 = True
    with state._heap.frame(state, (local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l188_42f5e9db0d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l188_42f5e9db0d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l187_a8ac76b31e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_98_5036c85228(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_98_5036c85228, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_98_5036c85228), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_98_617835d153 = False
def fn_vendor_cordis_src_events_ts_t2p_async_98_617835d153(state, local_t2p_l250_56655f14ae_0, local_t2p_l251_ee109d0e5e_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_98_617835d153"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_617835d153, unit_a28d0c353178, unit_b23a9ebe5ff3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_617835d153:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_617835d153 = True
    with state._heap.frame(state, (local_t2p_l250_56655f14ae_0, local_t2p_l251_ee109d0e5e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l251_ee109d0e5e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("thisArg_9915")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l251_ee109d0e5e_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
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
                value_11 = local_t2p_l251_ee109d0e5e_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l250_56655f14ae_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_98_3710ce0a4f(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_98_3710ce0a4f, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_98_3710ce0a4f), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_98_663e764c1f = False
def fn_vendor_cordis_src_events_ts_t2p_async_98_663e764c1f(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_98_663e764c1f"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_663e764c1f, unit_a28d0c353178, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_663e764c1f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_663e764c1f = True
    with state._heap.frame(state, (local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l253_976a7ba71d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l253_976a7ba71d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:9914:9936:arrayPattern")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_12)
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
                value_14 = local_t2p_l253_976a7ba71d_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l252_8ef0626be3_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return fn_vendor_cordis_src_events_ts_t2p_async_98_617835d153(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(fn_vendor_cordis_src_events_ts_t2p_async_98_617835d153, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_async_98_617835d153), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_22)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ba4662dd22 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_ba4662dd22(state, local_t2p_l381_1f63369ed3_0, local_t2p_l382_eec980ca0d_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_ba4662dd22"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ba4662dd22, unit_a28d0c353178, unit_b0415463b923
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ba4662dd22:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ba4662dd22 = True
    with state._heap.frame(state, (local_t2p_l381_1f63369ed3_0, local_t2p_l382_eec980ca0d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l382_eec980ca0d_1.get()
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
                value_9 = local_t2p_l382_eec980ca0d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l381_1f63369ed3_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_0bebe6e5d2(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_0bebe6e5d2, invoke, clone, state._function_code(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_0bebe6e5d2), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_993cf90f55 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_993cf90f55(state, local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_993cf90f55"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_993cf90f55, unit_a28d0c353178, unit_d52fb743b474
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_993cf90f55:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_993cf90f55 = True
    with state._heap.frame(state, (local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l396_9ca710b6bd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("thisArg_11468")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l396_9ca710b6bd_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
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
                value_11 = local_t2p_l396_9ca710b6bd_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l395_a63f6b0a08_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_0bd5a8fbf2(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_0bd5a8fbf2, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_0bd5a8fbf2), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_129_71fc71c7f7 = False
def fn_vendor_cordis_src_events_ts_t2p_call_129_71fc71c7f7(state, local_t2p_l463_04970c883d_0, local_t2p_l464_06b95a23fa_1, local_t2p_l465_674f3ec0aa_2, local_t2p_l466_b2a921a891_3, local_t2p_l467_77efe3b9a4_4, local_t2p_l468_2160f67ed6_5, local_t2p_l469_aa49a37ac2_6):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_129_71fc71c7f7"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_129_71fc71c7f7, unit_b0415463b923
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_129_71fc71c7f7:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_129_71fc71c7f7 = True
    with state._heap.frame(state, (local_t2p_l463_04970c883d_0, local_t2p_l464_06b95a23fa_1, local_t2p_l465_674f3ec0aa_2, local_t2p_l466_b2a921a891_3, local_t2p_l467_77efe3b9a4_4, local_t2p_l468_2160f67ed6_5, local_t2p_l469_aa49a37ac2_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l463_04970c883d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l464_06b95a23fa_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l465_674f3ec0aa_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l469_aa49a37ac2_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l466_b2a921a891_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l467_77efe3b9a4_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_fn_12950_4dacf64116(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_21ae90d3dd = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_21ae90d3dd(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_21ae90d3dd"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_21ae90d3dd, unit_232313f05355, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b23a9ebe5ff3, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_21ae90d3dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_21ae90d3dd = True
    with state._heap.frame(state, (local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("thisArg")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l508_c00033ee7a_6 = value_6
                _roots.scopes[-1].append(local_t2p_l508_c00033ee7a_6)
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
                value_8 = _Cell("hooks")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l509_30ff9f5cf5_10 = value_10
                _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_10)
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
                value_12 = _Cell("inner")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l510_f728cb540b_14 = value_14
                _roots.scopes[-1].append(local_t2p_l510_f728cb540b_14)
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
                value_16 = _Cell("index")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l511_fda375da5f_18 = value_18
                _roots.scopes[-1].append(local_t2p_l511_fda375da5f_18)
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
                value_20 = _Cell("dispatch")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l512_06d1e42187_22 = value_22
                _roots.scopes[-1].append(local_t2p_l512_06d1e42187_22)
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
                        value_24 = local_t2p_l506_edb8dfdf9f_1.get()
                        local_t2p_l513_e75f8ec5d5_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l513_e75f8ec5d5_24)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l513_e75f8ec5d5_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "_resolve"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l514_a1b60fd3d9_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_31)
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
                        value_33 = local_t2p_l513_e75f8ec5d5_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l514_a1b60fd3d9_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l515_5a7553e71f_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_37)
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
                    value_39 = local_t2p_l515_5a7553e71f_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l513_e75f8ec5d5_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l514_a1b60fd3d9_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        try:
                            value_45 = "waterfall"
                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                            value_47 = _Cell(value_46)
                            value_48 = local_t2p_l507_974132fc1e_2.get()
                            value_49 = _Cell(value_48)
                            value_50 = _Vector([value_47, value_49], 2)
                            local_t2p_l516_ae30b01bc5_50 = _roots.bind(_Cell(value_50))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l516_ae30b01bc5_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l517_0d317d136f_58 = _roots.bind(_Cell(value_58))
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
                value_60 = local_t2p_l508_c00033ee7a_6
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l518_0660c091ee_61 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_63 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l517_0d317d136f_58.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_66, value_67)
                                    _stmt_stack[-1].append(value_68)
                                    local_t2p_l518_0660c091ee_61.value = value_68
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
                            except _Thrown as value_64:
                                if value_64.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l519_8cffd8b1b1_68 = _roots.bind(_Cell(value_64.value))
                                        with _roots.heap.statement_context:
                                            value_70 = None
                                            try:
                                                try:
                                                    def value_72():
                                                        with _roots.heap.statement_context:
                                                            value_73 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_75 = local_t2p_l517_0d317d136f_58.get()
                                                                        _stmt_stack[-1].append(value_75)
                                                                        value_76 = _Cell(value_75)
                                                                        _stmt_stack[-1].append(value_76)
                                                                        value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_76)
                                                                except _Thrown as value_74:
                                                                    if value_74.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l520_24a0ed1c81_77 = _roots.bind(_Cell(value_74.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_74:
                                                                value_73 = value_74
                                                            if not isinstance(value_73, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_73):
                                                                        pass
                                                                except BaseException as value_74:
                                                                    value_73 = value_74
                                                            if value_73 is not None:
                                                                raise value_73
                                                    value_72()
                                                except _Thrown as value_71:
                                                    if value_71.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l521_fb7dbd9e24_78 = _roots.bind(_Cell(value_71.value))
                                                    else:
                                                        raise
                                            except BaseException as value_71:
                                                value_70 = value_71
                                            if not isinstance(value_70, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_70):
                                                        pass
                                                except BaseException as value_71:
                                                    value_70 = value_71
                                            if value_70 is not None:
                                                raise value_70
                                        _stmt_stack.append([])
                                        try:
                                            value_80 = local_t2p_l519_8cffd8b1b1_68.get()
                                            _stmt_stack[-1].append(value_80)
                                            raise _Thrown("_exception_e18b50ad06c684", value_80, True)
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
                        except BaseException as value_64:
                            value_63 = value_64
                        if not isinstance(value_63, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_63):
                                    pass
                            except BaseException as value_64:
                                value_63 = value_64
                        if value_63 is not None:
                            raise value_63
                    value_81 = local_t2p_l518_0660c091ee_61.get()
                    _stmt_stack[-1].append(value_81)
                    value_82 = value_81
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_83)
            with _roots.heap.statement_context:
                value_85 = local_t2p_l509_30ff9f5cf5_10
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l522_60f1e343f3_86 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_88 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l517_0d317d136f_58.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    local_t2p_l522_60f1e343f3_86.value = value_93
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
                            except _Thrown as value_89:
                                if value_89.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l523_dc52ff6926_93 = _roots.bind(_Cell(value_89.value))
                                        with _roots.heap.statement_context:
                                            value_95 = None
                                            try:
                                                try:
                                                    def value_97():
                                                        with _roots.heap.statement_context:
                                                            value_98 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_100 = local_t2p_l517_0d317d136f_58.get()
                                                                        _stmt_stack[-1].append(value_100)
                                                                        value_101 = _Cell(value_100)
                                                                        _stmt_stack[-1].append(value_101)
                                                                        value_102 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_101)
                                                                except _Thrown as value_99:
                                                                    if value_99.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l524_fe15ee999e_102 = _roots.bind(_Cell(value_99.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_99:
                                                                value_98 = value_99
                                                            if not isinstance(value_98, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_98):
                                                                        pass
                                                                except BaseException as value_99:
                                                                    value_98 = value_99
                                                            if value_98 is not None:
                                                                raise value_98
                                                    value_97()
                                                except _Thrown as value_96:
                                                    if value_96.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l525_a3d70e171d_103 = _roots.bind(_Cell(value_96.value))
                                                    else:
                                                        raise
                                            except BaseException as value_96:
                                                value_95 = value_96
                                            if not isinstance(value_95, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_95):
                                                        pass
                                                except BaseException as value_96:
                                                    value_95 = value_96
                                            if value_95 is not None:
                                                raise value_95
                                        _stmt_stack.append([])
                                        try:
                                            value_105 = local_t2p_l523_dc52ff6926_93.get()
                                            _stmt_stack[-1].append(value_105)
                                            raise _Thrown("_exception_e18b50ad06c684", value_105, True)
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
                        except BaseException as value_89:
                            value_88 = value_89
                        if not isinstance(value_88, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_88):
                                    pass
                            except BaseException as value_89:
                                value_88 = value_89
                        if value_88 is not None:
                            raise value_88
                    value_106 = local_t2p_l522_60f1e343f3_86.get()
                    _stmt_stack[-1].append(value_106)
                    value_107 = value_106
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_86, value_108)
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l517_0d317d136f_58.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(2.0)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_111, value_112)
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
                value_114 = local_t2p_l510_f728cb540b_14
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                with _roots.heap.scope_context:
                    try:
                        value_116 = local_t2p_l507_974132fc1e_2.get()
                        local_t2p_l526_573d1a5220_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l526_573d1a5220_116)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l526_573d1a5220_116
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = "pop"
                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_119, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l527_e0c5459c24_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l527_e0c5459c24_123)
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
                        value_125 = local_t2p_l526_573d1a5220_116
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = local_t2p_l527_e0c5459c24_123
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_126, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l528_c499f3437c_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l528_c499f3437c_129)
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
                    value_131 = local_t2p_l528_c499f3437c_129
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = local_t2p_l526_573d1a5220_116
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = local_t2p_l527_e0c5459c24_123
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    with _roots.heap.scope_context:
                        try:
                            value_137 = _Vector([], 0)
                            local_t2p_l529_e1ecbfe862_137 = _roots.bind(_Cell(value_137))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_139 = _roots.keep(local_t2p_l529_e1ecbfe862_137)
                        value_140 = value_139
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_132, value_134, value_136, value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = value_142
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_144)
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
                value_146 = local_t2p_l511_fda375da5f_18
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = 0.0
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_148,))
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_147, value_150)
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
                value_152 = local_t2p_l512_06d1e42187_22
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("dispatch")
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(0.0)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell("")
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(True)
                _stmt_stack[-1].append(value_158)
                value_159 = local_t2p_l505_c54c4e8bce_0.get()
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = local_t2p_l507_974132fc1e_2.get()
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = local_t2p_l508_c00033ee7a_6
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = local_t2p_l509_30ff9f5cf5_10
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = local_t2p_l510_f728cb540b_14
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = local_t2p_l511_fda375da5f_18
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = local_t2p_l512_06d1e42187_22
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                def value_173(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7, argument8, argument9, argument10):
                        return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_call_127_a0220ea8aa(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                    def clone():
                        value_174 = capture0.get()
                        value_175 = _Cell(value_174)
                        value_176 = capture1.get()
                        value_177 = _storage._copy_e18b50ad06c684(value_176, True)
                        value_178 = _Cell(value_177)
                        value_179 = capture2.get()
                        value_180 = _Cell(value_179)
                        value_181 = capture3.get()
                        value_182 = _Cell(value_181)
                        value_183 = capture4.get()
                        value_184 = _Cell(value_183)
                        value_185 = capture5.get()
                        value_186 = _Cell(value_185)
                        value_187 = capture6.get()
                        value_188 = _Cell(value_187)
                        return value_173(value_175, value_178, value_180, value_182, value_184, value_186, value_188)
                    return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_call_127_a0220ea8aa, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_call_127_a0220ea8aa), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_189 = _roots.keep(value_173(value_160, value_162, value_164, value_166, value_168, value_170, value_172))
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_154, value_155, value_156, value_157, value_158, value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_153, value_192)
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
                value_194 = local_t2p_l512_06d1e42187_22
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                with _roots.heap.scope_context:
                    try:
                        value_200 = _Vector([], 0)
                        local_t2p_l530_ba9203539e_200 = _roots.bind(_Cell(value_200))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_202 = _roots.keep(local_t2p_l530_ba9203539e_200)
                    value_203 = value_202
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell("dispatch")
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(True)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_197, value_199, value_204, value_205, value_206)
                _stmt_stack[-1].append(value_207)
                raise _Return(value_207)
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
                value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_208)
                raise _Return(value_208)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_7475__3f2c8f391f = False
def fn_vendor_cordis_src_events_ts_t2p_fn_7475__3f2c8f391f(state, local_t2p_l688_493fa9e565_0, local_t2p_l689_b1b645e8d3_1, local_t2p_l690_e5fb00f723_2, local_t2p_l691_23161ab220_3, local_t2p_l692_134db50d7d_4, local_t2p_l693_291882e2f9_5, local_t2p_l694_4663863b8a_6, local_t2p_l695_c036deef79_7, local_t2p_l696_cdc11a75b6_8):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_7475__3f2c8f391f"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7475__3f2c8f391f, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7475__3f2c8f391f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7475__3f2c8f391f = True
    with state._heap.frame(state, (local_t2p_l688_493fa9e565_0, local_t2p_l689_b1b645e8d3_1, local_t2p_l690_e5fb00f723_2, local_t2p_l691_23161ab220_3, local_t2p_l692_134db50d7d_4, local_t2p_l693_291882e2f9_5, local_t2p_l694_4663863b8a_6, local_t2p_l695_c036deef79_7, local_t2p_l696_cdc11a75b6_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l690_e5fb00f723_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                if value_14:
                    value_16 = local_t2p_l696_cdc11a75b6_8.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    with _roots.heap.scope_context:
                        try:
                            value_20 = _Vector([], 0)
                            local_t2p_l697_7c5a81d2ed_20 = _roots.bind(_Cell(value_20))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = _roots.keep(local_t2p_l697_7c5a81d2ed_20)
                        value_23 = value_22
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell("next")
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(True)
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_24, value_25, value_26)
                    _stmt_stack[-1].append(value_27)
                    value_15 = value_27
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l689_b1b645e8d3_1.get()
                            local_t2p_l698_842daee19c_28 = value_28
                            _roots.scopes[-1].append(local_t2p_l698_842daee19c_28)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l698_842daee19c_28
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = "call"
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_31, value_34)
                            _stmt_stack[-1].append(value_35)
                            local_t2p_l699_7be156771c_35 = value_35
                            _roots.scopes[-1].append(local_t2p_l699_7be156771c_35)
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
                            value_37 = local_t2p_l698_842daee19c_28
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l699_7be156771c_35
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_38, value_40)
                            _stmt_stack[-1].append(value_41)
                            local_t2p_l700_7aaa304b72_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l700_7aaa304b72_41)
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
                        value_43 = local_t2p_l700_7aaa304b72_41
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l698_842daee19c_28
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l699_7be156771c_35
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        with _roots.heap.scope_context:
                            try:
                                value_49 = local_t2p_l694_4663863b8a_6.get()
                                value_50 = _Cell(value_49)
                                value_51 = local_t2p_l695_c036deef79_7.get()
                                value_52 = _Cell(value_51)
                                value_53 = local_t2p_l696_cdc11a75b6_8.get()
                                value_54 = _Cell(value_53)
                                value_55 = _Vector([value_50, value_52, value_54], 3)
                                local_t2p_l701_5f794eb7c4_55 = _roots.bind(_Cell(value_55))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_57 = _roots.keep(local_t2p_l701_5f794eb7c4_55)
                            value_58 = value_57
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_44, value_46, value_48, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = value_60
                    value_15 = value_61
                _roots.operands[0].append(value_15)
                return value_15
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
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_7632__260e75ab5b = False
def fn_vendor_cordis_src_events_ts_t2p_fn_7632__260e75ab5b(state, local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2, local_t2p_l712_bf83713cf2_3, local_t2p_l713_5ca124dbfe_4, local_t2p_l714_8cfc59fefb_5):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_7632__260e75ab5b"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7632__260e75ab5b, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7632__260e75ab5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7632__260e75ab5b = True
    with state._heap.frame(state, (local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2, local_t2p_l712_bf83713cf2_3, local_t2p_l713_5ca124dbfe_4, local_t2p_l714_8cfc59fefb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = True
                            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_7,))
                            local_t2p_l715_cfe8407563_8 = value_8
                            _roots.scopes[-1].append(local_t2p_l715_cfe8407563_8)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l710_4392852b6a_1.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = local_t2p_l715_cfe8407563_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_11, value_13)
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
                        value_15 = local_t2p_l715_cfe8407563_8
                        value_16 = value_15
                    value_17 = _roots.keep(value_16)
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
                value_18 = local_t2p_l711_e6ca9a797e_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    try:
                        value_24 = _Vector([], 0)
                        local_t2p_l716_627dc18c6e_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l716_627dc18c6e_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("dispose")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_21, value_23, value_28, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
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
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_32)
                return value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_export_v_3407358a5f = False
def fn_vendor_cordis_src_events_ts_t2p_export_v_3407358a5f(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_export_v_3407358a5f"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_export_v_3407358a5f, unit_2e5ff991553d
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_export_v_3407358a5f:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        _linked_fn_vendor_cordis_src_events_ts_t2p_export_v_3407358a5f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_events_ts_EventsServic_830621878d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
