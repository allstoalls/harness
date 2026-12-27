# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715 = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_events_ts_t2p_async_98_659ca9b9ca = False
def fn_vendor_cordis_src_events_ts_t2p_async_98_659ca9b9ca(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_98_659ca9b9ca"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_659ca9b9ca, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_659ca9b9ca:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_659ca9b9ca = True
    with state._heap.frame(state, (local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l145_0cd52f4c23_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_10_7082508c00 = False
def fn_vendor_cordis_src_events_ts_t2p_async_10_7082508c00(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_10_7082508c00"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_10_7082508c00, unit_a28d0c353178, unit_f04bce8feb40
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_10_7082508c00:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_10_7082508c00 = True
    with state._heap.frame(state, (local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l216_8c17a7d239_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l213_82c75efeee_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l214_0cab2ba1c0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l215_d22d0faa12_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_10_093c88da5d(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture2.get()
                        value_19 = _Cell(value_18)
                        return value_13(value_15, value_17, value_19)
                    return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_10_093c88da5d, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_10_093c88da5d), (state, capture0, capture1, capture2,))
                value_20 = _roots.keep(value_13(value_8, value_10, value_12))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_21)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_8900590094 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_8900590094(state, local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_8900590094"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_8900590094, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_8900590094:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_8900590094 = True
    with state._heap.frame(state, (local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l347_8684e3be51_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_e8f61f4c83 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_e8f61f4c83(state, local_t2p_l358_0a0b7adb78_0, local_t2p_l359_4d42653e51_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_e8f61f4c83"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_e8f61f4c83, unit_2ae09099f07c, unit_73e301235121, unit_a28d0c353178, unit_b23a9ebe5ff3, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_e8f61f4c83:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_e8f61f4c83 = True
    with state._heap.frame(state, (local_t2p_l358_0a0b7adb78_0, local_t2p_l359_4d42653e51_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l359_4d42653e51_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("vendor_cordis_src_events_ts:465")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("isBailed")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_ven_42f933fab1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_ven_42f933fab1, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_ven_42f933fab1), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l359_4d42653e51_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("result_11593")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _roots.keep(_Vector([value_22], 1))
                        local_t2p_l360_0fb3d2e78f_23 = _roots.bind(_Cell(value_23))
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
                    value_25 = _roots.keep(local_t2p_l360_0fb3d2e78f_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("isBailed")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_15, value_17, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_31)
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
                value_33 = local_t2p_l359_4d42653e51_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l358_0a0b7adb78_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0):
                    def invoke(argument1):
                        return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_c5c859d1cd(state, capture0, _Cell(argument1))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        return value_37(value_39)
                    return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_c5c859d1cd, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_c5c859d1cd), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_887c61a451 = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_887c61a451(state, local_t2p_l618_d76d2823e2_0, local_t2p_l619_1075a75d17_1, local_t2p_l620_e3a4465859_2, local_t2p_l621_978a7447ec_3, local_t2p_l622_45ac3b43a3_4):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_887c61a451"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_887c61a451, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_887c61a451:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_887c61a451 = True
    with state._heap.frame(state, (local_t2p_l618_d76d2823e2_0, local_t2p_l619_1075a75d17_1, local_t2p_l620_e3a4465859_2, local_t2p_l621_978a7447ec_3, local_t2p_l622_45ac3b43a3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("result")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l623_9ee99d117b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l623_9ee99d117b_8)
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
                value_10 = _Cell("label")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l624_a8286437f2_12 = value_12
                _roots.scopes[-1].append(local_t2p_l624_a8286437f2_12)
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
                value_14 = local_t2p_l622_45ac3b43a3_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = "object"
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_19, value_22)
                value_24 = not (value_23)
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_25,))
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_27)
                if value_28:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_29)
                                            local_t2p_l625_0c37b66775_29 = value_29
                                            _roots.scopes[-1].append(local_t2p_l625_0c37b66775_29)
                                        with _roots.heap.statement_context:
                                            value_31 = local_t2p_l625_0c37b66775_29
                                            value_32 = _Cell(value_31)
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = _Cell("prepend")
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = local_t2p_l622_45ac3b43a3_4.get()
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _Cell(value_34)
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_32, value_33, value_35)
                                        value_37 = local_t2p_l625_0c37b66775_29
                                        value_38 = value_37
                                    local_t2p_l626_61cc1c48af_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l626_61cc1c48af_38)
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
                                    value_40 = local_t2p_l626_61cc1c48af_38
                                    local_t2p_l622_45ac3b43a3_4.value = value_40
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_41 = local_t2p_l626_61cc1c48af_38
                                value_42 = value_41
                            value_43 = _roots.keep(value_42)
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
                    pass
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
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l619_1075a75d17_1.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("ctx")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("fiber")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l627_ec02110cf1_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l627_ec02110cf1_50)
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
                        value_52 = local_t2p_l627_ec02110cf1_50
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = "assertActive"
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_53, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l628_7e537a3793_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l628_7e537a3793_57)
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
                        value_59 = local_t2p_l627_ec02110cf1_50
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l628_7e537a3793_57
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_60, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l629_84820646ce_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l629_84820646ce_63)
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
                    value_65 = local_t2p_l629_84820646ce_63
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l627_ec02110cf1_50
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = local_t2p_l628_7e537a3793_57
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    with _roots.heap.scope_context:
                        try:
                            value_71 = _Vector([], 0)
                            local_t2p_l630_3cf3c6f06c_71 = _roots.bind(_Cell(value_71))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = _roots.keep(local_t2p_l630_3cf3c6f06c_71)
                        value_74 = value_73
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_66, value_68, value_70, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l619_1075a75d17_1.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell("ctx")
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_79, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell("reflect")
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_82, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    local_t2p_l631_a651988f89_84 = value_84
                                    _roots.scopes[-1].append(local_t2p_l631_a651988f89_84)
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
                                    value_86 = local_t2p_l631_a651988f89_84
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = "bind"
                                    value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_88,))
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_87, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    local_t2p_l632_8be0073996_91 = value_91
                                    _roots.scopes[-1].append(local_t2p_l632_8be0073996_91)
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
                                    value_93 = local_t2p_l631_a651988f89_84
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = local_t2p_l632_8be0073996_91
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_94, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    local_t2p_l633_e0a42c7c9f_97 = value_97
                                    _roots.scopes[-1].append(local_t2p_l633_e0a42c7c9f_97)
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
                                value_99 = local_t2p_l633_e0a42c7c9f_97
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l631_a651988f89_84
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = local_t2p_l632_8be0073996_91
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                with _roots.heap.scope_context:
                                    try:
                                        value_105 = local_t2p_l621_978a7447ec_3.get()
                                        value_106 = _Cell(value_105)
                                        value_107 = _Vector([value_106], 1)
                                        local_t2p_l634_a026369f9e_107 = _roots.bind(_Cell(value_107))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_109 = _roots.keep(local_t2p_l634_a026369f9e_107)
                                    value_110 = value_109
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_100, value_102, value_104, value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = value_112
                            local_t2p_l635_82f0ee5a18_113 = value_113
                            _roots.scopes[-1].append(local_t2p_l635_82f0ee5a18_113)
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
                            value_115 = local_t2p_l635_82f0ee5a18_113
                            local_t2p_l621_978a7447ec_3.value = value_115
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_116 = local_t2p_l635_82f0ee5a18_113
                        value_117 = value_116
                    value_118 = _roots.keep(value_117)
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
                value_119 = local_t2p_l623_9ee99d117b_8
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                with _roots.heap.scope_context:
                    try:
                        value_121 = local_t2p_l619_1075a75d17_1.get()
                        local_t2p_l636_6650c94c34_121 = value_121
                        _roots.scopes[-1].append(local_t2p_l636_6650c94c34_121)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_123 = local_t2p_l636_6650c94c34_121
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = "bail"
                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_125,))
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_124, value_127)
                        _stmt_stack[-1].append(value_128)
                        local_t2p_l637_47b830c661_128 = value_128
                        _roots.scopes[-1].append(local_t2p_l637_47b830c661_128)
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
                        value_130 = local_t2p_l636_6650c94c34_121
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l637_47b830c661_128
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_131, value_133)
                        _stmt_stack[-1].append(value_134)
                        local_t2p_l638_6444e06f1d_134 = value_134
                        _roots.scopes[-1].append(local_t2p_l638_6444e06f1d_134)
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
                    value_136 = local_t2p_l638_6444e06f1d_134
                    value_137 = _Cell(value_136)
                    _stmt_stack[-1].append(value_137)
                    value_138 = local_t2p_l636_6650c94c34_121
                    value_139 = _Cell(value_138)
                    _stmt_stack[-1].append(value_139)
                    value_140 = local_t2p_l637_47b830c661_128
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_142 = local_t2p_l619_1075a75d17_1.get()
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell("ctx")
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_143, value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = "internal/listener"
                            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_147,))
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = local_t2p_l620_e3a4465859_2.get()
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = local_t2p_l621_978a7447ec_3.get()
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = local_t2p_l622_45ac3b43a3_4.get()
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = _roots.keep(_Vector([value_146, value_149, value_151, value_153, value_155], 5))
                            local_t2p_l639_d53044111a_156 = _roots.bind(_Cell(value_156))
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
                        value_158 = _roots.keep(local_t2p_l639_d53044111a_156)
                        value_159 = value_158
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_137, value_139, value_141, value_160)
                    _stmt_stack[-1].append(value_161)
                    value_162 = value_161
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_120, value_163)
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
                value_165 = local_t2p_l623_9ee99d117b_8
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_168)
                if value_169:
                    _stmt_stack.append([])
                    try:
                        value_170 = local_t2p_l623_9ee99d117b_8
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                        _stmt_stack[-1].append(value_172)
                        _roots.operands[0].append(value_172)
                        return value_172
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
                    pass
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
                value_173 = local_t2p_l624_a8286437f2_12
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = local_t2p_l620_e3a4465859_2.get()
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_176)
                value_178 = value_177
                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_178,))
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = "string"
                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_181,))
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_180, value_183)
                value_185 = value_184
                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_185,))
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_187)
                if value_188:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_190 = _Cell("JSON")
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell(True)
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_190, value_191)
                            _stmt_stack[-1].append(value_192)
                            local_t2p_l640_85f8367caa_192 = value_192
                            _roots.scopes[-1].append(local_t2p_l640_85f8367caa_192)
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
                            value_194 = local_t2p_l640_85f8367caa_192
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = "stringify"
                            value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_196,))
                            _stmt_stack[-1].append(value_197)
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_195, value_198)
                            _stmt_stack[-1].append(value_199)
                            local_t2p_l641_85da2fe7a1_199 = value_199
                            _roots.scopes[-1].append(local_t2p_l641_85da2fe7a1_199)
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
                            value_201 = local_t2p_l640_85f8367caa_192
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = local_t2p_l641_85da2fe7a1_199
                            value_204 = _Cell(value_203)
                            _stmt_stack[-1].append(value_204)
                            value_205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_202, value_204)
                            _stmt_stack[-1].append(value_205)
                            local_t2p_l642_998f1173c8_205 = value_205
                            _roots.scopes[-1].append(local_t2p_l642_998f1173c8_205)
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
                        value_207 = local_t2p_l642_998f1173c8_205
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = local_t2p_l640_85f8367caa_192
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = local_t2p_l641_85da2fe7a1_199
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        with _roots.heap.scope_context:
                            try:
                                value_213 = local_t2p_l620_e3a4465859_2.get()
                                value_214 = _Cell(value_213)
                                value_215 = _Vector([value_214], 1)
                                local_t2p_l643_9b82357b6d_215 = _roots.bind(_Cell(value_215))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_217 = _roots.keep(local_t2p_l643_9b82357b6d_215)
                            value_218 = value_217
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_208, value_210, value_212, value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = value_220
                    value_222 = _Cell(value_221)
                    _stmt_stack[-1].append(value_222)
                    value_223 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_222)
                    value_189 = value_223
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_224 = local_t2p_l620_e3a4465859_2.get()
                            local_t2p_l644_1fb6468999_224 = value_224
                            _roots.scopes[-1].append(local_t2p_l644_1fb6468999_224)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_226 = local_t2p_l644_1fb6468999_224
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = "toString"
                            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_228,))
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_227, value_230)
                            _stmt_stack[-1].append(value_231)
                            local_t2p_l645_e74e9d1d11_231 = value_231
                            _roots.scopes[-1].append(local_t2p_l645_e74e9d1d11_231)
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
                            value_233 = local_t2p_l644_1fb6468999_224
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = local_t2p_l645_e74e9d1d11_231
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_234, value_236)
                            _stmt_stack[-1].append(value_237)
                            local_t2p_l646_9f9576e58c_237 = value_237
                            _roots.scopes[-1].append(local_t2p_l646_9f9576e58c_237)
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
                        value_239 = local_t2p_l646_9f9576e58c_237
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = local_t2p_l644_1fb6468999_224
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = local_t2p_l645_e74e9d1d11_231
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        with _roots.heap.scope_context:
                            try:
                                value_245 = _Vector([], 0)
                                local_t2p_l647_f7fab69391_245 = _roots.bind(_Cell(value_245))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_247 = _roots.keep(local_t2p_l647_f7fab69391_245)
                            value_248 = value_247
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_240, value_242, value_244, value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = value_250
                    value_252 = _Cell(value_251)
                    _stmt_stack[-1].append(value_252)
                    value_253 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_252)
                    value_189 = value_253
                value_254 = value_189 + ")"
                value_255 = "ctx.on(" + value_254
                value_256 = value_255
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_256,))
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_174, value_258)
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
                        value_260 = local_t2p_l619_1075a75d17_1.get()
                        local_t2p_l648_ad779565a6_260 = value_260
                        _roots.scopes[-1].append(local_t2p_l648_ad779565a6_260)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_262 = local_t2p_l648_ad779565a6_260
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = "register"
                        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_264,))
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_263, value_266)
                        _stmt_stack[-1].append(value_267)
                        local_t2p_l649_05842a0753_267 = value_267
                        _roots.scopes[-1].append(local_t2p_l649_05842a0753_267)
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
                        value_269 = local_t2p_l648_ad779565a6_260
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = local_t2p_l649_05842a0753_267
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_270, value_272)
                        _stmt_stack[-1].append(value_273)
                        local_t2p_l650_18d74559bc_273 = value_273
                        _roots.scopes[-1].append(local_t2p_l650_18d74559bc_273)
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
                    value_275 = local_t2p_l650_18d74559bc_273
                    value_276 = _Cell(value_275)
                    _stmt_stack[-1].append(value_276)
                    value_277 = local_t2p_l648_ad779565a6_260
                    value_278 = _Cell(value_277)
                    _stmt_stack[-1].append(value_278)
                    value_279 = local_t2p_l649_05842a0753_267
                    value_280 = _Cell(value_279)
                    _stmt_stack[-1].append(value_280)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_281 = local_t2p_l624_a8286437f2_12
                            value_282 = _Cell(value_281)
                            _stmt_stack[-1].append(value_282)
                            value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = _Cell(value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = local_t2p_l620_e3a4465859_2.get()
                            _stmt_stack[-1].append(value_285)
                            value_286 = _Cell(value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = local_t2p_l621_978a7447ec_3.get()
                            _stmt_stack[-1].append(value_287)
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = local_t2p_l622_45ac3b43a3_4.get()
                            _stmt_stack[-1].append(value_289)
                            value_290 = _Cell(value_289)
                            _stmt_stack[-1].append(value_290)
                            value_291 = _roots.keep(_Vector([value_284, value_286, value_288, value_290], 4))
                            local_t2p_l651_34cfb1359f_291 = _roots.bind(_Cell(value_291))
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
                        value_293 = _roots.keep(local_t2p_l651_34cfb1359f_291)
                        value_294 = value_293
                    value_295 = _Cell(value_294)
                    _stmt_stack[-1].append(value_295)
                    value_296 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_276, value_278, value_280, value_295)
                    _stmt_stack[-1].append(value_296)
                    value_297 = value_296
                _roots.operands[0].append(value_297)
                return value_297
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
                value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_298)
                return value_298
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_763_cc83b04864 = False
def fn_vendor_cordis_src_events_ts_t2p_call_763_cc83b04864(state, local_t2p_l717_52e2ccf3b4_0, local_t2p_l718_7619bdef54_1, local_t2p_l719_923b901014_2, local_t2p_l720_5eb1284116_3, local_t2p_l721_7cc20d5e03_4, local_t2p_l722_eadf510c11_5, local_t2p_l723_b1605f31d7_6):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_763_cc83b04864"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_763_cc83b04864, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_763_cc83b04864:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_763_cc83b04864 = True
    with state._heap.frame(state, (local_t2p_l717_52e2ccf3b4_0, local_t2p_l718_7619bdef54_1, local_t2p_l719_923b901014_2, local_t2p_l720_5eb1284116_3, local_t2p_l721_7cc20d5e03_4, local_t2p_l722_eadf510c11_5, local_t2p_l723_b1605f31d7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l717_52e2ccf3b4_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l718_7619bdef54_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l719_923b901014_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l723_b1605f31d7_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l720_5eb1284116_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l721_7cc20d5e03_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_fn_7632__260e75ab5b(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_7397__81f1bbdb18 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_7397__81f1bbdb18(state, local_t2p_l724_f6c3da6884_0, local_t2p_l725_4c74794d5e_1, local_t2p_l726_e7c44aaf9c_2, local_t2p_l727_e2574c6b2b_3, local_t2p_l728_caa1846780_4, local_t2p_l729_b24802e782_5, local_t2p_l730_a369769739_6):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_7397__81f1bbdb18"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7397__81f1bbdb18, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ae8ac099c20e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7397__81f1bbdb18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7397__81f1bbdb18 = True
    with state._heap.frame(state, (local_t2p_l724_f6c3da6884_0, local_t2p_l725_4c74794d5e_1, local_t2p_l726_e7c44aaf9c_2, local_t2p_l727_e2574c6b2b_3, local_t2p_l728_caa1846780_4, local_t2p_l729_b24802e782_5, local_t2p_l730_a369769739_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("removed")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l731_e461b371ea_10 = value_10
                _roots.scopes[-1].append(local_t2p_l731_e461b371ea_10)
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
                value_12 = _Cell("dispose")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l732_e28acc78b3_14 = value_14
                _roots.scopes[-1].append(local_t2p_l732_e28acc78b3_14)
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
                value_16 = local_t2p_l731_e461b371ea_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = False
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_20)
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
                value_22 = local_t2p_l732_e28acc78b3_14
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l726_e7c44aaf9c_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l733_6213e045f8_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l733_6213e045f8_26)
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
                        value_28 = local_t2p_l733_6213e045f8_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l727_e2574c6b2b_3.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_29, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l734_5594816b35_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l734_5594816b35_34)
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
                        value_36 = local_t2p_l733_6213e045f8_26
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l734_5594816b35_34
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_37, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l735_f2e3b34d93_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l735_f2e3b34d93_40)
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
                    value_42 = local_t2p_l735_f2e3b34d93_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l733_6213e045f8_26
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l734_5594816b35_34
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_48 = _Cell("")
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(2.0)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell("")
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(True)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(True)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l724_f6c3da6884_0.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l725_4c74794d5e_1.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l731_e461b371ea_10
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            def value_59(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_call_747_b0e337260d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_60 = capture0.get()
                                    value_61 = _Cell(value_60)
                                    value_62 = capture1.get()
                                    value_63 = _storage._copy_1aae260824799b(value_62, True)
                                    value_64 = _Cell(value_63)
                                    value_65 = capture2.get()
                                    value_66 = _Cell(value_65)
                                    return value_59(value_61, value_64, value_66)
                                return _Function(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_call_747_b0e337260d, invoke, clone, state._function_code(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_call_747_b0e337260d), (state, capture0, capture1, capture2,))
                            value_67 = _roots.keep(value_59(value_54, value_56, value_58))
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_48, value_49, value_50, value_51, value_52, value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _roots.keep(_Vector([value_70], 1))
                            local_t2p_l736_ceda6febf0_71 = _roots.bind(_Cell(value_71))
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
                        value_73 = _roots.keep(local_t2p_l736_ceda6febf0_71)
                        value_74 = value_73
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_43, value_45, value_47, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_78)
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
                value_80 = _Cell("")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(0.0)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(False)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(True)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l724_f6c3da6884_0.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l731_e461b371ea_10
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l732_e28acc78b3_14
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                def value_91(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn_vendor_cordis_src_events_ts_t2p_call_763_cc83b04864(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_92 = capture0.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture1.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture2.get()
                        value_97 = _Cell(value_96)
                        return value_91(value_93, value_95, value_97)
                    return _Function(fn_vendor_cordis_src_events_ts_t2p_call_763_cc83b04864, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_call_763_cc83b04864), (state, capture0, capture1, capture2,))
                value_98 = _roots.keep(value_91(value_86, value_88, value_90))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_80, value_81, value_82, value_83, value_84, value_99)
                _stmt_stack[-1].append(value_100)
                _roots.operands[0].append(value_100)
                return value_100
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
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_101)
                return value_101
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_construc_b8db363a4a = False
def fn_vendor_cordis_src_events_ts_t2p_construc_b8db363a4a(state, local_t2p_l854_15d1a88b43_0, local_t2p_l855_9448e4b991_1, local_t2p_l856_5b0935ece8_2, local_t2p_l857_d26d744a14_3):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_construc_b8db363a4a"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_construc_b8db363a4a, unit_6c6a998cfa17, unit_8bbb157562b1
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_construc_b8db363a4a:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_e as unit_6c6a998cfa17
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cordis_src_events_ts_t2p_construc_b8db363a4a = True
    with state._heap.frame(state, (local_t2p_l854_15d1a88b43_0, local_t2p_l855_9448e4b991_1, local_t2p_l856_5b0935ece8_2, local_t2p_l857_d26d744a14_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l854_15d1a88b43_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l855_9448e4b991_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l856_5b0935ece8_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l857_d26d744a14_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_ctor_684_f8172b3d21(state, value_6, value_8, value_13, value_15)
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
