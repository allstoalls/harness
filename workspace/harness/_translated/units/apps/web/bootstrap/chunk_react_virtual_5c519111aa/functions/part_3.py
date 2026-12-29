# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_module_evalu_778c3dab4a = False
def fn_chunk_react_virtual_mjs_t2p_module_evalu_778c3dab4a(state) -> None:
    "Generated function: fn_chunk_react_virtual_mjs_t2p_module_evalu_778c3dab4a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_module_evalu_778c3dab4a, unit_5f1acd6a945c, unit_fa6768f26563, unit_ff6c52e2c129
    if not _linked_fn_chunk_react_virtual_mjs_t2p_module_evalu_778c3dab4a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap import chunk_react_virtual_5c519111aa as unit_ff6c52e2c129
        _linked_fn_chunk_react_virtual_mjs_t2p_module_evalu_778c3dab4a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669.get()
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
                value_4 = state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669.get()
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
                value_7 = state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669.get()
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1121____f549f87007 = False
def fn_chunk_react_virtual_mjs_t2p_fn_1121____f549f87007(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4, local_t2p_l73_0c46b7f83c_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1121____f549f87007"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1121____f549f87007, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1121____f549f87007:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1121____f549f87007 = True
    with state._heap.frame(state, (local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4, local_t2p_l73_0c46b7f83c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l68_7c1e8a52bd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l73_0c46b7f83c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l72_8a8b358134_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_14, value_16)
                value_18 = not (value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_1360____7932048aa1 = False
def fn_chunk_react_virtual_mjs_t2p_call_1360____7932048aa1(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3, local_t2p_l126_a538c967b7_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1360____7932048aa1"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1360____7932048aa1, unit_7ec2e00a4d29, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1360____7932048aa1:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1360____7932048aa1 = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3, local_t2p_l126_a538c967b7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l126_a538c967b7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l123_b768544202_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l124_90f030d837_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l126_a538c967b7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_fn_1360____d405c80fcc(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b = False
def fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b(state, local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, local_t2p_l363_609a962c3d_2, local_t2p_l364_986e6144f4_3, local_t2p_l365_dc11485d25_4, local_t2p_l366_a68c10f84e_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b, unit_4029e073410b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b = True
    with state._heap.frame(state, (local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, local_t2p_l363_609a962c3d_2, local_t2p_l364_986e6144f4_3, local_t2p_l365_dc11485d25_4, local_t2p_l366_a68c10f84e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l361_5f6d7b4964_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l362_879b73cb89_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l366_a68c10f84e_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l363_609a962c3d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l364_986e6144f4_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l366_a68c10f84e_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f = False
def fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f(state, local_t2p_l629_84820646ce_0, local_t2p_l630_3cf3c6f06c_1, local_t2p_l631_a651988f89_2, local_t2p_l632_8be0073996_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f, unit_8e3a9c397fa9, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f = True
    with state._heap.frame(state, (local_t2p_l629_84820646ce_0, local_t2p_l630_3cf3c6f06c_1, local_t2p_l631_a651988f89_2, local_t2p_l632_8be0073996_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l632_8be0073996_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l629_84820646ce_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l630_3cf3c6f06c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l632_8be0073996_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l632_8be0073996_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01 = False
def fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01(state, local_t2p_l884_c044311f5f_0, local_t2p_l885_4a798794b6_1, local_t2p_l886_1e2d09f06c_2, local_t2p_l887_cde8f3ad78_3, local_t2p_l888_2e85d73c00_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01, unit_010ddc700f9b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01 = True
    with state._heap.frame(state, (local_t2p_l884_c044311f5f_0, local_t2p_l885_4a798794b6_1, local_t2p_l886_1e2d09f06c_2, local_t2p_l887_cde8f3ad78_3, local_t2p_l888_2e85d73c00_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l884_c044311f5f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l888_2e85d73c00_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l885_4a798794b6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l886_1e2d09f06c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l888_2e85d73c00_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l888_2e85d73c00_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510 = False
def fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510(state, local_t2p_l930_8fc8a77fd2_0, local_t2p_l931_ee078de018_1, local_t2p_l932_91bedf4b7a_2, local_t2p_l933_33669da8e1_3, local_t2p_l934_aad8be63d6_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510, unit_c5fed1039dd5, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510 = True
    with state._heap.frame(state, (local_t2p_l930_8fc8a77fd2_0, local_t2p_l931_ee078de018_1, local_t2p_l932_91bedf4b7a_2, local_t2p_l933_33669da8e1_3, local_t2p_l934_aad8be63d6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l930_8fc8a77fd2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l934_aad8be63d6_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l931_ee078de018_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l932_91bedf4b7a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l934_aad8be63d6_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l934_aad8be63d6_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_fn_3444____158f234dc4(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_4138____05cdb4fd9f = False
def fn_chunk_react_virtual_mjs_t2p_fn_4138____05cdb4fd9f(state, local_t2p_l935_a115a2bb49_0, local_t2p_l936_06c9f58fca_1, local_t2p_l937_05a72c8605_2, local_t2p_l938_4acf75f896_3, local_t2p_l939_cbe7f05893_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_4138____05cdb4fd9f"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_4138____05cdb4fd9f, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_4138____05cdb4fd9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_4138____05cdb4fd9f = True
    with state._heap.frame(state, (local_t2p_l935_a115a2bb49_0, local_t2p_l936_06c9f58fca_1, local_t2p_l937_05a72c8605_2, local_t2p_l938_4acf75f896_3, local_t2p_l939_cbe7f05893_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l935_a115a2bb49_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l936_06c9f58fca_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = False
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _roots.keep(_Vector([value_13, value_16], 2))
                        local_t2p_l940_d44095e315_17 = _roots.bind(_Cell(value_17))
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
                    value_19 = _roots.keep(local_t2p_l940_d44095e315_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("cb")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_7, value_9, value_21, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_4232____f62780b050 = False
def fn_chunk_react_virtual_mjs_t2p_call_4232____f62780b050(state, local_t2p_l961_2d46d8b4ae_0, local_t2p_l962_0bd80b9ec5_1, local_t2p_l963_56f6105e34_2, local_t2p_l964_7a71a6f838_3, local_t2p_l965_1be1a4cd78_4, local_t2p_l966_8e3c83d514_5, local_t2p_l967_d5ebaad8cd_6, local_t2p_l968_65a52202e9_7, local_t2p_l969_1e297a988f_8, local_t2p_l970_28eefd140d_9):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_4232____f62780b050"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_4232____f62780b050, unit_4e31027b0653
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_4232____f62780b050:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        _linked_fn_chunk_react_virtual_mjs_t2p_call_4232____f62780b050 = True
    with state._heap.frame(state, (local_t2p_l961_2d46d8b4ae_0, local_t2p_l962_0bd80b9ec5_1, local_t2p_l963_56f6105e34_2, local_t2p_l964_7a71a6f838_3, local_t2p_l965_1be1a4cd78_4, local_t2p_l966_8e3c83d514_5, local_t2p_l967_d5ebaad8cd_6, local_t2p_l968_65a52202e9_7, local_t2p_l969_1e297a988f_8, local_t2p_l970_28eefd140d_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l961_2d46d8b4ae_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l962_0bd80b9ec5_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l963_56f6105e34_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l964_7a71a6f838_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l965_1be1a4cd78_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l966_8e3c83d514_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l970_28eefd140d_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l967_d5ebaad8cd_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l968_65a52202e9_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_4232____2a75566bc3(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893 = False
def fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893(state, local_t2p_l1048_766e164b27_0, local_t2p_l1049_1a0bc7ea77_1, local_t2p_l1050_c6e972a369_2, local_t2p_l1051_c275c7fbfe_3, local_t2p_l1052_78b45c0cec_4, local_t2p_l1053_2918442e62_5, local_t2p_l1054_6d22659b4b_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893, unit_7ec2e00a4d29, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893 = True
    with state._heap.frame(state, (local_t2p_l1048_766e164b27_0, local_t2p_l1049_1a0bc7ea77_1, local_t2p_l1050_c6e972a369_2, local_t2p_l1051_c275c7fbfe_3, local_t2p_l1052_78b45c0cec_4, local_t2p_l1053_2918442e62_5, local_t2p_l1054_6d22659b4b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1048_766e164b27_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1049_1a0bc7ea77_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1050_c6e972a369_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1054_6d22659b4b_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1051_c275c7fbfe_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1052_78b45c0cec_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1054_6d22659b4b_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1054_6d22659b4b_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1054_6d22659b4b_6.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(2.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_fn_3829____3f2a3c592e(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29, value_34)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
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

_linked_fn_chunk_react_virtual_mjs_t2p_method_28211_a201a6a764 = False
def fn_chunk_react_virtual_mjs_t2p_method_28211_a201a6a764(state, local_t2p_l1177_430b8f22ad_0, local_t2p_l1178_c094519707_1, local_t2p_l1179_e093c216ba_2, local_t2p_l1180_69ee3a64e9_3, local_t2p_l1181_a60fc97425_4, local_t2p_l1182_251035fd7c_5, local_t2p_l1183_8fe28f77ba_6, local_t2p_l1184_b10d0301a2_7, local_t2p_l1185_7b73861719_8, local_t2p_l1186_950a6d2e5f_9, local_t2p_l1187_2a81d63ded_10, local_t2p_l1188_6e0034f751_11, local_t2p_l1189_3bb59b895a_12, local_t2p_l1190_7168b3a1f4_13, local_t2p_l1191_f17017950f_14):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_method_28211_a201a6a764"
    global _linked_fn_chunk_react_virtual_mjs_t2p_method_28211_a201a6a764, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_method_28211_a201a6a764:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_method_28211_a201a6a764 = True
    with state._heap.frame(state, (local_t2p_l1177_430b8f22ad_0, local_t2p_l1178_c094519707_1, local_t2p_l1179_e093c216ba_2, local_t2p_l1180_69ee3a64e9_3, local_t2p_l1181_a60fc97425_4, local_t2p_l1182_251035fd7c_5, local_t2p_l1183_8fe28f77ba_6, local_t2p_l1184_b10d0301a2_7, local_t2p_l1185_7b73861719_8, local_t2p_l1186_950a6d2e5f_9, local_t2p_l1187_2a81d63ded_10, local_t2p_l1188_6e0034f751_11, local_t2p_l1189_3bb59b895a_12, local_t2p_l1190_7168b3a1f4_13, local_t2p_l1191_f17017950f_14,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1190_7168b3a1f4_13.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = 0.0
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_17, value_20)
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                if value_25:
                    try:
                        value_26 = False
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                        _roots.operands[0].append(value_27)
                        return value_27
                    finally:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l1182_251035fd7c_5.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        with _roots.heap.scope_context:
                            try:
                                value_34 = _Vector([], 0)
                                local_t2p_l1192_c7aab0fa79_34 = _roots.bind(_Cell(value_34))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = _roots.keep(local_t2p_l1192_c7aab0fa79_34)
                            value_37 = value_36
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("isIOSWebKit")
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_31, value_33, value_38, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l1193_dbd913d0dd_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l1193_dbd913d0dd_41)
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
                    value_43 = local_t2p_l1193_dbd913d0dd_41
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                    if value_45:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l1189_3bb59b895a_12.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell("isScrolling")
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                                _stmt_stack[-1].append(value_50)
                                local_t2p_l1194_eb8a6869ea_50 = _roots.bind(_Cell(value_50))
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
                                while True:
                                    try:
                                        value_52 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_52:
                                        break
                                    try:
                                        def value_53():
                                            with _roots.heap.statement_context:
                                                value_54 = local_t2p_l1194_eb8a6869ea_50.get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _Cell(value_54)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                                                value_57 = not (value_56)
                                                if value_57:
                                                    with _roots.heap.statement_context:
                                                        value_58 = local_t2p_l1189_3bb59b895a_12.get()
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _Cell("_iosTouching")
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        local_t2p_l1194_eb8a6869ea_50.value = value_61
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            with _roots.heap.statement_context:
                                                value_62 = local_t2p_l1194_eb8a6869ea_50.get()
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = _Cell(value_62)
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_63)
                                                value_65 = not (value_64)
                                                if value_65:
                                                    with _roots.heap.statement_context:
                                                        value_66 = local_t2p_l1189_3bb59b895a_12.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell("_iosJustTouchEnded")
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        local_t2p_l1194_eb8a6869ea_50.value = value_69
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_53()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        pass
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                            value_70 = local_t2p_l1194_eb8a6869ea_50.get()
                            _stmt_stack[-1].append(value_70)
                            value_71 = value_70
                        value_46 = value_71
                    else:
                        value_72 = local_t2p_l1193_dbd913d0dd_41
                        value_46 = value_72
                    value_73 = _roots.keep(value_46)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                if value_75:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_76 = local_t2p_l1189_3bb59b895a_12.get()
                                local_t2p_l1195_3eea0226e0_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l1195_3eea0226e0_76)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_78 = "_iosDeferredAdjustment"
                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                                local_t2p_l1196_a0afc2fcaa_79 = value_79
                                _roots.scopes[-1].append(local_t2p_l1196_a0afc2fcaa_79)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l1195_3eea0226e0_76
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l1196_a0afc2fcaa_79
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_82, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    local_t2p_l1197_7d28133d04_85 = value_85
                                    _roots.scopes[-1].append(local_t2p_l1197_7d28133d04_85)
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
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_87 = local_t2p_l1197_7d28133d04_85
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = local_t2p_l1190_7168b3a1f4_13.get()
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_88, value_90)
                                        _stmt_stack[-1].append(value_91)
                                        local_t2p_l1198_5d4ea10ee2_91 = value_91
                                        _roots.scopes[-1].append(local_t2p_l1198_5d4ea10ee2_91)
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
                                        value_93 = local_t2p_l1195_3eea0226e0_76
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = local_t2p_l1196_a0afc2fcaa_79
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = local_t2p_l1198_5d4ea10ee2_91
                                        value_98 = _Cell(value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = _Cell(True)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_94, value_96, value_98, value_99)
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
                                    value_101 = local_t2p_l1198_5d4ea10ee2_91
                                    value_102 = value_101
                                value_103 = _roots.keep(value_102)
                            value_104 = _roots.keep(value_103)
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
                        value_105 = False
                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
                        _roots.operands[0].append(value_106)
                        return value_106
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_107 = local_t2p_l1189_3bb59b895a_12.get()
                                local_t2p_l1199_490996e109_107 = value_107
                                _roots.scopes[-1].append(local_t2p_l1199_490996e109_107)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l1199_490996e109_107
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = "_scrollToOffset"
                                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_110, value_113)
                                _stmt_stack[-1].append(value_114)
                                local_t2p_l1200_450631a926_114 = value_114
                                _roots.scopes[-1].append(local_t2p_l1200_450631a926_114)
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
                                value_116 = local_t2p_l1199_490996e109_107
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = local_t2p_l1200_450631a926_114
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_117, value_119)
                                _stmt_stack[-1].append(value_120)
                                local_t2p_l1201_bfcf2f5176_120 = value_120
                                _roots.scopes[-1].append(local_t2p_l1201_bfcf2f5176_120)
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
                            value_122 = local_t2p_l1201_bfcf2f5176_120
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l1199_490996e109_107
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l1200_450631a926_114
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_128 = local_t2p_l1189_3bb59b895a_12.get()
                                            local_t2p_l1202_1dbed34ea7_128 = value_128
                                            _roots.scopes[-1].append(local_t2p_l1202_1dbed34ea7_128)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_130 = local_t2p_l1202_1dbed34ea7_128
                                            value_131 = _Cell(value_130)
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = "getScrollOffset"
                                            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = _Cell(value_133)
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_131, value_134)
                                            _stmt_stack[-1].append(value_135)
                                            local_t2p_l1203_39f90e2dc3_135 = value_135
                                            _roots.scopes[-1].append(local_t2p_l1203_39f90e2dc3_135)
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
                                            value_137 = local_t2p_l1202_1dbed34ea7_128
                                            value_138 = _Cell(value_137)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = local_t2p_l1203_39f90e2dc3_135
                                            value_140 = _Cell(value_139)
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_138, value_140)
                                            _stmt_stack[-1].append(value_141)
                                            local_t2p_l1204_5d71d4aaad_141 = value_141
                                            _roots.scopes[-1].append(local_t2p_l1204_5d71d4aaad_141)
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
                                        value_143 = local_t2p_l1204_5d71d4aaad_141
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = local_t2p_l1202_1dbed34ea7_128
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = local_t2p_l1203_39f90e2dc3_135
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        def value_149():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_150 = _Vector([], 0)
                                                    local_t2p_l1205_51ff5ca962_150 = _roots.bind(_Cell(value_150))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_152 = _roots.keep(local_t2p_l1205_51ff5ca962_150)
                                                value_153 = value_152
                                            return value_153
                                        value_154 = _roots.keep(value_149())
                                        value_155 = _Cell(value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_144, value_146, value_148, value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = value_156
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_159 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_159)
                                            local_t2p_l1206_497353d60a_159 = value_159
                                            _roots.scopes[-1].append(local_t2p_l1206_497353d60a_159)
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
                                            value_161 = local_t2p_l1206_497353d60a_159
                                            value_162 = _Cell(value_161)
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = _Cell("adjustments")
                                            _stmt_stack[-1].append(value_163)
                                            def value_164():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_165 = local_t2p_l1189_3bb59b895a_12.get()
                                                        local_t2p_l1207_58134b0d4f_165 = value_165
                                                        _roots.scopes[-1].append(local_t2p_l1207_58134b0d4f_165)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_167 = "scrollAdjustments"
                                                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                                                        local_t2p_l1208_bb5100fe78_168 = value_168
                                                        _roots.scopes[-1].append(local_t2p_l1208_bb5100fe78_168)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_170 = local_t2p_l1207_58134b0d4f_165
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = local_t2p_l1208_bb5100fe78_168
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_171, value_173)
                                                            _stmt_stack[-1].append(value_174)
                                                            local_t2p_l1209_2e2e786e38_174 = value_174
                                                            _roots.scopes[-1].append(local_t2p_l1209_2e2e786e38_174)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_176 = local_t2p_l1209_2e2e786e38_174
                                                                value_177 = _Cell(value_176)
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = local_t2p_l1190_7168b3a1f4_13.get()
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = _Cell(value_178)
                                                                _stmt_stack[-1].append(value_179)
                                                                value_180 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_177, value_179)
                                                                _stmt_stack[-1].append(value_180)
                                                                local_t2p_l1210_f2562269ef_180 = value_180
                                                                _roots.scopes[-1].append(local_t2p_l1210_f2562269ef_180)
                                                            with _roots.heap.statement_context:
                                                                value_182 = local_t2p_l1207_58134b0d4f_165
                                                                value_183 = _Cell(value_182)
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = local_t2p_l1208_bb5100fe78_168
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = local_t2p_l1210_f2562269ef_180
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = _Cell(True)
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_183, value_185, value_187, value_188)
                                                            value_190 = local_t2p_l1210_f2562269ef_180
                                                            value_191 = value_190
                                                        value_192 = _roots.keep(value_191)
                                                    value_193 = _roots.keep(value_192)
                                                return value_193
                                            value_194 = _roots.keep(value_164())
                                            value_195 = _Cell(value_194)
                                            _stmt_stack[-1].append(value_195)
                                            value_196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_162, value_163, value_195)
                                        _stmt_stack.append([])
                                        try:
                                            value_197 = local_t2p_l1206_497353d60a_159
                                            value_198 = _Cell(value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = _Cell("behavior")
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = local_t2p_l1191_f17017950f_14.get()
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = _Cell(value_200)
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_198, value_199, value_201)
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
                                        value_203 = local_t2p_l1206_497353d60a_159
                                        value_204 = value_203
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _roots.keep(_Vector([value_158, value_205], 2))
                                    local_t2p_l1211_2004cbb1f3_206 = _roots.bind(_Cell(value_206))
                                value_208 = _roots.keep(local_t2p_l1211_2004cbb1f3_206)
                                value_209 = value_208
                            value_210 = _Cell(value_209)
                            _stmt_stack[-1].append(value_210)
                            value_211 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_123, value_125, value_127, value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = value_211
                    with _roots.heap.statement_context:
                        value_213 = local_t2p_l1189_3bb59b895a_12.get()
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell("scrollOffset")
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_214, value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_217, value_219)
                        value_221 = not (value_220)
                        value_222 = value_221
                        value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_222,))
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_224)
                        if value_225:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_226 = local_t2p_l1189_3bb59b895a_12.get()
                                        local_t2p_l1212_1a9f128058_226 = _roots.bind(_Cell(value_226))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_228 = "scrollOffset"
                                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                                        local_t2p_l1213_2ffbcadcdd_229 = _roots.bind(_Cell(value_229))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_231 = local_t2p_l1212_1a9f128058_226.get()
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = _Cell(value_231)
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = local_t2p_l1213_2ffbcadcdd_229.get()
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = _Cell(value_233)
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_232, value_234)
                                            _stmt_stack[-1].append(value_235)
                                            local_t2p_l1214_d0c12f42cc_235 = _roots.bind(_Cell(value_235))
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
                                        def value_237():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_238 = local_t2p_l1214_d0c12f42cc_235.get()
                                                    _stmt_stack[-1].append(value_238)
                                                    value_239 = _Cell(value_238)
                                                    _stmt_stack[-1].append(value_239)
                                                    value_240 = local_t2p_l1189_3bb59b895a_12.get()
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = _Cell(value_240)
                                                    _stmt_stack[-1].append(value_241)
                                                    value_242 = _Cell("scrollAdjustments")
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_241, value_242)
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_239, value_244)
                                                    _stmt_stack[-1].append(value_245)
                                                    local_t2p_l1215_3a5ab4ce02_245 = value_245
                                                    _roots.scopes[-1].append(local_t2p_l1215_3a5ab4ce02_245)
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
                                                    value_247 = local_t2p_l1212_1a9f128058_226.get()
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = _Cell(value_247)
                                                    _stmt_stack[-1].append(value_248)
                                                    value_249 = local_t2p_l1213_2ffbcadcdd_229.get()
                                                    _stmt_stack[-1].append(value_249)
                                                    value_250 = _Cell(value_249)
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = local_t2p_l1215_3a5ab4ce02_245
                                                    value_252 = _Cell(value_251)
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = _Cell(True)
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_248, value_250, value_252, value_253)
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
                                                value_255 = local_t2p_l1215_3a5ab4ce02_245
                                                value_256 = value_255
                                            return value_256
                                        value_257 = _roots.keep(value_237())
                                        value_258 = value_257
                                    value_259 = _roots.keep(value_258)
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
                                value_260 = local_t2p_l1189_3bb59b895a_12.get()
                                _stmt_stack[-1].append(value_260)
                                value_261 = _Cell(value_260)
                                _stmt_stack[-1].append(value_261)
                                value_262 = _Cell("scrollOffset")
                                _stmt_stack[-1].append(value_262)
                                value_263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_261, value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = _Cell(value_263)
                                _stmt_stack[-1].append(value_264)
                                value_265 = 0.0
                                value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_265,))
                                _stmt_stack[-1].append(value_266)
                                value_267 = _Cell(value_266)
                                _stmt_stack[-1].append(value_267)
                                value_268 = _Cell("Lt")
                                _stmt_stack[-1].append(value_268)
                                value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_264, value_267, value_268)
                                value_270 = value_269
                                value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_270,))
                                _stmt_stack[-1].append(value_271)
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_272)
                                if value_273:
                                    with _roots.heap.statement_context:
                                        def value_274():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_275 = local_t2p_l1189_3bb59b895a_12.get()
                                                    local_t2p_l1216_857f50a0c3_275 = value_275
                                                    _roots.scopes[-1].append(local_t2p_l1216_857f50a0c3_275)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_277 = "scrollOffset"
                                                    value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
                                                    local_t2p_l1217_1b81d688bf_278 = value_278
                                                    _roots.scopes[-1].append(local_t2p_l1217_1b81d688bf_278)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_280 = 0.0
                                                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_280,))
                                                        local_t2p_l1218_4fbac1cb27_281 = value_281
                                                        _roots.scopes[-1].append(local_t2p_l1218_4fbac1cb27_281)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_283 = local_t2p_l1216_857f50a0c3_275
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = local_t2p_l1217_1b81d688bf_278
                                                        value_286 = _Cell(value_285)
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = local_t2p_l1218_4fbac1cb27_281
                                                        value_288 = _Cell(value_287)
                                                        _stmt_stack[-1].append(value_288)
                                                        value_289 = _Cell(True)
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_284, value_286, value_288, value_289)
                                                    value_291 = local_t2p_l1218_4fbac1cb27_281
                                                    value_292 = value_291
                                                value_293 = _roots.keep(value_292)
                                            return value_293
                                        value_294 = _roots.keep(value_274())
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_295 = local_t2p_l1189_3bb59b895a_12.get()
                                        local_t2p_l1219_c8cb06d6da_295 = value_295
                                        _roots.scopes[-1].append(local_t2p_l1219_c8cb06d6da_295)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_297 = "scrollAdjustments"
                                        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_297,))
                                        local_t2p_l1220_2a7be5cfb2_298 = value_298
                                        _roots.scopes[-1].append(local_t2p_l1220_2a7be5cfb2_298)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_300 = 0.0
                                            value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_300,))
                                            local_t2p_l1221_e72ebc42ad_301 = value_301
                                            _roots.scopes[-1].append(local_t2p_l1221_e72ebc42ad_301)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_303 = local_t2p_l1219_c8cb06d6da_295
                                            value_304 = _Cell(value_303)
                                            _stmt_stack[-1].append(value_304)
                                            value_305 = local_t2p_l1220_2a7be5cfb2_298
                                            value_306 = _Cell(value_305)
                                            _stmt_stack[-1].append(value_306)
                                            value_307 = local_t2p_l1221_e72ebc42ad_301
                                            value_308 = _Cell(value_307)
                                            _stmt_stack[-1].append(value_308)
                                            value_309 = _Cell(True)
                                            _stmt_stack[-1].append(value_309)
                                            value_310 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_304, value_306, value_308, value_309)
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
                                        value_311 = local_t2p_l1221_e72ebc42ad_301
                                        value_312 = value_311
                                    value_313 = _roots.keep(value_312)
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
                    try:
                        value_314 = True
                        value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_314,))
                        _roots.operands[0].append(value_315)
                        return value_315
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            try:
                value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_316)
                return value_316
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_7042____41f930d761 = False
def fn_chunk_react_virtual_mjs_t2p_call_7042____41f930d761(state, local_t2p_l1483_6c868bb847_0, local_t2p_l1484_3f2dd37de8_1, local_t2p_l1485_573a8904c7_2, local_t2p_l1486_be99b795f5_3, local_t2p_l1487_b1015d86fd_4, local_t2p_l1488_22110936e9_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_7042____41f930d761"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_7042____41f930d761, unit_7ec2e00a4d29, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_7042____41f930d761:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_7042____41f930d761 = True
    with state._heap.frame(state, (local_t2p_l1483_6c868bb847_0, local_t2p_l1484_3f2dd37de8_1, local_t2p_l1485_573a8904c7_2, local_t2p_l1486_be99b795f5_3, local_t2p_l1487_b1015d86fd_4, local_t2p_l1488_22110936e9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1483_6c868bb847_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1484_3f2dd37de8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1488_22110936e9_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1485_573a8904c7_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1486_be99b795f5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1488_22110936e9_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_fn_7042____80647bd464(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_11800___c5fbaa6f49 = False
def fn_chunk_react_virtual_mjs_t2p_call_11800___c5fbaa6f49(state, local_t2p_l1945_c177fcdab3_0, local_t2p_l1946_3867da3718_1, local_t2p_l1947_7d23d56ec0_2, local_t2p_l1948_3a6e1f72a0_3, local_t2p_l1949_63bca7a4ee_4, local_t2p_l1950_d33c759ad1_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_11800___c5fbaa6f49"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_11800___c5fbaa6f49, unit_010ddc700f9b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_11800___c5fbaa6f49:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_11800___c5fbaa6f49 = True
    with state._heap.frame(state, (local_t2p_l1945_c177fcdab3_0, local_t2p_l1946_3867da3718_1, local_t2p_l1947_7d23d56ec0_2, local_t2p_l1948_3a6e1f72a0_3, local_t2p_l1949_63bca7a4ee_4, local_t2p_l1950_d33c759ad1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1945_c177fcdab3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1946_3867da3718_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1950_d33c759ad1_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1947_7d23d56ec0_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1948_3a6e1f72a0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1950_d33c759ad1_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_15621____67effeeb5a = False
def fn_chunk_react_virtual_mjs_t2p_fn_15621____67effeeb5a(state, local_t2p_l2364_b0aa43fb22_0, local_t2p_l2365_28709fb8c6_1, local_t2p_l2366_fa80a698da_2, local_t2p_l2367_4ccd34bbf2_3, local_t2p_l2368_391cf6e2d5_4, local_t2p_l2369_25b630f2fa_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_15621____67effeeb5a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_15621____67effeeb5a, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_15621____67effeeb5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_15621____67effeeb5a = True
    with state._heap.frame(state, (local_t2p_l2364_b0aa43fb22_0, local_t2p_l2365_28709fb8c6_1, local_t2p_l2366_fa80a698da_2, local_t2p_l2367_4ccd34bbf2_3, local_t2p_l2368_391cf6e2d5_4, local_t2p_l2369_25b630f2fa_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2369_25b630f2fa_5.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = 0.0
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("Ge")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_8, value_11, value_12)
                        value_14 = value_13
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l2370_461196f39a_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l2370_461196f39a_15)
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
                    value_17 = local_t2p_l2370_461196f39a_15
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l2369_25b630f2fa_5.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l2365_28709fb8c6_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("options")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("count")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("Lt")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_22, value_30, value_31)
                        value_33 = value_32
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_20 = value_34
                    else:
                        value_35 = local_t2p_l2370_461196f39a_15
                        value_20 = value_35
                    value_36 = _roots.keep(value_20)
                _roots.operands[0].append(value_36)
                return value_36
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10 = False
def fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10(state, local_t2p_l2371_133c64f571_0, local_t2p_l2372_3a7d05a3f5_1, local_t2p_l2373_178bcb7a1e_2, local_t2p_l2374_81b193bfd9_3, local_t2p_l2375_4d6e20cb2e_4, local_t2p_l2376_82adad8ebe_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10 = True
    with state._heap.frame(state, (local_t2p_l2371_133c64f571_0, local_t2p_l2372_3a7d05a3f5_1, local_t2p_l2373_178bcb7a1e_2, local_t2p_l2374_81b193bfd9_3, local_t2p_l2375_4d6e20cb2e_4, local_t2p_l2376_82adad8ebe_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2371_133c64f571_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2372_3a7d05a3f5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2376_82adad8ebe_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2373_178bcb7a1e_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2374_81b193bfd9_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2376_82adad8ebe_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_chunk_react_virtual_mjs_t2p_fn_15621____67effeeb5a(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95 = False
def fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95(state, local_t2p_l2652_4b7793be90_0, local_t2p_l2653_ba879553c1_1, local_t2p_l2654_20bcddf4ad_2, local_t2p_l2655_b827e3bef0_3, local_t2p_l2656_ad7650555a_4, local_t2p_l2657_81f0b54e1b_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95, unit_408a44ecdc23
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        _linked_fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95 = True
    with state._heap.frame(state, (local_t2p_l2652_4b7793be90_0, local_t2p_l2653_ba879553c1_1, local_t2p_l2654_20bcddf4ad_2, local_t2p_l2655_b827e3bef0_3, local_t2p_l2656_ad7650555a_4, local_t2p_l2657_81f0b54e1b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2652_4b7793be90_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2653_ba879553c1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2657_81f0b54e1b_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2654_20bcddf4ad_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2655_b827e3bef0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_fn_18921____9ea9c9adf6(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_19926____b7b550d0e9 = False
def fn_chunk_react_virtual_mjs_t2p_fn_19926____b7b550d0e9(state, local_t2p_l2774_9c6f0d3278_0, local_t2p_l2775_f58ca8aef3_1, local_t2p_l2776_5b73c7619d_2, local_t2p_l2777_fe9804094c_3, local_t2p_l2778_f72c3ae2ed_4, local_t2p_l2779_f1688a00a4_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_19926____b7b550d0e9"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_19926____b7b550d0e9, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_19926____b7b550d0e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_19926____b7b550d0e9 = True
    with state._heap.frame(state, (local_t2p_l2774_9c6f0d3278_0, local_t2p_l2775_f58ca8aef3_1, local_t2p_l2776_5b73c7619d_2, local_t2p_l2777_fe9804094c_3, local_t2p_l2778_f72c3ae2ed_4, local_t2p_l2779_f1688a00a4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("attributeName")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2780_f94fce7664_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2780_f94fce7664_9)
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
                value_11 = _Cell("indexStr")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2781_9e59dacc4d_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2781_9e59dacc4d_13)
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
                value_15 = local_t2p_l2780_f94fce7664_9
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2775_f58ca8aef3_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("options")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("indexAttribute")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_24)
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
                value_26 = local_t2p_l2781_9e59dacc4d_13
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    try:
                        value_28 = local_t2p_l2779_f1688a00a4_5.get()
                        local_t2p_l2782_f8b153b9a7_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l2782_f8b153b9a7_28)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l2782_f8b153b9a7_28
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = "getAttribute"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_31, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l2783_ca3cacd1eb_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l2783_ca3cacd1eb_35)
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
                        value_37 = local_t2p_l2782_f8b153b9a7_28
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l2783_ca3cacd1eb_35
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_38, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l2784_ded9404392_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l2784_ded9404392_41)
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
                    value_43 = local_t2p_l2784_ded9404392_41
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l2782_f8b153b9a7_28
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l2783_ca3cacd1eb_35
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l2780_f94fce7664_9
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _roots.keep(_Vector([value_52], 1))
                            local_t2p_l2785_fac439e9ff_53 = _roots.bind(_Cell(value_53))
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
                        value_55 = _roots.keep(local_t2p_l2785_fac439e9ff_53)
                        value_56 = value_55
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_44, value_46, value_48, value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_60)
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
                value_62 = local_t2p_l2781_9e59dacc4d_13
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                value_67 = not (value_66)
                value_68 = value_67
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = _Cell("console")
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(True)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_72, value_73)
                                _stmt_stack[-1].append(value_74)
                                local_t2p_l2786_55dffeaa26_74 = value_74
                                _roots.scopes[-1].append(local_t2p_l2786_55dffeaa26_74)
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
                                value_76 = local_t2p_l2786_55dffeaa26_74
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = "warn"
                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_77, value_80)
                                _stmt_stack[-1].append(value_81)
                                local_t2p_l2787_f079a6e465_81 = value_81
                                _roots.scopes[-1].append(local_t2p_l2787_f079a6e465_81)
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
                                value_83 = local_t2p_l2786_55dffeaa26_74
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = local_t2p_l2787_f079a6e465_81
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_84, value_86)
                                _stmt_stack[-1].append(value_87)
                                local_t2p_l2788_78c6117885_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l2788_78c6117885_87)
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
                            value_89 = local_t2p_l2788_78c6117885_87
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l2786_55dffeaa26_74
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l2787_f079a6e465_81
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_95 = "Missing attribute name '"
                                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l2780_f94fce7664_9
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = "={index}' on measured element."
                                    value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_103, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_97, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _roots.keep(_Vector([value_110], 1))
                                    local_t2p_l2789_79f1c14a75_111 = _roots.bind(_Cell(value_111))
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
                                value_113 = _roots.keep(local_t2p_l2789_79f1c14a75_111)
                                value_114 = value_113
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_90, value_92, value_94, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = value_116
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
                        value_118 = 1.0
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_118,))
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_120)
                        _stmt_stack[-1].append(value_121)
                        _roots.operands[0].append(value_121)
                        return value_121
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
                value_122 = _Cell("parseInt")
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(True)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_122, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_128 = local_t2p_l2781_9e59dacc4d_13
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = 10.0
                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_132,))
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _roots.keep(_Vector([value_131, value_134], 2))
                        local_t2p_l2790_2097b847f2_135 = _roots.bind(_Cell(value_135))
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
                    value_137 = _roots.keep(local_t2p_l2790_2097b847f2_135)
                    value_138 = value_137
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell("parseInt")
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(True)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_125, value_127, value_139, value_140, value_141)
                _stmt_stack[-1].append(value_142)
                _roots.operands[0].append(value_142)
                return value_142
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
                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_143)
                return value_143
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_23578___d56416f988 = False
def fn_chunk_react_virtual_mjs_t2p_call_23578___d56416f988(state, local_t2p_l3099_6e934119fd_0, local_t2p_l3100_8d32b6bfb6_1, local_t2p_l3101_d0e9644744_2, local_t2p_l3102_e6b468c85a_3, local_t2p_l3103_a6426f0e42_4, local_t2p_l3104_9f7f2b62e2_5, local_t2p_l3105_6e629efb99_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_23578___d56416f988"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_23578___d56416f988, unit_9e9201baafa1, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_23578___d56416f988:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_23578___d56416f988 = True
    with state._heap.frame(state, (local_t2p_l3099_6e934119fd_0, local_t2p_l3100_8d32b6bfb6_1, local_t2p_l3101_d0e9644744_2, local_t2p_l3102_e6b468c85a_3, local_t2p_l3103_a6426f0e42_4, local_t2p_l3104_9f7f2b62e2_5, local_t2p_l3105_6e629efb99_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3099_6e934119fd_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3100_8d32b6bfb6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3101_d0e9644744_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3105_6e629efb99_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3102_e6b468c85a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3103_a6426f0e42_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3105_6e629efb99_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_23578____d34662718d(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_24809____99cc43c203 = False
def fn_chunk_react_virtual_mjs_t2p_fn_24809____99cc43c203(state, local_t2p_l3256_7af833cd4c_0, local_t2p_l3257_9ebeba6641_1, local_t2p_l3258_b260416300_2, local_t2p_l3259_144c9f9242_3, local_t2p_l3260_453502d88b_4, local_t2p_l3261_f34926ec41_5, local_t2p_l3262_f0e64142cb_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_24809____99cc43c203"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_24809____99cc43c203, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_24809____99cc43c203:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_24809____99cc43c203 = True
    with state._heap.frame(state, (local_t2p_l3256_7af833cd4c_0, local_t2p_l3257_9ebeba6641_1, local_t2p_l3258_b260416300_2, local_t2p_l3259_144c9f9242_3, local_t2p_l3260_453502d88b_4, local_t2p_l3261_f34926ec41_5, local_t2p_l3262_f0e64142cb_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l3262_f0e64142cb_6.get()
                        local_t2p_l3263_280108fc7f_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l3263_280108fc7f_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l3263_280108fc7f_8
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
                    if value_12:
                        value_14 = "auto"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_13 = value_15
                    else:
                        value_16 = local_t2p_l3263_280108fc7f_8
                        value_13 = value_16
                    value_17 = _roots.keep(value_13)
                local_t2p_l3264_8a226ad5bb_17 = _roots.bind(_Cell(value_17))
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
                value_19 = _Cell("size")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l3265_9f7e57829d_21 = value_21
                _roots.scopes[-1].append(local_t2p_l3265_9f7e57829d_21)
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
                value_23 = _Cell("scrollOffset")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l3266_a268427019_25 = _roots.bind(_Cell(value_25))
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
                value_27 = _Cell("item")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l3267_09875f257f_29 = value_29
                _roots.scopes[-1].append(local_t2p_l3267_09875f257f_29)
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
                value_31 = _Cell("toOffset")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l3268_acd627d0bb_33 = value_33
                _roots.scopes[-1].append(local_t2p_l3268_acd627d0bb_33)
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
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_35 = _Cell("Math")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(True)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l3269_da3862c4f4_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l3269_da3862c4f4_37)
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
                                    value_39 = local_t2p_l3269_da3862c4f4_37
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = "max"
                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_40, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l3270_edac18ac07_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l3270_edac18ac07_44)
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
                                    value_46 = local_t2p_l3269_da3862c4f4_37
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l3270_edac18ac07_44
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_47, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    local_t2p_l3271_64631f0be1_50 = value_50
                                    _roots.scopes[-1].append(local_t2p_l3271_64631f0be1_50)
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
                                value_52 = local_t2p_l3271_64631f0be1_50
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l3269_da3862c4f4_37
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l3270_edac18ac07_44
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_58 = 0.0
                                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        def value_61():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_62 = _Cell("Math")
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _Cell(True)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_62, value_63)
                                                    _stmt_stack[-1].append(value_64)
                                                    local_t2p_l3272_6e70aa32de_64 = value_64
                                                    _roots.scopes[-1].append(local_t2p_l3272_6e70aa32de_64)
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
                                                    value_66 = local_t2p_l3272_6e70aa32de_64
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = "min"
                                                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = _Cell(value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_67, value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    local_t2p_l3273_93467d3db2_71 = value_71
                                                    _roots.scopes[-1].append(local_t2p_l3273_93467d3db2_71)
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
                                                    value_73 = local_t2p_l3272_6e70aa32de_64
                                                    value_74 = _Cell(value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = local_t2p_l3273_93467d3db2_71
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_74, value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    local_t2p_l3274_746213927d_77 = value_77
                                                    _roots.scopes[-1].append(local_t2p_l3274_746213927d_77)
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
                                                value_79 = local_t2p_l3274_746213927d_77
                                                value_80 = _Cell(value_79)
                                                _stmt_stack[-1].append(value_80)
                                                value_81 = local_t2p_l3272_6e70aa32de_64
                                                value_82 = _Cell(value_81)
                                                _stmt_stack[-1].append(value_82)
                                                value_83 = local_t2p_l3273_93467d3db2_71
                                                value_84 = _Cell(value_83)
                                                _stmt_stack[-1].append(value_84)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_85 = local_t2p_l3261_f34926ec41_5.get()
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = _Cell(value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = local_t2p_l3257_9ebeba6641_1.get()
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = _Cell("options")
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _Cell("count")
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = _Cell(value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = 1.0
                                                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_95,))
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_94, value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = _Cell(value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = _roots.keep(_Vector([value_86, value_99], 2))
                                                        local_t2p_l3275_c15127d773_100 = _roots.bind(_Cell(value_100))
                                                    value_102 = _roots.keep(local_t2p_l3275_c15127d773_100)
                                                    value_103 = value_102
                                                value_104 = _Cell(value_103)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_80, value_82, value_84, value_104)
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = value_105
                                            return value_106
                                        value_107 = _roots.keep(value_61())
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _roots.keep(_Vector([value_60, value_108], 2))
                                        local_t2p_l3276_4568ea5a5a_109 = _roots.bind(_Cell(value_109))
                                    value_111 = _roots.keep(local_t2p_l3276_4568ea5a5a_109)
                                    value_112 = value_111
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_53, value_55, value_57, value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = value_114
                            local_t2p_l3277_bf08cdcc57_115 = value_115
                            _roots.scopes[-1].append(local_t2p_l3277_bf08cdcc57_115)
                        try:
                            value_117 = local_t2p_l3277_bf08cdcc57_115
                            local_t2p_l3261_f34926ec41_5.value = value_117
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_118 = local_t2p_l3277_bf08cdcc57_115
                        value_119 = value_118
                    value_120 = _roots.keep(value_119)
            _stmt_stack.append([])
            try:
                value_121 = local_t2p_l3265_9f7e57829d_21
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                with _roots.heap.scope_context:
                    try:
                        value_123 = local_t2p_l3257_9ebeba6641_1.get()
                        local_t2p_l3278_16953aae1f_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l3278_16953aae1f_123)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l3278_16953aae1f_123
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = "getSize"
                        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_126, value_129)
                        _stmt_stack[-1].append(value_130)
                        local_t2p_l3279_c11c739f4f_130 = value_130
                        _roots.scopes[-1].append(local_t2p_l3279_c11c739f4f_130)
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
                        value_132 = local_t2p_l3278_16953aae1f_123
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l3279_c11c739f4f_130
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_133, value_135)
                        _stmt_stack[-1].append(value_136)
                        local_t2p_l3280_fcac4ce013_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l3280_fcac4ce013_136)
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
                    value_138 = local_t2p_l3280_fcac4ce013_136
                    value_139 = _Cell(value_138)
                    _stmt_stack[-1].append(value_139)
                    value_140 = local_t2p_l3278_16953aae1f_123
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = local_t2p_l3279_c11c739f4f_130
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    with _roots.heap.scope_context:
                        try:
                            value_144 = _Vector([], 0)
                            local_t2p_l3281_6ef702e8f3_144 = _roots.bind(_Cell(value_144))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_146 = _roots.keep(local_t2p_l3281_6ef702e8f3_144)
                        value_147 = value_146
                    value_148 = _Cell(value_147)
                    _stmt_stack[-1].append(value_148)
                    value_149 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_139, value_141, value_143, value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = value_149
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_122, value_151)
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
                value_153 = local_t2p_l3266_a268427019_25.get()
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                with _roots.heap.scope_context:
                    try:
                        value_155 = local_t2p_l3257_9ebeba6641_1.get()
                        local_t2p_l3282_35d285cc9b_155 = value_155
                        _roots.scopes[-1].append(local_t2p_l3282_35d285cc9b_155)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_157 = local_t2p_l3282_35d285cc9b_155
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = "getScrollOffset"
                        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_158, value_161)
                        _stmt_stack[-1].append(value_162)
                        local_t2p_l3283_e4e2975c1a_162 = value_162
                        _roots.scopes[-1].append(local_t2p_l3283_e4e2975c1a_162)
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
                        value_164 = local_t2p_l3282_35d285cc9b_155
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l3283_e4e2975c1a_162
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_165, value_167)
                        _stmt_stack[-1].append(value_168)
                        local_t2p_l3284_e369f983cb_168 = value_168
                        _roots.scopes[-1].append(local_t2p_l3284_e369f983cb_168)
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
                    value_170 = local_t2p_l3284_e369f983cb_168
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = local_t2p_l3282_35d285cc9b_155
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = local_t2p_l3283_e4e2975c1a_162
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    with _roots.heap.scope_context:
                        try:
                            value_176 = _Vector([], 0)
                            local_t2p_l3285_c56f8236ee_176 = _roots.bind(_Cell(value_176))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_178 = _roots.keep(local_t2p_l3285_c56f8236ee_176)
                        value_179 = value_178
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_171, value_173, value_175, value_180)
                    _stmt_stack[-1].append(value_181)
                    value_182 = value_181
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_183)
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
                value_185 = local_t2p_l3267_09875f257f_29
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = local_t2p_l3257_9ebeba6641_1.get()
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell("measurementsCache")
                _stmt_stack[-1].append(value_189)
                value_190 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_188, value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = local_t2p_l3261_f34926ec41_5.get()
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_191, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_186, value_195)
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
                value_197 = local_t2p_l3267_09875f257f_29
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_200)
                value_202 = not (value_201)
                value_203 = value_202
                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_205)
                if value_206:
                    try:
                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_207)
                        return value_207
                    finally:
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
            with _roots.heap.statement_context:
                value_208 = local_t2p_l3264_8a226ad5bb_17.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = "auto"
                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_209, value_212)
                value_214 = value_213
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_214,))
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_216)
                if value_217:
                    with _roots.heap.statement_context:
                        value_218 = local_t2p_l3267_09875f257f_29
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell("end")
                        _stmt_stack[-1].append(value_222)
                        value_223 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_221, value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = local_t2p_l3266_a268427019_25.get()
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = local_t2p_l3265_9f7e57829d_21
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_228, value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = local_t2p_l3257_9ebeba6641_1.get()
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell("options")
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_236, value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell("scrollPaddingEnd")
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_239, value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_234, value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell("Ge")
                        _stmt_stack[-1].append(value_245)
                        value_246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_224, value_244, value_245)
                        value_247 = value_246
                        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_249)
                        if value_250:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_251 = "end"
                                            value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
                                            local_t2p_l3286_ba44afa505_252 = value_252
                                            _roots.scopes[-1].append(local_t2p_l3286_ba44afa505_252)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_254 = local_t2p_l3286_ba44afa505_252
                                            local_t2p_l3264_8a226ad5bb_17.value = value_254
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_255 = local_t2p_l3286_ba44afa505_252
                                        value_256 = value_255
                                    value_257 = _roots.keep(value_256)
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
                            with _roots.heap.statement_context:
                                value_258 = local_t2p_l3267_09875f257f_29
                                value_259 = _Cell(value_258)
                                _stmt_stack[-1].append(value_259)
                                value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259)
                                _stmt_stack[-1].append(value_260)
                                value_261 = _Cell(value_260)
                                _stmt_stack[-1].append(value_261)
                                value_262 = _Cell("start")
                                _stmt_stack[-1].append(value_262)
                                value_263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_261, value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = _Cell(value_263)
                                _stmt_stack[-1].append(value_264)
                                value_265 = local_t2p_l3266_a268427019_25.get()
                                _stmt_stack[-1].append(value_265)
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_266)
                                _stmt_stack[-1].append(value_267)
                                value_268 = _Cell(value_267)
                                _stmt_stack[-1].append(value_268)
                                value_269 = local_t2p_l3257_9ebeba6641_1.get()
                                _stmt_stack[-1].append(value_269)
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = _Cell("options")
                                _stmt_stack[-1].append(value_271)
                                value_272 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_270, value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = _Cell(value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = _Cell("scrollPaddingStart")
                                _stmt_stack[-1].append(value_274)
                                value_275 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_273, value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = _Cell(value_275)
                                _stmt_stack[-1].append(value_276)
                                value_277 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_268, value_276)
                                _stmt_stack[-1].append(value_277)
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = _Cell("Le")
                                _stmt_stack[-1].append(value_279)
                                value_280 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_264, value_278, value_279)
                                value_281 = value_280
                                value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_281,))
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_283)
                                if value_284:
                                    with _roots.heap.statement_context:
                                        def value_285():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_286 = "start"
                                                        value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                                                        local_t2p_l3287_9701f60321_287 = value_287
                                                        _roots.scopes[-1].append(local_t2p_l3287_9701f60321_287)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_289 = local_t2p_l3287_9701f60321_287
                                                        local_t2p_l3264_8a226ad5bb_17.value = value_289
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_290 = local_t2p_l3287_9701f60321_287
                                                    value_291 = value_290
                                                value_292 = _roots.keep(value_291)
                                            return value_292
                                        value_293 = _roots.keep(value_285())
                                else:
                                    _stmt_stack.append([])
                                    try:
                                        def value_294():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_295 = local_t2p_l3266_a268427019_25.get()
                                                    _stmt_stack[-1].append(value_295)
                                                    value_296 = _Cell(value_295)
                                                    _stmt_stack[-1].append(value_296)
                                                    value_297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_296)
                                                    _stmt_stack[-1].append(value_297)
                                                    value_298 = _Cell(value_297)
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = local_t2p_l3264_8a226ad5bb_17.get()
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = _Cell(value_299)
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = _roots.keep(_Vector([value_298, value_300], 2))
                                                    local_t2p_l3288_8952e1f7b5_301 = _roots.bind(_Cell(value_301))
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
                                                value_303 = _roots.keep(local_t2p_l3288_8952e1f7b5_301)
                                                value_304 = value_303
                                            return value_304
                                        value_305 = _roots.keep(value_294())
                                        value_306 = _Cell(value_305)
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_306)
                                        _stmt_stack[-1].append(value_307)
                                        _roots.operands[0].append(value_307)
                                        return value_307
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_308 = local_t2p_l3264_8a226ad5bb_17.get()
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = "end"
                        value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_310,))
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_309, value_312)
                        value_314 = value_313
                        value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_314,))
                        _stmt_stack[-1].append(value_315)
                        local_t2p_l3289_9e43a8427a_315 = value_315
                        _roots.scopes[-1].append(local_t2p_l3289_9e43a8427a_315)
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
                    value_317 = local_t2p_l3289_9e43a8427a_315
                    value_318 = _Cell(value_317)
                    _stmt_stack[-1].append(value_318)
                    value_319 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_318)
                    if value_319:
                        value_321 = local_t2p_l3261_f34926ec41_5.get()
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = local_t2p_l3257_9ebeba6641_1.get()
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell("options")
                        _stmt_stack[-1].append(value_325)
                        value_326 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_324, value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell("count")
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_327, value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = 1.0
                        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_331,))
                        _stmt_stack[-1].append(value_332)
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_330, value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        value_336 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_322, value_335)
                        value_337 = value_336
                        value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_337,))
                        _stmt_stack[-1].append(value_338)
                        value_320 = value_338
                    else:
                        value_339 = local_t2p_l3289_9e43a8427a_315
                        value_320 = value_339
                    value_340 = _roots.keep(value_320)
                value_341 = _Cell(value_340)
                _stmt_stack[-1].append(value_341)
                value_342 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_341)
                if value_342:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_343 = local_t2p_l3257_9ebeba6641_1.get()
                                        local_t2p_l3290_a0e75e4445_343 = value_343
                                        _roots.scopes[-1].append(local_t2p_l3290_a0e75e4445_343)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_345 = local_t2p_l3290_a0e75e4445_343
                                        value_346 = _Cell(value_345)
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = "getMaxScrollOffset"
                                        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = _Cell(value_348)
                                        _stmt_stack[-1].append(value_349)
                                        value_350 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_346, value_349)
                                        _stmt_stack[-1].append(value_350)
                                        local_t2p_l3291_be3d168630_350 = value_350
                                        _roots.scopes[-1].append(local_t2p_l3291_be3d168630_350)
                                    with _roots.heap.statement_context:
                                        value_352 = local_t2p_l3290_a0e75e4445_343
                                        value_353 = _Cell(value_352)
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = local_t2p_l3291_be3d168630_350
                                        value_355 = _Cell(value_354)
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_353, value_355)
                                        _stmt_stack[-1].append(value_356)
                                        local_t2p_l3292_0ac763669d_356 = value_356
                                        _roots.scopes[-1].append(local_t2p_l3292_0ac763669d_356)
                                    value_358 = local_t2p_l3292_0ac763669d_356
                                    value_359 = _Cell(value_358)
                                    _stmt_stack[-1].append(value_359)
                                    value_360 = local_t2p_l3290_a0e75e4445_343
                                    value_361 = _Cell(value_360)
                                    _stmt_stack[-1].append(value_361)
                                    value_362 = local_t2p_l3291_be3d168630_350
                                    value_363 = _Cell(value_362)
                                    _stmt_stack[-1].append(value_363)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_364 = _Vector([], 0)
                                            local_t2p_l3293_21507ef8c5_364 = _roots.bind(_Cell(value_364))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_366 = _roots.keep(local_t2p_l3293_21507ef8c5_364)
                                        value_367 = value_366
                                    value_368 = _Cell(value_367)
                                    _stmt_stack[-1].append(value_368)
                                    value_369 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_359, value_361, value_363, value_368)
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = value_369
                                value_371 = _Cell(value_370)
                                _stmt_stack[-1].append(value_371)
                                value_372 = local_t2p_l3264_8a226ad5bb_17.get()
                                _stmt_stack[-1].append(value_372)
                                value_373 = _Cell(value_372)
                                _stmt_stack[-1].append(value_373)
                                value_374 = _roots.keep(_Vector([value_371, value_373], 2))
                                local_t2p_l3294_5eb8c8f3f4_374 = _roots.bind(_Cell(value_374))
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
                            value_376 = _roots.keep(local_t2p_l3294_5eb8c8f3f4_374)
                            value_377 = value_376
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_378)
                        _stmt_stack[-1].append(value_379)
                        _roots.operands[0].append(value_379)
                        return value_379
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
                value_380 = local_t2p_l3268_acd627d0bb_33
                value_381 = _Cell(value_380)
                _stmt_stack[-1].append(value_381)
                value_382 = local_t2p_l3264_8a226ad5bb_17.get()
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell(value_382)
                _stmt_stack[-1].append(value_383)
                value_384 = "end"
                value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_384,))
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_383, value_386)
                value_388 = value_387
                value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_388,))
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_390)
                if value_391:
                    value_393 = local_t2p_l3267_09875f257f_29
                    value_394 = _Cell(value_393)
                    _stmt_stack[-1].append(value_394)
                    value_395 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_394)
                    _stmt_stack[-1].append(value_395)
                    value_396 = _Cell(value_395)
                    _stmt_stack[-1].append(value_396)
                    value_397 = _Cell("end")
                    _stmt_stack[-1].append(value_397)
                    value_398 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_396, value_397)
                    _stmt_stack[-1].append(value_398)
                    value_399 = _Cell(value_398)
                    _stmt_stack[-1].append(value_399)
                    value_400 = local_t2p_l3257_9ebeba6641_1.get()
                    _stmt_stack[-1].append(value_400)
                    value_401 = _Cell(value_400)
                    _stmt_stack[-1].append(value_401)
                    value_402 = _Cell("options")
                    _stmt_stack[-1].append(value_402)
                    value_403 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_401, value_402)
                    _stmt_stack[-1].append(value_403)
                    value_404 = _Cell(value_403)
                    _stmt_stack[-1].append(value_404)
                    value_405 = _Cell("scrollPaddingEnd")
                    _stmt_stack[-1].append(value_405)
                    value_406 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_404, value_405)
                    _stmt_stack[-1].append(value_406)
                    value_407 = _Cell(value_406)
                    _stmt_stack[-1].append(value_407)
                    value_408 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_399, value_407)
                    _stmt_stack[-1].append(value_408)
                    value_392 = value_408
                else:
                    value_409 = local_t2p_l3267_09875f257f_29
                    value_410 = _Cell(value_409)
                    _stmt_stack[-1].append(value_410)
                    value_411 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_410)
                    _stmt_stack[-1].append(value_411)
                    value_412 = _Cell(value_411)
                    _stmt_stack[-1].append(value_412)
                    value_413 = _Cell("start")
                    _stmt_stack[-1].append(value_413)
                    value_414 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_412, value_413)
                    _stmt_stack[-1].append(value_414)
                    value_415 = _Cell(value_414)
                    _stmt_stack[-1].append(value_415)
                    value_416 = local_t2p_l3257_9ebeba6641_1.get()
                    _stmt_stack[-1].append(value_416)
                    value_417 = _Cell(value_416)
                    _stmt_stack[-1].append(value_417)
                    value_418 = _Cell("options")
                    _stmt_stack[-1].append(value_418)
                    value_419 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_417, value_418)
                    _stmt_stack[-1].append(value_419)
                    value_420 = _Cell(value_419)
                    _stmt_stack[-1].append(value_420)
                    value_421 = _Cell("scrollPaddingStart")
                    _stmt_stack[-1].append(value_421)
                    value_422 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_420, value_421)
                    _stmt_stack[-1].append(value_422)
                    value_423 = _Cell(value_422)
                    _stmt_stack[-1].append(value_423)
                    value_424 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_415, value_423)
                    _stmt_stack[-1].append(value_424)
                    value_392 = value_424
                value_425 = _Cell(value_392)
                _stmt_stack[-1].append(value_425)
                value_426 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_381, value_425)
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
                        with _roots.heap.scope_context:
                            try:
                                value_427 = local_t2p_l3257_9ebeba6641_1.get()
                                local_t2p_l3295_3bf6f7cfa3_427 = value_427
                                _roots.scopes[-1].append(local_t2p_l3295_3bf6f7cfa3_427)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_429 = local_t2p_l3295_3bf6f7cfa3_427
                                value_430 = _Cell(value_429)
                                _stmt_stack[-1].append(value_430)
                                value_431 = "getOffsetForAlignment"
                                value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                                _stmt_stack[-1].append(value_432)
                                value_433 = _Cell(value_432)
                                _stmt_stack[-1].append(value_433)
                                value_434 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_430, value_433)
                                _stmt_stack[-1].append(value_434)
                                local_t2p_l3296_79c1228758_434 = value_434
                                _roots.scopes[-1].append(local_t2p_l3296_79c1228758_434)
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
                                value_436 = local_t2p_l3295_3bf6f7cfa3_427
                                value_437 = _Cell(value_436)
                                _stmt_stack[-1].append(value_437)
                                value_438 = local_t2p_l3296_79c1228758_434
                                value_439 = _Cell(value_438)
                                _stmt_stack[-1].append(value_439)
                                value_440 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_437, value_439)
                                _stmt_stack[-1].append(value_440)
                                local_t2p_l3297_4ae10a3053_440 = value_440
                                _roots.scopes[-1].append(local_t2p_l3297_4ae10a3053_440)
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
                            value_442 = local_t2p_l3297_4ae10a3053_440
                            value_443 = _Cell(value_442)
                            _stmt_stack[-1].append(value_443)
                            value_444 = local_t2p_l3295_3bf6f7cfa3_427
                            value_445 = _Cell(value_444)
                            _stmt_stack[-1].append(value_445)
                            value_446 = local_t2p_l3296_79c1228758_434
                            value_447 = _Cell(value_446)
                            _stmt_stack[-1].append(value_447)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_448 = local_t2p_l3268_acd627d0bb_33
                                    value_449 = _Cell(value_448)
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_449)
                                    _stmt_stack[-1].append(value_450)
                                    value_451 = _Cell(value_450)
                                    _stmt_stack[-1].append(value_451)
                                    value_452 = local_t2p_l3264_8a226ad5bb_17.get()
                                    _stmt_stack[-1].append(value_452)
                                    value_453 = _Cell(value_452)
                                    _stmt_stack[-1].append(value_453)
                                    value_454 = local_t2p_l3267_09875f257f_29
                                    value_455 = _Cell(value_454)
                                    _stmt_stack[-1].append(value_455)
                                    value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455)
                                    _stmt_stack[-1].append(value_456)
                                    value_457 = _Cell(value_456)
                                    _stmt_stack[-1].append(value_457)
                                    value_458 = _Cell("size")
                                    _stmt_stack[-1].append(value_458)
                                    value_459 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_457, value_458)
                                    _stmt_stack[-1].append(value_459)
                                    value_460 = _Cell(value_459)
                                    _stmt_stack[-1].append(value_460)
                                    value_461 = _roots.keep(_Vector([value_451, value_453, value_460], 3))
                                    local_t2p_l3298_24bdbc7fc2_461 = _roots.bind(_Cell(value_461))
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
                                value_463 = _roots.keep(local_t2p_l3298_24bdbc7fc2_461)
                                value_464 = value_463
                            value_465 = _Cell(value_464)
                            _stmt_stack[-1].append(value_465)
                            value_466 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_443, value_445, value_447, value_465)
                            _stmt_stack[-1].append(value_466)
                            value_467 = value_466
                        value_468 = _Cell(value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = local_t2p_l3264_8a226ad5bb_17.get()
                        _stmt_stack[-1].append(value_469)
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        value_471 = _roots.keep(_Vector([value_468, value_470], 2))
                        local_t2p_l3299_adbb96c145_471 = _roots.bind(_Cell(value_471))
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
                    value_473 = _roots.keep(local_t2p_l3299_adbb96c145_471)
                    value_474 = value_473
                value_475 = _Cell(value_474)
                _stmt_stack[-1].append(value_475)
                value_476 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_475)
                _stmt_stack[-1].append(value_476)
                _roots.operands[0].append(value_476)
                return value_476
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
                value_477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_477)
                return value_477
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da = False
def fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da(state, local_t2p_l3939_2bcc3ee631_0, local_t2p_l3940_4743ed4159_1, local_t2p_l3941_9c61daa0e8_2, local_t2p_l3942_a073ea74bb_3, local_t2p_l3943_9436ea6243_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da, unit_8e3a9c397fa9
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        _linked_fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da = True
    with state._heap.frame(state, (local_t2p_l3939_2bcc3ee631_0, local_t2p_l3940_4743ed4159_1, local_t2p_l3941_9c61daa0e8_2, local_t2p_l3942_a073ea74bb_3, local_t2p_l3943_9436ea6243_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3939_2bcc3ee631_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3943_9436ea6243_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3940_4743ed4159_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3941_9c61daa0e8_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f(state, value_7, value_9, value_11, value_13)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181 = False
def fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181(state, local_t2p_l3966_f57b819e72_0, local_t2p_l3967_1706607112_1, local_t2p_l3968_2f17905c87_2, local_t2p_l3969_46a3f15e86_3, local_t2p_l3970_61cc114561_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181 = True
    with state._heap.frame(state, (local_t2p_l3966_f57b819e72_0, local_t2p_l3967_1706607112_1, local_t2p_l3968_2f17905c87_2, local_t2p_l3969_46a3f15e86_3, local_t2p_l3970_61cc114561_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3966_f57b819e72_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3970_61cc114561_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3967_1706607112_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3968_2f17905c87_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_32038____ca3f183bef(state, value_7, value_9, value_11, value_13)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95 = False
def fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95(state, local_t2p_l4002_990dbf0348_0, local_t2p_l4003_dbf1d8ee0a_1, local_t2p_l4004_caf91903fd_2, local_t2p_l4005_6fb07e0453_3, local_t2p_l4006_57ce7a561d_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95, unit_e42c445a551a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95 = True
    with state._heap.frame(state, (local_t2p_l4002_990dbf0348_0, local_t2p_l4003_dbf1d8ee0a_1, local_t2p_l4004_caf91903fd_2, local_t2p_l4005_6fb07e0453_3, local_t2p_l4006_57ce7a561d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4002_990dbf0348_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4006_57ce7a561d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4003_dbf1d8ee0a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4004_caf91903fd_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd(state, value_7, value_9, value_11, value_13)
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
