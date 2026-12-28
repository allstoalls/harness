# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7(state, local_t2p_l101_11840e347f_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7, unit_1353e05fb7b6, unit_a28d0c353178, unit_f3e69b8f1871, unit_fabee925a72d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_e as unit_1353e05fb7b6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_7 as unit_fabee925a72d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7 = True
    with state._heap.frame(state, (local_t2p_l101_11840e347f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l101_11840e347f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l101_11840e347f_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2, invoke, clone, state._function_code(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_11)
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
                        value_13 = local_t2p_l101_11840e347f_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d, invoke, clone, state._function_code(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_17)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4 = False
def fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4(state, local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1, local_t2p_l104_7e36effbcb_2, local_t2p_l105_94afa48e74_3):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4, unit_7dcb9486d749, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4 = True
    with state._heap.frame(state, (local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1, local_t2p_l104_7e36effbcb_2, local_t2p_l105_94afa48e74_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l103_c6600a5705_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l105_94afa48e74_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l102_cfdbf1cea5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l105_94afa48e74_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_isTransient_7ac3efff8b(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571(state, local_t2p_l233_e0ea624ee3_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571, unit_18fc1bd940ca, unit_46acd96066bc, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571 = True
    with state._heap.frame(state, (local_t2p_l233_e0ea624ee3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_vendor_loader_src_resolve_ts_cache_868___12981c984a.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("cache")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l233_e0ea624ee3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("scope_3643")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_343649____fed1b90d65(state, value_6, value_11, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                _stmt_stack[-1].append(value_15)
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
                value_16 = local_t2p_l233_e0ea624ee3_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18():
                    def invoke(argument0):
                        return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf(state, _Cell(argument0))
                    def clone():
                        return value_18()
                    return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf), (state, ))
                value_19 = _roots.keep(value_18())
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_20)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4(state, local_t2p_l235_26c22d455c_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4, unit_46acd96066bc, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4 = True
    with state._heap.frame(state, (local_t2p_l235_26c22d455c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l235_26c22d455c_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l235_26c22d455c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("resolve_3702")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_8)
                value_10 = not (value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_13)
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
                value_15 = local_t2p_l235_26c22d455c_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke(argument0):
                        return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4(state, _Cell(argument0))
                    def clone():
                        return value_17()
                    return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_19)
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
