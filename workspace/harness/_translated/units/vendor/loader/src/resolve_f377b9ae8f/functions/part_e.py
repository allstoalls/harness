# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5 = False
def fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5, unit_18fc1bd940ca, unit_1a4b5fcdef93, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_5 as unit_1a4b5fcdef93
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("createResolve")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("createResolve_3590")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319(state)
                    def clone():
                        return value_5()
                    return _Function(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319, invoke, clone, state._function_code(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l61_2f58a2b6a6_10 = _roots.bind(_Cell(value_10))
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
                value_12 = local_t2p_l61_2f58a2b6a6_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2(state, local_t2p_l100_b145b592de_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2, unit_46acd96066bc, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2 = True
    with state._heap.frame(state, (local_t2p_l100_b145b592de_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l100_b145b592de_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba), (state, ))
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063 = False
def fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, local_t2p_l146_e0c98ecf34_2, local_t2p_l147_f90dc91665_3):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063, unit_8cb2786f2d0d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063 = True
    with state._heap.frame(state, (local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, local_t2p_l146_e0c98ecf34_2, local_t2p_l147_f90dc91665_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l147_f90dc91665_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l144_afba9a0f90_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l145_0cd52f4c23_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_fn_2074_ff74105a1c(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533(state, local_t2p_l230_8e22a7c75d_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533 = True
    with state._heap.frame(state, (local_t2p_l230_8e22a7c75d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l230_8e22a7c75d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l230_8e22a7c75d_0.get()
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2 = False
def fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2(state, local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2, unit_8cb2786f2d0d, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2 = True
    with state._heap.frame(state, (local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l248_babe08786a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l250_56655f14ae_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l247_8ba40fafca_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l250_56655f14ae_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_resolveScop_446ab55832(state, value_6, value_8, value_10, value_15)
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
