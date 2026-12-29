# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_chunk_react_mjs_t2p_module_exports____798847215a(state):
    "Generated function: fn_chunk_react_mjs_t2p_module_exports____798847215a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l10_bfb1783f2d_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l10_bfb1783f2d_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_call_1717____ec2522da2d = False
def fn_chunk_react_mjs_t2p_call_1717____ec2522da2d(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, local_t2p_l52_4223434bf1_3, local_t2p_l53_5fc9cb59f5_4, local_t2p_l54_0591951947_5):
    "Generated function: fn_chunk_react_mjs_t2p_call_1717____ec2522da2d"
    global _linked_fn_chunk_react_mjs_t2p_call_1717____ec2522da2d, unit_448534836553, unit_4d89f1d7a209
    if not _linked_fn_chunk_react_mjs_t2p_call_1717____ec2522da2d:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_chunk_react_mjs_t2p_call_1717____ec2522da2d = True
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, local_t2p_l52_4223434bf1_3, local_t2p_l53_5fc9cb59f5_4, local_t2p_l54_0591951947_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l49_dfa465f779_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l50_a93244f920_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l54_0591951947_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l51_495981ac44_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l52_4223434bf1_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l53_5fc9cb59f5_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l54_0591951947_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l54_0591951947_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l54_0591951947_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_448534836553.fn_chunk_react_mjs_t2p_fn_1717____e529dd87d2(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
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

_linked_fn_chunk_react_mjs_t2p_call_3307____75fcbd2d0d = False
def fn_chunk_react_mjs_t2p_call_3307____75fcbd2d0d(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l164_eedf7b2887_3):
    "Generated function: fn_chunk_react_mjs_t2p_call_3307____75fcbd2d0d"
    global _linked_fn_chunk_react_mjs_t2p_call_3307____75fcbd2d0d, unit_4d89f1d7a209, unit_b52cec155b0d
    if not _linked_fn_chunk_react_mjs_t2p_call_3307____75fcbd2d0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_c as unit_b52cec155b0d
        _linked_fn_chunk_react_mjs_t2p_call_3307____75fcbd2d0d = True
    with state._heap.frame(state, (local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l164_eedf7b2887_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l164_eedf7b2887_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l161_56399994a4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l162_8080691cd2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l163_2b47db7f96_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l164_eedf7b2887_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_b52cec155b0d.fn_chunk_react_mjs_t2p_fn_3307____93f25f452f(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_chunk_react_mjs_t2p_call_5051____cec6be321a = False
def fn_chunk_react_mjs_t2p_call_5051____cec6be321a(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, local_t2p_l255_f3b5395029_3):
    "Generated function: fn_chunk_react_mjs_t2p_call_5051____cec6be321a"
    global _linked_fn_chunk_react_mjs_t2p_call_5051____cec6be321a, unit_448534836553, unit_4d89f1d7a209
    if not _linked_fn_chunk_react_mjs_t2p_call_5051____cec6be321a:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_chunk_react_mjs_t2p_call_5051____cec6be321a = True
    with state._heap.frame(state, (local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, local_t2p_l255_f3b5395029_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l255_f3b5395029_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l252_8ef0626be3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l253_976a7ba71d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l254_9eb1c5a67d_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l255_f3b5395029_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_448534836553.fn_chunk_react_mjs_t2p_fn_5051____8872687601(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_chunk_react_mjs_t2p_call_1667____89821c857d = False
def fn_chunk_react_mjs_t2p_call_1667____89821c857d(state, local_t2p_l603_659002e41b_0, local_t2p_l604_5c73495b6a_1, local_t2p_l605_f3210bc4db_2, local_t2p_l606_548bfca67e_3):
    "Generated function: fn_chunk_react_mjs_t2p_call_1667____89821c857d"
    global _linked_fn_chunk_react_mjs_t2p_call_1667____89821c857d, unit_c6ab4ad0ba78
    if not _linked_fn_chunk_react_mjs_t2p_call_1667____89821c857d:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        _linked_fn_chunk_react_mjs_t2p_call_1667____89821c857d = True
    with state._heap.frame(state, (local_t2p_l603_659002e41b_0, local_t2p_l604_5c73495b6a_1, local_t2p_l605_f3210bc4db_2, local_t2p_l606_548bfca67e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l606_548bfca67e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l603_659002e41b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l604_5c73495b6a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l605_f3210bc4db_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_fn_1667____412338af5d(state, value_6, value_8, value_10, value_12)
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

_linked_fn_chunk_react_mjs_t2p_fn_10910____054e65ba3e = False
def fn_chunk_react_mjs_t2p_fn_10910____054e65ba3e(state, local_t2p_l879_00509f165a_0, local_t2p_l880_52670afae0_1, local_t2p_l881_b4a7eb71be_2, local_t2p_l882_9d551eadc5_3, local_t2p_l883_04753322ef_4, local_t2p_l884_c044311f5f_5, local_t2p_l885_4a798794b6_6, local_t2p_l886_1e2d09f06c_7, local_t2p_l887_cde8f3ad78_8):
    "Generated function: fn_chunk_react_mjs_t2p_fn_10910____054e65ba3e"
    global _linked_fn_chunk_react_mjs_t2p_fn_10910____054e65ba3e, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6a74994bc62, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_10910____054e65ba3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_10910____054e65ba3e = True
    with state._heap.frame(state, (local_t2p_l879_00509f165a_0, local_t2p_l880_52670afae0_1, local_t2p_l881_b4a7eb71be_2, local_t2p_l882_9d551eadc5_3, local_t2p_l883_04753322ef_4, local_t2p_l884_c044311f5f_5, local_t2p_l885_4a798794b6_6, local_t2p_l886_1e2d09f06c_7, local_t2p_l887_cde8f3ad78_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("arguments")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l888_2e85d73c00_12 = _roots.bind(_Cell(value_12))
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
                value_14 = local_t2p_l888_2e85d73c00_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l881_b4a7eb71be_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l889_49782b2e23_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l889_49782b2e23_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_17, value_22, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_27)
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
                value_29 = _Cell("propName")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l890_81eec5714b_31 = _roots.bind(_Cell(value_31))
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
                value_33 = local_t2p_l890_81eec5714b_31.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_36)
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
                value_38 = _Cell("props")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l891_d1382abcb2_40 = _roots.bind(_Cell(value_40))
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
                value_42 = local_t2p_l891_d1382abcb2_40.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_45)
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
                value_47 = _Cell("key")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l892_9fa616feda_49 = _roots.bind(_Cell(value_49))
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
                value_51 = local_t2p_l892_9fa616feda_49.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_54)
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
                value_56 = _Cell("childrenLength")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l893_e4f1de5e53_58 = _roots.bind(_Cell(value_58))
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
                value_60 = local_t2p_l893_e4f1de5e53_58.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_63)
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
                value_65 = _Cell("childArray")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(True)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                local_t2p_l894_2801a66eb1_67 = _roots.bind(_Cell(value_67))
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
                value_69 = local_t2p_l894_2801a66eb1_67.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_72)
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
                value_74 = _Cell("i")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(True)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                local_t2p_l895_a5e669fba9_76 = _roots.bind(_Cell(value_76))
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
                value_78 = local_t2p_l895_a5e669fba9_76.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_81)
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
                value_83 = local_t2p_l891_d1382abcb2_40.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_85 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l896_cb333022e9_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l896_cb333022e9_85)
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
                    value_87 = local_t2p_l896_cb333022e9_85
                    value_88 = value_87
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_84, value_89)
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
                value_91 = local_t2p_l892_9fa616feda_49.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_92, value_94)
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
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l886_1e2d09f06c_7.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_116917____e1189bfbcc(state, value_97, value_99)
                value_101 = not (value_100)
                value_102 = value_101
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_104)
                if value_105:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_106():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_107 = 0.0
                                                            value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_107,))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = value_109
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = local_t2p_l886_1e2d09f06c_7.get()
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _Cell("key")
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_113, value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = _Cell(value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_111, value_116)
                                                    value_118 = not (value_117)
                                                    value_119 = value_118
                                                    value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_119,))
                                                    _stmt_stack[-1].append(value_120)
                                                    local_t2p_l897_3dd52b6d85_120 = value_120
                                                    _roots.scopes[-1].append(local_t2p_l897_3dd52b6d85_120)
                                                value_122 = local_t2p_l897_3dd52b6d85_120
                                                value_123 = _Cell(value_122)
                                                _stmt_stack[-1].append(value_123)
                                                value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_123)
                                                if value_124:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_126 = ""
                                                                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
                                                                _stmt_stack[-1].append(value_127)
                                                                value_128 = _Cell(value_127)
                                                                _stmt_stack[-1].append(value_128)
                                                                value_129 = local_t2p_l886_1e2d09f06c_7.get()
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = _Cell(value_129)
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = _Cell("key")
                                                                _stmt_stack[-1].append(value_131)
                                                                value_132 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_130, value_131)
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _Cell(value_132)
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_128, value_133)
                                                                _stmt_stack[-1].append(value_134)
                                                                local_t2p_l898_3a443874b5_134 = value_134
                                                                _roots.scopes[-1].append(local_t2p_l898_3a443874b5_134)
                                                            with _roots.heap.statement_context:
                                                                value_136 = local_t2p_l892_9fa616feda_49.get()
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = _Cell(value_136)
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = local_t2p_l898_3a443874b5_134
                                                                value_139 = _Cell(value_138)
                                                                _stmt_stack[-1].append(value_139)
                                                                value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_137, value_139)
                                                            value_141 = local_t2p_l898_3a443874b5_134
                                                            value_142 = value_141
                                                        value_143 = _roots.keep(value_142)
                                                    value_125 = value_143
                                                else:
                                                    value_144 = local_t2p_l897_3dd52b6d85_120
                                                    value_125 = value_144
                                                value_145 = _roots.keep(value_125)
                                            return value_145
                                        value_146 = _roots.keep(value_106())
                                    value_147 = local_t2p_l886_1e2d09f06c_7.get()
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = value_147
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInStart_310600____99544bdf2b(state, value_149)
                                _stmt_stack[-1].append(value_150)
                                local_t2p_l899_4fde799f57_150 = _roots.bind(_Cell(value_150))
                            with _roots.heap.statement_context:
                                while True:
                                    _stmt_stack.append([])
                                    try:
                                        value_152 = local_t2p_l899_4fde799f57_150.get()
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _Cell(value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsForInNext_314402____784dd14a36(state, value_153)
                                        value_155 = value_154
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
                                    if not value_155:
                                        break
                                    try:
                                        def value_156():
                                            _stmt_stack.append([])
                                            try:
                                                value_157 = local_t2p_l890_81eec5714b_31.get()
                                                _stmt_stack[-1].append(value_157)
                                                value_158 = _Cell(value_157)
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = local_t2p_l899_4fde799f57_150.get()
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = _Cell(value_159)
                                                _stmt_stack[-1].append(value_160)
                                                value_161 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForInValue_314978____16844fb493(state, value_160)
                                                _stmt_stack[-1].append(value_161)
                                                value_162 = _Cell(value_161)
                                                _stmt_stack[-1].append(value_162)
                                                value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_158, value_162)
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
                                                                value_164 = local_t2p_l879_00509f165a_0.get()
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = _Cell(value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                                                                _stmt_stack[-1].append(value_166)
                                                                local_t2p_l900_89fe1ccc52_166 = value_166
                                                                _roots.scopes[-1].append(local_t2p_l900_89fe1ccc52_166)
                                                            with _roots.heap.statement_context:
                                                                value_168 = local_t2p_l900_89fe1ccc52_166
                                                                value_169 = _Cell(value_168)
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = "call"
                                                                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                                                                _stmt_stack[-1].append(value_171)
                                                                value_172 = _Cell(value_171)
                                                                _stmt_stack[-1].append(value_172)
                                                                value_173 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_169, value_172)
                                                                _stmt_stack[-1].append(value_173)
                                                                local_t2p_l901_5009d65922_173 = value_173
                                                                _roots.scopes[-1].append(local_t2p_l901_5009d65922_173)
                                                            with _roots.heap.statement_context:
                                                                value_175 = local_t2p_l900_89fe1ccc52_166
                                                                value_176 = _Cell(value_175)
                                                                _stmt_stack[-1].append(value_176)
                                                                value_177 = local_t2p_l901_5009d65922_173
                                                                value_178 = _Cell(value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_176, value_178)
                                                                _stmt_stack[-1].append(value_179)
                                                                local_t2p_l902_a41dcfb6d4_179 = value_179
                                                                _roots.scopes[-1].append(local_t2p_l902_a41dcfb6d4_179)
                                                            value_181 = local_t2p_l902_a41dcfb6d4_179
                                                            value_182 = _Cell(value_181)
                                                            _stmt_stack[-1].append(value_182)
                                                            value_183 = local_t2p_l900_89fe1ccc52_166
                                                            value_184 = _Cell(value_183)
                                                            _stmt_stack[-1].append(value_184)
                                                            value_185 = local_t2p_l901_5009d65922_173
                                                            value_186 = _Cell(value_185)
                                                            _stmt_stack[-1].append(value_186)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_187 = local_t2p_l886_1e2d09f06c_7.get()
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = _Cell(value_187)
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = local_t2p_l890_81eec5714b_31.get()
                                                                    _stmt_stack[-1].append(value_189)
                                                                    value_190 = _Cell(value_189)
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                    value_192 = _Cell(value_191)
                                                                    _stmt_stack[-1].append(value_192)
                                                                    value_193 = _roots.keep(_Vector([value_188, value_192], 2))
                                                                    local_t2p_l903_d57d2019b6_193 = _roots.bind(_Cell(value_193))
                                                                value_195 = _roots.keep(local_t2p_l903_d57d2019b6_193)
                                                                value_196 = value_195
                                                            value_197 = _Cell(value_196)
                                                            _stmt_stack[-1].append(value_197)
                                                            value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_182, value_184, value_186, value_197)
                                                            _stmt_stack[-1].append(value_198)
                                                            value_199 = value_198
                                                        local_t2p_l904_e7b9d7ae21_199 = _roots.bind(_Cell(value_199))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_201 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_201:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_202 = local_t2p_l904_e7b9d7ae21_199.get()
                                                                    _stmt_stack[-1].append(value_202)
                                                                    value_203 = _Cell(value_202)
                                                                    _stmt_stack[-1].append(value_203)
                                                                    value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_203)
                                                                    if value_204:
                                                                        with _roots.heap.statement_context:
                                                                            value_205 = "key"
                                                                            value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                                                                            _stmt_stack[-1].append(value_206)
                                                                            value_207 = _Cell(value_206)
                                                                            _stmt_stack[-1].append(value_207)
                                                                            value_208 = local_t2p_l890_81eec5714b_31.get()
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = _Cell(value_208)
                                                                            _stmt_stack[-1].append(value_209)
                                                                            value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_207, value_211)
                                                                            value_213 = not (value_212)
                                                                            value_214 = value_213
                                                                            value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_214,))
                                                                            _stmt_stack[-1].append(value_215)
                                                                            local_t2p_l904_e7b9d7ae21_199.value = value_215
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_216 = local_t2p_l904_e7b9d7ae21_199.get()
                                                                    _stmt_stack[-1].append(value_216)
                                                                    value_217 = _Cell(value_216)
                                                                    _stmt_stack[-1].append(value_217)
                                                                    value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_217)
                                                                    if value_218:
                                                                        with _roots.heap.statement_context:
                                                                            value_219 = "__self"
                                                                            value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
                                                                            _stmt_stack[-1].append(value_220)
                                                                            value_221 = _Cell(value_220)
                                                                            _stmt_stack[-1].append(value_221)
                                                                            value_222 = local_t2p_l890_81eec5714b_31.get()
                                                                            _stmt_stack[-1].append(value_222)
                                                                            value_223 = _Cell(value_222)
                                                                            _stmt_stack[-1].append(value_223)
                                                                            value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223)
                                                                            _stmt_stack[-1].append(value_224)
                                                                            value_225 = _Cell(value_224)
                                                                            _stmt_stack[-1].append(value_225)
                                                                            value_226 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_221, value_225)
                                                                            value_227 = not (value_226)
                                                                            value_228 = value_227
                                                                            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_228,))
                                                                            _stmt_stack[-1].append(value_229)
                                                                            local_t2p_l904_e7b9d7ae21_199.value = value_229
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_230 = local_t2p_l904_e7b9d7ae21_199.get()
                                                                    _stmt_stack[-1].append(value_230)
                                                                    value_231 = _Cell(value_230)
                                                                    _stmt_stack[-1].append(value_231)
                                                                    value_232 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_231)
                                                                    if value_232:
                                                                        with _roots.heap.statement_context:
                                                                            value_233 = "__source"
                                                                            value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
                                                                            _stmt_stack[-1].append(value_234)
                                                                            value_235 = _Cell(value_234)
                                                                            _stmt_stack[-1].append(value_235)
                                                                            value_236 = local_t2p_l890_81eec5714b_31.get()
                                                                            _stmt_stack[-1].append(value_236)
                                                                            value_237 = _Cell(value_236)
                                                                            _stmt_stack[-1].append(value_237)
                                                                            value_238 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_237)
                                                                            _stmt_stack[-1].append(value_238)
                                                                            value_239 = _Cell(value_238)
                                                                            _stmt_stack[-1].append(value_239)
                                                                            value_240 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_235, value_239)
                                                                            value_241 = not (value_240)
                                                                            value_242 = value_241
                                                                            value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_242,))
                                                                            _stmt_stack[-1].append(value_243)
                                                                            local_t2p_l904_e7b9d7ae21_199.value = value_243
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_244 = local_t2p_l904_e7b9d7ae21_199.get()
                                                                    _stmt_stack[-1].append(value_244)
                                                                    value_245 = _Cell(value_244)
                                                                    _stmt_stack[-1].append(value_245)
                                                                    value_246 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_245)
                                                                    if value_246:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_247 = local_t2p_l891_d1382abcb2_40.get()
                                                                                    _stmt_stack[-1].append(value_247)
                                                                                    value_248 = _Cell(value_247)
                                                                                    _stmt_stack[-1].append(value_248)
                                                                                    value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                                                                                    _stmt_stack[-1].append(value_249)
                                                                                    local_t2p_l905_9650a0a178_249 = value_249
                                                                                    _roots.scopes[-1].append(local_t2p_l905_9650a0a178_249)
                                                                                with _roots.heap.statement_context:
                                                                                    value_251 = local_t2p_l890_81eec5714b_31.get()
                                                                                    _stmt_stack[-1].append(value_251)
                                                                                    value_252 = _Cell(value_251)
                                                                                    _stmt_stack[-1].append(value_252)
                                                                                    value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252)
                                                                                    _stmt_stack[-1].append(value_253)
                                                                                    local_t2p_l906_90092b2cc7_253 = value_253
                                                                                    _roots.scopes[-1].append(local_t2p_l906_90092b2cc7_253)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_255 = local_t2p_l886_1e2d09f06c_7.get()
                                                                                        _stmt_stack[-1].append(value_255)
                                                                                        value_256 = _Cell(value_255)
                                                                                        _stmt_stack[-1].append(value_256)
                                                                                        value_257 = local_t2p_l890_81eec5714b_31.get()
                                                                                        _stmt_stack[-1].append(value_257)
                                                                                        value_258 = _Cell(value_257)
                                                                                        _stmt_stack[-1].append(value_258)
                                                                                        value_259 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_258)
                                                                                        _stmt_stack[-1].append(value_259)
                                                                                        value_260 = _Cell(value_259)
                                                                                        _stmt_stack[-1].append(value_260)
                                                                                        value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_256, value_260)
                                                                                        _stmt_stack[-1].append(value_261)
                                                                                        local_t2p_l907_a3437a993c_261 = value_261
                                                                                        _roots.scopes[-1].append(local_t2p_l907_a3437a993c_261)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_263 = local_t2p_l905_9650a0a178_249
                                                                                        value_264 = _Cell(value_263)
                                                                                        _stmt_stack[-1].append(value_264)
                                                                                        value_265 = local_t2p_l906_90092b2cc7_253
                                                                                        value_266 = _Cell(value_265)
                                                                                        _stmt_stack[-1].append(value_266)
                                                                                        value_267 = local_t2p_l907_a3437a993c_261
                                                                                        value_268 = _Cell(value_267)
                                                                                        _stmt_stack[-1].append(value_268)
                                                                                        value_269 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_269)
                                                                                        value_270 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_264, value_266, value_268, value_269)
                                                                                    value_271 = local_t2p_l907_a3437a993c_261
                                                                                    value_272 = value_271
                                                                                value_273 = _roots.keep(value_272)
                                                                            local_t2p_l904_e7b9d7ae21_199.value = value_273
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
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
                                                    value_274 = local_t2p_l904_e7b9d7ae21_199.get()
                                                    _stmt_stack[-1].append(value_274)
                                                    value_275 = value_274
                                        value_156()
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_276 = local_t2p_l893_e4f1de5e53_58.get()
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = local_t2p_l888_2e85d73c00_12.get()
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell("arguments")
                _stmt_stack[-1].append(value_280)
                value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_279, value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell("length")
                _stmt_stack[-1].append(value_283)
                value_284 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_282, value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = 2.0
                value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_286,))
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSubtract_364052____907cf2c74e(state, value_285, value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_277, value_290)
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
                value_292 = 1.0
                value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_292,))
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = local_t2p_l893_e4f1de5e53_58.get()
                _stmt_stack[-1].append(value_295)
                value_296 = _Cell(value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_294, value_298)
                value_300 = value_299
                value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_300,))
                _stmt_stack[-1].append(value_301)
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_302)
                if value_303:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_304 = local_t2p_l891_d1382abcb2_40.get()
                                _stmt_stack[-1].append(value_304)
                                value_305 = _Cell(value_304)
                                _stmt_stack[-1].append(value_305)
                                value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                                _stmt_stack[-1].append(value_306)
                                local_t2p_l908_7db36b2428_306 = value_306
                                _roots.scopes[-1].append(local_t2p_l908_7db36b2428_306)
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
                                value_308 = "children"
                                value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
                                local_t2p_l909_909fbe256a_309 = value_309
                                _roots.scopes[-1].append(local_t2p_l909_909fbe256a_309)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_311 = local_t2p_l887_cde8f3ad78_8.get()
                                    local_t2p_l910_a5cac83124_311 = value_311
                                    _roots.scopes[-1].append(local_t2p_l910_a5cac83124_311)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_313 = local_t2p_l908_7db36b2428_306
                                    value_314 = _Cell(value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = local_t2p_l909_909fbe256a_309
                                    value_316 = _Cell(value_315)
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = local_t2p_l910_a5cac83124_311
                                    value_318 = _Cell(value_317)
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = _Cell(True)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_314, value_316, value_318, value_319)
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
                                value_321 = local_t2p_l910_a5cac83124_311
                                value_322 = value_321
                            value_323 = _roots.keep(value_322)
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
                        value_324 = 1.0
                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_324,))
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = local_t2p_l893_e4f1de5e53_58.get()
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell("Lt")
                        _stmt_stack[-1].append(value_331)
                        value_332 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_326, value_330, value_331)
                        value_333 = value_332
                        value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_333,))
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        value_336 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_335)
                        if value_336:
                            with _roots.heap.statement_context:
                                _stmt_stack.append([])
                                try:
                                    value_337 = local_t2p_l894_2801a66eb1_67.get()
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = _Cell(value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell("Array")
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell(True)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_339, value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = _Cell(value_343)
                                    _stmt_stack[-1].append(value_344)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_345 = local_t2p_l893_e4f1de5e53_58.get()
                                            _stmt_stack[-1].append(value_345)
                                            value_346 = _Cell(value_345)
                                            _stmt_stack[-1].append(value_346)
                                            value_347 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_346)
                                            _stmt_stack[-1].append(value_347)
                                            value_348 = _Cell(value_347)
                                            _stmt_stack[-1].append(value_348)
                                            value_349 = _roots.keep(_Vector([value_348], 1))
                                            local_t2p_l911_219720eed0_349 = _roots.bind(_Cell(value_349))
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
                                        value_351 = _roots.keep(local_t2p_l911_219720eed0_349)
                                        value_352 = value_351
                                    value_353 = _Cell(value_352)
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = _Cell("Array")
                                    _stmt_stack[-1].append(value_354)
                                    value_355 = _Cell(True)
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_342, value_344, value_353, value_354, value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = _Cell(value_356)
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_338, value_357)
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
                                    value_359 = local_t2p_l895_a5e669fba9_76.get()
                                    _stmt_stack[-1].append(value_359)
                                    value_360 = _Cell(value_359)
                                    _stmt_stack[-1].append(value_360)
                                    value_361 = 0.0
                                    value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_361,))
                                    _stmt_stack[-1].append(value_362)
                                    value_363 = _Cell(value_362)
                                    _stmt_stack[-1].append(value_363)
                                    value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_360, value_363)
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
                                        _stmt_stack.append([])
                                        try:
                                            value_365 = local_t2p_l895_a5e669fba9_76.get()
                                            _stmt_stack[-1].append(value_365)
                                            value_366 = _Cell(value_365)
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_366)
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = _Cell(value_367)
                                            _stmt_stack[-1].append(value_368)
                                            value_369 = local_t2p_l893_e4f1de5e53_58.get()
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = _Cell(value_369)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                                            _stmt_stack[-1].append(value_371)
                                            value_372 = _Cell(value_371)
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_368, value_372, value_373)
                                            value_375 = value_374
                                            value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_375,))
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = _Cell(value_376)
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_377)
                                            value_379 = value_378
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
                                        if not value_379:
                                            break
                                        try:
                                            def value_380():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_381 = local_t2p_l894_2801a66eb1_67.get()
                                                            _stmt_stack[-1].append(value_381)
                                                            value_382 = _Cell(value_381)
                                                            _stmt_stack[-1].append(value_382)
                                                            value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382)
                                                            _stmt_stack[-1].append(value_383)
                                                            local_t2p_l912_0f23a44815_383 = value_383
                                                            _roots.scopes[-1].append(local_t2p_l912_0f23a44815_383)
                                                        with _roots.heap.statement_context:
                                                            value_385 = local_t2p_l895_a5e669fba9_76.get()
                                                            _stmt_stack[-1].append(value_385)
                                                            value_386 = _Cell(value_385)
                                                            _stmt_stack[-1].append(value_386)
                                                            value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386)
                                                            _stmt_stack[-1].append(value_387)
                                                            local_t2p_l913_fad8ad5d81_387 = value_387
                                                            _roots.scopes[-1].append(local_t2p_l913_fad8ad5d81_387)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_389 = local_t2p_l888_2e85d73c00_12.get()
                                                                _stmt_stack[-1].append(value_389)
                                                                value_390 = _Cell(value_389)
                                                                _stmt_stack[-1].append(value_390)
                                                                value_391 = _Cell("arguments")
                                                                _stmt_stack[-1].append(value_391)
                                                                value_392 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_390, value_391)
                                                                _stmt_stack[-1].append(value_392)
                                                                value_393 = _Cell(value_392)
                                                                _stmt_stack[-1].append(value_393)
                                                                value_394 = local_t2p_l895_a5e669fba9_76.get()
                                                                _stmt_stack[-1].append(value_394)
                                                                value_395 = _Cell(value_394)
                                                                _stmt_stack[-1].append(value_395)
                                                                value_396 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_395)
                                                                _stmt_stack[-1].append(value_396)
                                                                value_397 = _Cell(value_396)
                                                                _stmt_stack[-1].append(value_397)
                                                                value_398 = 2.0
                                                                value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_398,))
                                                                _stmt_stack[-1].append(value_399)
                                                                value_400 = _Cell(value_399)
                                                                _stmt_stack[-1].append(value_400)
                                                                value_401 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_397, value_400)
                                                                _stmt_stack[-1].append(value_401)
                                                                value_402 = _Cell(value_401)
                                                                _stmt_stack[-1].append(value_402)
                                                                value_403 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_393, value_402)
                                                                _stmt_stack[-1].append(value_403)
                                                                local_t2p_l914_cc39e8f058_403 = value_403
                                                                _roots.scopes[-1].append(local_t2p_l914_cc39e8f058_403)
                                                            with _roots.heap.statement_context:
                                                                value_405 = local_t2p_l912_0f23a44815_383
                                                                value_406 = _Cell(value_405)
                                                                _stmt_stack[-1].append(value_406)
                                                                value_407 = local_t2p_l913_fad8ad5d81_387
                                                                value_408 = _Cell(value_407)
                                                                _stmt_stack[-1].append(value_408)
                                                                value_409 = local_t2p_l914_cc39e8f058_403
                                                                value_410 = _Cell(value_409)
                                                                _stmt_stack[-1].append(value_410)
                                                                value_411 = _Cell(True)
                                                                _stmt_stack[-1].append(value_411)
                                                                value_412 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_406, value_408, value_410, value_411)
                                                            value_413 = local_t2p_l914_cc39e8f058_403
                                                            value_414 = value_413
                                                        value_415 = _roots.keep(value_414)
                                            value_380()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_416():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_417 = local_t2p_l895_a5e669fba9_76.get()
                                                            _stmt_stack[-1].append(value_417)
                                                            value_418 = _Cell(value_417)
                                                            _stmt_stack[-1].append(value_418)
                                                            value_419 = _Cell("i")
                                                            _stmt_stack[-1].append(value_419)
                                                            value_420 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_418, value_419)
                                                            _stmt_stack[-1].append(value_420)
                                                            value_421 = _Cell(value_420)
                                                            _stmt_stack[-1].append(value_421)
                                                            value_422 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToNumeric_155146____68cc8367a6(state, value_421)
                                                            _stmt_stack[-1].append(value_422)
                                                            local_t2p_l915_8f4ac80bf9_422 = value_422
                                                            _roots.scopes[-1].append(local_t2p_l915_8f4ac80bf9_422)
                                                        with _roots.heap.statement_context:
                                                            value_424 = local_t2p_l915_8f4ac80bf9_422
                                                            value_425 = _Cell(value_424)
                                                            _stmt_stack[-1].append(value_425)
                                                            value_426 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_426)
                                                            value_427 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumericStep_156341____ce6a4a83f1(state, value_425, value_426)
                                                            _stmt_stack[-1].append(value_427)
                                                            local_t2p_l916_39a91f0ae6_427 = value_427
                                                            _roots.scopes[-1].append(local_t2p_l916_39a91f0ae6_427)
                                                        with _roots.heap.statement_context:
                                                            value_429 = local_t2p_l895_a5e669fba9_76.get()
                                                            _stmt_stack[-1].append(value_429)
                                                            value_430 = _Cell(value_429)
                                                            _stmt_stack[-1].append(value_430)
                                                            value_431 = local_t2p_l916_39a91f0ae6_427
                                                            value_432 = _Cell(value_431)
                                                            _stmt_stack[-1].append(value_432)
                                                            value_433 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_430, value_432)
                                                        value_434 = local_t2p_l915_8f4ac80bf9_422
                                                        value_435 = value_434
                                            value_416()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_436 = local_t2p_l891_d1382abcb2_40.get()
                                        _stmt_stack[-1].append(value_436)
                                        value_437 = _Cell(value_436)
                                        _stmt_stack[-1].append(value_437)
                                        value_438 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_437)
                                        _stmt_stack[-1].append(value_438)
                                        local_t2p_l917_2f1829726b_438 = value_438
                                        _roots.scopes[-1].append(local_t2p_l917_2f1829726b_438)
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
                                        value_440 = "children"
                                        value_441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_440,))
                                        local_t2p_l918_0317907e44_441 = value_441
                                        _roots.scopes[-1].append(local_t2p_l918_0317907e44_441)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_443 = local_t2p_l894_2801a66eb1_67.get()
                                            _stmt_stack[-1].append(value_443)
                                            value_444 = _Cell(value_443)
                                            _stmt_stack[-1].append(value_444)
                                            value_445 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_444)
                                            _stmt_stack[-1].append(value_445)
                                            local_t2p_l919_656cf0cafa_445 = value_445
                                            _roots.scopes[-1].append(local_t2p_l919_656cf0cafa_445)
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
                                            value_447 = local_t2p_l917_2f1829726b_438
                                            value_448 = _Cell(value_447)
                                            _stmt_stack[-1].append(value_448)
                                            value_449 = local_t2p_l918_0317907e44_441
                                            value_450 = _Cell(value_449)
                                            _stmt_stack[-1].append(value_450)
                                            value_451 = local_t2p_l919_656cf0cafa_445
                                            value_452 = _Cell(value_451)
                                            _stmt_stack[-1].append(value_452)
                                            value_453 = _Cell(True)
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_448, value_450, value_452, value_453)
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
                                        value_455 = local_t2p_l919_656cf0cafa_445
                                        value_456 = value_455
                                    value_457 = _roots.keep(value_456)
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_458 = local_t2p_l885_4a798794b6_6.get()
                        local_t2p_l920_69fd72e8f7_458 = value_458
                        _roots.scopes[-1].append(local_t2p_l920_69fd72e8f7_458)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_460 = local_t2p_l920_69fd72e8f7_458
                    value_461 = _Cell(value_460)
                    _stmt_stack[-1].append(value_461)
                    value_462 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_461)
                    if value_462:
                        value_464 = local_t2p_l885_4a798794b6_6.get()
                        _stmt_stack[-1].append(value_464)
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        value_466 = _Cell("defaultProps")
                        _stmt_stack[-1].append(value_466)
                        value_467 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_465, value_466)
                        _stmt_stack[-1].append(value_467)
                        value_463 = value_467
                    else:
                        value_468 = local_t2p_l920_69fd72e8f7_458
                        value_463 = value_468
                    value_469 = _roots.keep(value_463)
                value_470 = _Cell(value_469)
                _stmt_stack[-1].append(value_470)
                value_471 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_470)
                if value_471:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_472():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_473 = local_t2p_l885_4a798794b6_6.get()
                                                        _stmt_stack[-1].append(value_473)
                                                        value_474 = _Cell(value_473)
                                                        _stmt_stack[-1].append(value_474)
                                                        value_475 = _Cell("defaultProps")
                                                        _stmt_stack[-1].append(value_475)
                                                        value_476 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_474, value_475)
                                                        _stmt_stack[-1].append(value_476)
                                                        local_t2p_l921_7b8cf40a5a_476 = value_476
                                                        _roots.scopes[-1].append(local_t2p_l921_7b8cf40a5a_476)
                                                    with _roots.heap.statement_context:
                                                        value_478 = local_t2p_l893_e4f1de5e53_58.get()
                                                        _stmt_stack[-1].append(value_478)
                                                        value_479 = _Cell(value_478)
                                                        _stmt_stack[-1].append(value_479)
                                                        value_480 = local_t2p_l921_7b8cf40a5a_476
                                                        value_481 = _Cell(value_480)
                                                        _stmt_stack[-1].append(value_481)
                                                        value_482 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_479, value_481)
                                                    value_483 = local_t2p_l921_7b8cf40a5a_476
                                                    value_484 = value_483
                                                value_485 = _roots.keep(value_484)
                                            return value_485
                                        value_486 = _roots.keep(value_472())
                                    value_487 = local_t2p_l893_e4f1de5e53_58.get()
                                    _stmt_stack[-1].append(value_487)
                                    value_488 = _Cell(value_487)
                                    _stmt_stack[-1].append(value_488)
                                    value_489 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_488)
                                    _stmt_stack[-1].append(value_489)
                                    value_490 = value_489
                                value_491 = _Cell(value_490)
                                _stmt_stack[-1].append(value_491)
                                value_492 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInStart_310600____99544bdf2b(state, value_491)
                                _stmt_stack[-1].append(value_492)
                                local_t2p_l922_ec6882db8b_492 = _roots.bind(_Cell(value_492))
                            with _roots.heap.statement_context:
                                while True:
                                    _stmt_stack.append([])
                                    try:
                                        value_494 = local_t2p_l922_ec6882db8b_492.get()
                                        _stmt_stack[-1].append(value_494)
                                        value_495 = _Cell(value_494)
                                        _stmt_stack[-1].append(value_495)
                                        value_496 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsForInNext_314402____784dd14a36(state, value_495)
                                        value_497 = value_496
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
                                    if not value_497:
                                        break
                                    try:
                                        def value_498():
                                            _stmt_stack.append([])
                                            try:
                                                value_499 = local_t2p_l890_81eec5714b_31.get()
                                                _stmt_stack[-1].append(value_499)
                                                value_500 = _Cell(value_499)
                                                _stmt_stack[-1].append(value_500)
                                                value_501 = local_t2p_l922_ec6882db8b_492.get()
                                                _stmt_stack[-1].append(value_501)
                                                value_502 = _Cell(value_501)
                                                _stmt_stack[-1].append(value_502)
                                                value_503 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForInValue_314978____16844fb493(state, value_502)
                                                _stmt_stack[-1].append(value_503)
                                                value_504 = _Cell(value_503)
                                                _stmt_stack[-1].append(value_504)
                                                value_505 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_500, value_504)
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
                                                            try:
                                                                value_506 = 0.0
                                                                value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_506,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_508)
                                                            value_509 = value_508
                                                        value_510 = _Cell(value_509)
                                                        _stmt_stack[-1].append(value_510)
                                                        value_511 = local_t2p_l891_d1382abcb2_40.get()
                                                        _stmt_stack[-1].append(value_511)
                                                        value_512 = _Cell(value_511)
                                                        _stmt_stack[-1].append(value_512)
                                                        value_513 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_512)
                                                        _stmt_stack[-1].append(value_513)
                                                        value_514 = _Cell(value_513)
                                                        _stmt_stack[-1].append(value_514)
                                                        value_515 = local_t2p_l890_81eec5714b_31.get()
                                                        _stmt_stack[-1].append(value_515)
                                                        value_516 = _Cell(value_515)
                                                        _stmt_stack[-1].append(value_516)
                                                        value_517 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_516)
                                                        _stmt_stack[-1].append(value_517)
                                                        value_518 = _Cell(value_517)
                                                        _stmt_stack[-1].append(value_518)
                                                        value_519 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_514, value_518)
                                                        _stmt_stack[-1].append(value_519)
                                                        value_520 = _Cell(value_519)
                                                        _stmt_stack[-1].append(value_520)
                                                        value_521 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_510, value_520)
                                                        value_522 = value_521
                                                        value_523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_522,))
                                                        _stmt_stack[-1].append(value_523)
                                                        local_t2p_l923_8eaca52f49_523 = value_523
                                                        _roots.scopes[-1].append(local_t2p_l923_8eaca52f49_523)
                                                    value_525 = local_t2p_l923_8eaca52f49_523
                                                    value_526 = _Cell(value_525)
                                                    _stmt_stack[-1].append(value_526)
                                                    value_527 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_526)
                                                    if value_527:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_529 = local_t2p_l891_d1382abcb2_40.get()
                                                                _stmt_stack[-1].append(value_529)
                                                                value_530 = _Cell(value_529)
                                                                _stmt_stack[-1].append(value_530)
                                                                value_531 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_530)
                                                                _stmt_stack[-1].append(value_531)
                                                                local_t2p_l924_90476d8159_531 = value_531
                                                                _roots.scopes[-1].append(local_t2p_l924_90476d8159_531)
                                                            with _roots.heap.statement_context:
                                                                value_533 = local_t2p_l890_81eec5714b_31.get()
                                                                _stmt_stack[-1].append(value_533)
                                                                value_534 = _Cell(value_533)
                                                                _stmt_stack[-1].append(value_534)
                                                                value_535 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_534)
                                                                _stmt_stack[-1].append(value_535)
                                                                local_t2p_l925_62f5dd8f2e_535 = value_535
                                                                _roots.scopes[-1].append(local_t2p_l925_62f5dd8f2e_535)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_537 = local_t2p_l893_e4f1de5e53_58.get()
                                                                    _stmt_stack[-1].append(value_537)
                                                                    value_538 = _Cell(value_537)
                                                                    _stmt_stack[-1].append(value_538)
                                                                    value_539 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_538)
                                                                    _stmt_stack[-1].append(value_539)
                                                                    value_540 = _Cell(value_539)
                                                                    _stmt_stack[-1].append(value_540)
                                                                    value_541 = local_t2p_l890_81eec5714b_31.get()
                                                                    _stmt_stack[-1].append(value_541)
                                                                    value_542 = _Cell(value_541)
                                                                    _stmt_stack[-1].append(value_542)
                                                                    value_543 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_542)
                                                                    _stmt_stack[-1].append(value_543)
                                                                    value_544 = _Cell(value_543)
                                                                    _stmt_stack[-1].append(value_544)
                                                                    value_545 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_540, value_544)
                                                                    _stmt_stack[-1].append(value_545)
                                                                    local_t2p_l926_b296909323_545 = value_545
                                                                    _roots.scopes[-1].append(local_t2p_l926_b296909323_545)
                                                                with _roots.heap.statement_context:
                                                                    value_547 = local_t2p_l924_90476d8159_531
                                                                    value_548 = _Cell(value_547)
                                                                    _stmt_stack[-1].append(value_548)
                                                                    value_549 = local_t2p_l925_62f5dd8f2e_535
                                                                    value_550 = _Cell(value_549)
                                                                    _stmt_stack[-1].append(value_550)
                                                                    value_551 = local_t2p_l926_b296909323_545
                                                                    value_552 = _Cell(value_551)
                                                                    _stmt_stack[-1].append(value_552)
                                                                    value_553 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_553)
                                                                    value_554 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_548, value_550, value_552, value_553)
                                                                value_555 = local_t2p_l926_b296909323_545
                                                                value_556 = value_555
                                                            value_557 = _roots.keep(value_556)
                                                        value_528 = value_557
                                                    else:
                                                        value_558 = local_t2p_l923_8eaca52f49_523
                                                        value_528 = value_558
                                                    value_559 = _roots.keep(value_528)
                                        value_498()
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_560 = local_t2p_l880_52670afae0_1.get()
                _stmt_stack[-1].append(value_560)
                value_561 = _Cell(value_560)
                _stmt_stack[-1].append(value_561)
                value_562 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_561)
                _stmt_stack[-1].append(value_562)
                value_563 = _Cell(value_562)
                _stmt_stack[-1].append(value_563)
                value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_564)
                value_565 = _Cell(value_564)
                _stmt_stack[-1].append(value_565)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_566 = local_t2p_l885_4a798794b6_6.get()
                        _stmt_stack[-1].append(value_566)
                        value_567 = _Cell(value_566)
                        _stmt_stack[-1].append(value_567)
                        value_568 = local_t2p_l892_9fa616feda_49.get()
                        _stmt_stack[-1].append(value_568)
                        value_569 = _Cell(value_568)
                        _stmt_stack[-1].append(value_569)
                        value_570 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_569)
                        _stmt_stack[-1].append(value_570)
                        value_571 = _Cell(value_570)
                        _stmt_stack[-1].append(value_571)
                        value_572 = local_t2p_l891_d1382abcb2_40.get()
                        _stmt_stack[-1].append(value_572)
                        value_573 = _Cell(value_572)
                        _stmt_stack[-1].append(value_573)
                        value_574 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_573)
                        _stmt_stack[-1].append(value_574)
                        value_575 = _Cell(value_574)
                        _stmt_stack[-1].append(value_575)
                        value_576 = _roots.keep(_Vector([value_567, value_571, value_575], 3))
                        local_t2p_l927_7bd715d3ff_576 = _roots.bind(_Cell(value_576))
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
                    value_578 = _roots.keep(local_t2p_l927_7bd715d3ff_576)
                    value_579 = value_578
                value_580 = _Cell(value_579)
                _stmt_stack[-1].append(value_580)
                value_581 = _Cell("ReactElement")
                _stmt_stack[-1].append(value_581)
                value_582 = _Cell(True)
                _stmt_stack[-1].append(value_582)
                value_583 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_563, value_565, value_580, value_581, value_582)
                _stmt_stack[-1].append(value_583)
                _roots.operands[0].append(value_583)
                return value_583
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
                value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_584)
                return value_584
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_call_11920____50216d3e02 = False
def fn_chunk_react_mjs_t2p_call_11920____50216d3e02(state, local_t2p_l978_83591d0c96_0, local_t2p_l979_34bd622c05_1, local_t2p_l980_a8ab78fe8b_2, local_t2p_l981_fdcc19d9fb_3, local_t2p_l982_9f3ce3e41f_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_11920____50216d3e02"
    global _linked_fn_chunk_react_mjs_t2p_call_11920____50216d3e02, unit_4d89f1d7a209, unit_a0352038d6de
    if not _linked_fn_chunk_react_mjs_t2p_call_11920____50216d3e02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_f as unit_a0352038d6de
        _linked_fn_chunk_react_mjs_t2p_call_11920____50216d3e02 = True
    with state._heap.frame(state, (local_t2p_l978_83591d0c96_0, local_t2p_l979_34bd622c05_1, local_t2p_l980_a8ab78fe8b_2, local_t2p_l981_fdcc19d9fb_3, local_t2p_l982_9f3ce3e41f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l978_83591d0c96_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l982_9f3ce3e41f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l979_34bd622c05_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l980_a8ab78fe8b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l981_fdcc19d9fb_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l982_9f3ce3e41f_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l982_9f3ce3e41f_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a0352038d6de.fn_chunk_react_mjs_t2p_fn_11920____ea8f6d64aa(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn_chunk_react_mjs_t2p_fn_12165____8d000575b1 = False
def fn_chunk_react_mjs_t2p_fn_12165____8d000575b1(state, local_t2p_l997_2b492acdb8_0, local_t2p_l998_cf72a4614e_1, local_t2p_l999_3cd42adecc_2, local_t2p_l1000_690feb8b54_3, local_t2p_l1001_6a48753693_4, local_t2p_l1002_a29de88e82_5):
    "Generated function: fn_chunk_react_mjs_t2p_fn_12165____8d000575b1"
    global _linked_fn_chunk_react_mjs_t2p_fn_12165____8d000575b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_chunk_react_mjs_t2p_fn_12165____8d000575b1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_chunk_react_mjs_t2p_fn_12165____8d000575b1 = True
    with state._heap.frame(state, (local_t2p_l997_2b492acdb8_0, local_t2p_l998_cf72a4614e_1, local_t2p_l999_3cd42adecc_2, local_t2p_l1000_690feb8b54_3, local_t2p_l1001_6a48753693_4, local_t2p_l1002_a29de88e82_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l997_2b492acdb8_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("H")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l1003_db9667e87b_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1003_db9667e87b_12)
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
                        value_14 = local_t2p_l1003_db9667e87b_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "use"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1004_c427ada3bf_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1004_c427ada3bf_19)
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
                        value_21 = local_t2p_l1003_db9667e87b_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l1004_c427ada3bf_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l1005_b9cccd6e93_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l1005_b9cccd6e93_25)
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
                    value_27 = local_t2p_l1005_b9cccd6e93_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1003_db9667e87b_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l1004_c427ada3bf_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = local_t2p_l1002_a29de88e82_5.get()
                            value_34 = _Cell(value_33)
                            value_35 = _Vector([value_34], 1)
                            local_t2p_l1006_14395d4aad_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l1006_14395d4aad_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_28, value_30, value_32, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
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
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_556____6ae7645be1 = False
def fn_chunk_react_mjs_t2p_fn_556____6ae7645be1(state, local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, local_t2p_l1291_6c83bfb5c3_3):
    "Generated function: fn_chunk_react_mjs_t2p_fn_556____6ae7645be1"
    global _linked_fn_chunk_react_mjs_t2p_fn_556____6ae7645be1, unit_18aded78191e, unit_1cfbceb24bad, unit_32c13d1df817, unit_3d0c4d3b503e, unit_448534836553, unit_51fda80c043a, unit_83e8e62558a4, unit_89aeb181ab20, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0352038d6de, unit_a28d0c353178, unit_a3766c3ec32f, unit_a3f5c78ce292, unit_a50ec028897b, unit_ac73ed8aef22, unit_b52cec155b0d, unit_bf63f832f1f1, unit_c5fed1039dd5, unit_c6ab4ad0ba78, unit_caee31b77d92, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e7882a700f67, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f7fbc2355203, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn_chunk_react_mjs_t2p_fn_556____6ae7645be1:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_1 as unit_18aded78191e
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_3 as unit_1cfbceb24bad
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_6 as unit_32c13d1df817
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_4 as unit_83e8e62558a4
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_b as unit_89aeb181ab20
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_f as unit_a0352038d6de
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_0 as unit_a3766c3ec32f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_a as unit_a50ec028897b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_c as unit_b52cec155b0d
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_2 as unit_bf63f832f1f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_d as unit_caee31b77d92
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_8 as unit_e7882a700f67
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_7 as unit_f7fbc2355203
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_chunk_react_mjs_t2p_fn_556____6ae7645be1 = True
    with state._heap.frame(state, (local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, local_t2p_l1291_6c83bfb5c3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("getIteratorFn")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1292_b7f473c893_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1292_b7f473c893_7)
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
                value_9 = local_t2p_l1292_b7f473c893_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_12)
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
                value_14 = _Cell("Component")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1293_d1227a5353_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1293_d1227a5353_16)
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
                value_18 = local_t2p_l1293_d1227a5353_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_21)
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
                value_23 = _Cell("ComponentDummy")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1294_54ab7f0ac5_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1294_54ab7f0ac5_25)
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
                value_27 = local_t2p_l1294_54ab7f0ac5_25
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30)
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
                value_32 = _Cell("PureComponent")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l1295_bfe53dcffb_34 = value_34
                _roots.scopes[-1].append(local_t2p_l1295_bfe53dcffb_34)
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
                value_36 = local_t2p_l1295_bfe53dcffb_34
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_39)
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
                value_41 = _Cell("noop")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l1296_9c730cf0af_43 = value_43
                _roots.scopes[-1].append(local_t2p_l1296_9c730cf0af_43)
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
                value_45 = local_t2p_l1296_9c730cf0af_43
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_48)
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
                value_50 = _Cell("ReactElement")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l1297_92a6578337_52 = value_52
                _roots.scopes[-1].append(local_t2p_l1297_92a6578337_52)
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
                value_54 = local_t2p_l1297_92a6578337_52
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_57)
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
                value_59 = _Cell("cloneAndReplaceKey")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l1298_908198bfe8_61 = value_61
                _roots.scopes[-1].append(local_t2p_l1298_908198bfe8_61)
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
                value_63 = local_t2p_l1298_908198bfe8_61
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_66)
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
                value_68 = _Cell("isValidElement")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                local_t2p_l1299_edf5fcfe9a_70 = value_70
                _roots.scopes[-1].append(local_t2p_l1299_edf5fcfe9a_70)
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
                value_72 = local_t2p_l1299_edf5fcfe9a_70
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_73, value_75)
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
                value_77 = _Cell("escape")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(True)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                local_t2p_l1300_e1827f414e_79 = value_79
                _roots.scopes[-1].append(local_t2p_l1300_e1827f414e_79)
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
                value_81 = local_t2p_l1300_e1827f414e_79
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_84)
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
                value_86 = _Cell("getElementKey")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                local_t2p_l1301_92099740ff_88 = value_88
                _roots.scopes[-1].append(local_t2p_l1301_92099740ff_88)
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
                value_90 = local_t2p_l1301_92099740ff_88
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_93)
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
                value_95 = _Cell("resolveThenable")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                local_t2p_l1302_fa0bc6be84_97 = value_97
                _roots.scopes[-1].append(local_t2p_l1302_fa0bc6be84_97)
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
                value_99 = local_t2p_l1302_fa0bc6be84_97
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_102)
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
                value_104 = _Cell("mapIntoArray")
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(True)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_104, value_105)
                _stmt_stack[-1].append(value_106)
                local_t2p_l1303_885e366366_106 = value_106
                _roots.scopes[-1].append(local_t2p_l1303_885e366366_106)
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
                value_108 = local_t2p_l1303_885e366366_106
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_111)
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
                value_113 = _Cell("mapChildren")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(True)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_113, value_114)
                _stmt_stack[-1].append(value_115)
                local_t2p_l1304_72c49bd72d_115 = value_115
                _roots.scopes[-1].append(local_t2p_l1304_72c49bd72d_115)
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
                value_117 = local_t2p_l1304_72c49bd72d_115
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_120)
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
                value_122 = _Cell("lazyInitializer")
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(True)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_122, value_123)
                _stmt_stack[-1].append(value_124)
                local_t2p_l1305_e2e8581b30_124 = value_124
                _roots.scopes[-1].append(local_t2p_l1305_e2e8581b30_124)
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
                value_126 = local_t2p_l1305_e2e8581b30_124
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_127, value_129)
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
                value_131 = _Cell("startTransition")
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(True)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_131, value_132)
                _stmt_stack[-1].append(value_133)
                local_t2p_l1306_3a991e7162_133 = value_133
                _roots.scopes[-1].append(local_t2p_l1306_3a991e7162_133)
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
                value_135 = local_t2p_l1306_3a991e7162_133
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_138)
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
                value_140 = _Cell("addTransitionType")
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(True)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_140, value_141)
                _stmt_stack[-1].append(value_142)
                local_t2p_l1307_19d812566a_142 = value_142
                _roots.scopes[-1].append(local_t2p_l1307_19d812566a_142)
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
                value_144 = local_t2p_l1307_19d812566a_142
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_145, value_147)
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
                value_149 = _Cell("REACT_ELEMENT_TYPE")
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(True)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_149, value_150)
                _stmt_stack[-1].append(value_151)
                local_t2p_l1308_189a6aafe6_151 = value_151
                _roots.scopes[-1].append(local_t2p_l1308_189a6aafe6_151)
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
                value_153 = local_t2p_l1308_189a6aafe6_151
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_156)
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
                value_158 = _Cell("REACT_PORTAL_TYPE")
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(True)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_158, value_159)
                _stmt_stack[-1].append(value_160)
                local_t2p_l1309_270e541cf8_160 = value_160
                _roots.scopes[-1].append(local_t2p_l1309_270e541cf8_160)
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
                value_162 = local_t2p_l1309_270e541cf8_160
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_163, value_165)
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
                value_167 = _Cell("REACT_FRAGMENT_TYPE")
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(True)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_167, value_168)
                _stmt_stack[-1].append(value_169)
                local_t2p_l1310_3613d8cd44_169 = value_169
                _roots.scopes[-1].append(local_t2p_l1310_3613d8cd44_169)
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
                value_171 = local_t2p_l1310_3613d8cd44_169
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_172, value_174)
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
                value_176 = _Cell("REACT_STRICT_MODE_TYPE")
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(True)
                _stmt_stack[-1].append(value_177)
                value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_176, value_177)
                _stmt_stack[-1].append(value_178)
                local_t2p_l1311_97e8d11cca_178 = value_178
                _roots.scopes[-1].append(local_t2p_l1311_97e8d11cca_178)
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
                value_180 = local_t2p_l1311_97e8d11cca_178
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_183)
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
                value_185 = _Cell("REACT_PROFILER_TYPE")
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(True)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_185, value_186)
                _stmt_stack[-1].append(value_187)
                local_t2p_l1312_27ee713011_187 = value_187
                _roots.scopes[-1].append(local_t2p_l1312_27ee713011_187)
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
                value_189 = local_t2p_l1312_27ee713011_187
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_190, value_192)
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
                value_194 = _Cell("REACT_CONSUMER_TYPE")
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(True)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_194, value_195)
                _stmt_stack[-1].append(value_196)
                local_t2p_l1313_2e9ecc8816_196 = value_196
                _roots.scopes[-1].append(local_t2p_l1313_2e9ecc8816_196)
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
                value_198 = local_t2p_l1313_2e9ecc8816_196
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_199, value_201)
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
                value_203 = _Cell("REACT_CONTEXT_TYPE")
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(True)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_203, value_204)
                _stmt_stack[-1].append(value_205)
                local_t2p_l1314_037bf3f312_205 = value_205
                _roots.scopes[-1].append(local_t2p_l1314_037bf3f312_205)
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
                value_207 = local_t2p_l1314_037bf3f312_205
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_208, value_210)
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
                value_212 = _Cell("REACT_FORWARD_REF_TYPE")
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(True)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_212, value_213)
                _stmt_stack[-1].append(value_214)
                local_t2p_l1315_6d85839cc5_214 = value_214
                _roots.scopes[-1].append(local_t2p_l1315_6d85839cc5_214)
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
                value_216 = local_t2p_l1315_6d85839cc5_214
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_217, value_219)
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
                value_221 = _Cell("REACT_SUSPENSE_TYPE")
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(True)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_221, value_222)
                _stmt_stack[-1].append(value_223)
                local_t2p_l1316_94b83c0777_223 = value_223
                _roots.scopes[-1].append(local_t2p_l1316_94b83c0777_223)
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
                value_225 = local_t2p_l1316_94b83c0777_223
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_226, value_228)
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
                value_230 = _Cell("REACT_MEMO_TYPE")
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(True)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_230, value_231)
                _stmt_stack[-1].append(value_232)
                local_t2p_l1317_65ba9e4b78_232 = value_232
                _roots.scopes[-1].append(local_t2p_l1317_65ba9e4b78_232)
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
                value_234 = local_t2p_l1317_65ba9e4b78_232
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_235, value_237)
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
                value_239 = _Cell("REACT_LAZY_TYPE")
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(True)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_239, value_240)
                _stmt_stack[-1].append(value_241)
                local_t2p_l1318_7602cd944c_241 = value_241
                _roots.scopes[-1].append(local_t2p_l1318_7602cd944c_241)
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
                value_243 = local_t2p_l1318_7602cd944c_241
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_244, value_246)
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
                value_248 = _Cell("REACT_ACTIVITY_TYPE")
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(True)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_248, value_249)
                _stmt_stack[-1].append(value_250)
                local_t2p_l1319_8e6c12d567_250 = value_250
                _roots.scopes[-1].append(local_t2p_l1319_8e6c12d567_250)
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
                value_252 = local_t2p_l1319_8e6c12d567_250
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_253, value_255)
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
                value_257 = _Cell("REACT_VIEW_TRANSITION_TYPE")
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(True)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_257, value_258)
                _stmt_stack[-1].append(value_259)
                local_t2p_l1320_0e63055124_259 = value_259
                _roots.scopes[-1].append(local_t2p_l1320_0e63055124_259)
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
                value_261 = local_t2p_l1320_0e63055124_259
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_262, value_264)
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
                value_266 = _Cell("MAYBE_ITERATOR_SYMBOL")
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell(True)
                _stmt_stack[-1].append(value_267)
                value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_266, value_267)
                _stmt_stack[-1].append(value_268)
                local_t2p_l1321_25514f801d_268 = value_268
                _roots.scopes[-1].append(local_t2p_l1321_25514f801d_268)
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
                value_270 = local_t2p_l1321_25514f801d_268
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_271, value_273)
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
                value_275 = _Cell("ReactNoopUpdateQueue")
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(True)
                _stmt_stack[-1].append(value_276)
                value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_275, value_276)
                _stmt_stack[-1].append(value_277)
                local_t2p_l1322_756a391089_277 = value_277
                _roots.scopes[-1].append(local_t2p_l1322_756a391089_277)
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
                value_279 = local_t2p_l1322_756a391089_277
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_280, value_282)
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
                value_284 = _Cell("assign")
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(True)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_284, value_285)
                _stmt_stack[-1].append(value_286)
                local_t2p_l1323_d093f98300_286 = value_286
                _roots.scopes[-1].append(local_t2p_l1323_d093f98300_286)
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
                value_288 = local_t2p_l1323_d093f98300_286
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_289, value_291)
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
                value_293 = _Cell("emptyObject")
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell(True)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_293, value_294)
                _stmt_stack[-1].append(value_295)
                local_t2p_l1324_4e4b2a8f03_295 = value_295
                _roots.scopes[-1].append(local_t2p_l1324_4e4b2a8f03_295)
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
                value_297 = local_t2p_l1324_4e4b2a8f03_295
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_298, value_300)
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
                value_302 = _Cell("pureComponentPrototype")
                _stmt_stack[-1].append(value_302)
                value_303 = _Cell(True)
                _stmt_stack[-1].append(value_303)
                value_304 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_302, value_303)
                _stmt_stack[-1].append(value_304)
                local_t2p_l1325_1b71715160_304 = value_304
                _roots.scopes[-1].append(local_t2p_l1325_1b71715160_304)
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
                value_306 = local_t2p_l1325_1b71715160_304
                value_307 = _Cell(value_306)
                _stmt_stack[-1].append(value_307)
                value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_307, value_309)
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
                value_311 = _Cell("isArrayImpl")
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell(True)
                _stmt_stack[-1].append(value_312)
                value_313 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_311, value_312)
                _stmt_stack[-1].append(value_313)
                local_t2p_l1326_d8536add1b_313 = value_313
                _roots.scopes[-1].append(local_t2p_l1326_d8536add1b_313)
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
                value_315 = local_t2p_l1326_d8536add1b_313
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_316, value_318)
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
                value_320 = _Cell("ReactSharedInternals")
                _stmt_stack[-1].append(value_320)
                value_321 = _Cell(True)
                _stmt_stack[-1].append(value_321)
                value_322 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_320, value_321)
                _stmt_stack[-1].append(value_322)
                local_t2p_l1327_535037eea0_322 = value_322
                _roots.scopes[-1].append(local_t2p_l1327_535037eea0_322)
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
                value_324 = local_t2p_l1327_535037eea0_322
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_325, value_327)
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
                value_329 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell(True)
                _stmt_stack[-1].append(value_330)
                value_331 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_329, value_330)
                _stmt_stack[-1].append(value_331)
                local_t2p_l1328_df27689e03_331 = value_331
                _roots.scopes[-1].append(local_t2p_l1328_df27689e03_331)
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
                value_333 = local_t2p_l1328_df27689e03_331
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_334, value_336)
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
                value_338 = _Cell("userProvidedKeyEscapeRegex")
                _stmt_stack[-1].append(value_338)
                value_339 = _Cell(True)
                _stmt_stack[-1].append(value_339)
                value_340 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_338, value_339)
                _stmt_stack[-1].append(value_340)
                local_t2p_l1329_27b9b079a7_340 = value_340
                _roots.scopes[-1].append(local_t2p_l1329_27b9b079a7_340)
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
                value_342 = local_t2p_l1329_27b9b079a7_340
                value_343 = _Cell(value_342)
                _stmt_stack[-1].append(value_343)
                value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_344)
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_343, value_345)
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
                value_347 = _Cell("reportGlobalError")
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell(True)
                _stmt_stack[-1].append(value_348)
                value_349 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_347, value_348)
                _stmt_stack[-1].append(value_349)
                local_t2p_l1330_c9453930cf_349 = value_349
                _roots.scopes[-1].append(local_t2p_l1330_c9453930cf_349)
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
                value_351 = local_t2p_l1330_c9453930cf_349
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_352, value_354)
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
                value_356 = _Cell("Children")
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(True)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_356, value_357)
                _stmt_stack[-1].append(value_358)
                local_t2p_l1331_4485f46601_358 = value_358
                _roots.scopes[-1].append(local_t2p_l1331_4485f46601_358)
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
                value_360 = local_t2p_l1331_4485f46601_358
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_361, value_363)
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
                value_365 = local_t2p_l1292_b7f473c893_7
                value_366 = _Cell(value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell("getIteratorFn")
                _stmt_stack[-1].append(value_367)
                value_368 = _Cell(1.0)
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell("function getIteratorFn(maybeIterable){if(null===maybeIterable||`object`!==typeof maybeIterable)return null;maybeIterable=MAYBE_ITERATOR_SYMBOL&&maybeIterable[MAYBE_ITERATOR_SYMBOL]||maybeIterable[`@@iterator`];return`function`===typeof maybeIterable?maybeIterable:null}")
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell(True)
                _stmt_stack[-1].append(value_370)
                value_371 = _Cell(True)
                _stmt_stack[-1].append(value_371)
                value_372 = local_t2p_l1321_25514f801d_268
                value_373 = _Cell(value_372)
                _stmt_stack[-1].append(value_373)
                def value_374(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_1260____7ad0179021(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_375 = capture0.get()
                        value_376 = _Cell(value_375)
                        return value_374(value_376)
                    return _Function(unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_1260____7ad0179021, invoke, clone, state._function_code(unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_1260____7ad0179021), (state, capture0,))
                value_377 = _roots.keep(value_374(value_373))
                value_378 = _Cell(value_377)
                _stmt_stack[-1].append(value_378)
                value_379 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_367, value_368, value_369, value_370, value_371, value_378)
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell(value_379)
                _stmt_stack[-1].append(value_380)
                value_381 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_366, value_380)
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
                value_382 = local_t2p_l1293_d1227a5353_16
                value_383 = _Cell(value_382)
                _stmt_stack[-1].append(value_383)
                value_384 = _Cell("Component")
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell(3.0)
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell("function Component(props,context,updater){this.props=props;this.context=context;this.refs=emptyObject;this.updater=updater||ReactNoopUpdateQueue}")
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell(True)
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell(True)
                _stmt_stack[-1].append(value_388)
                value_389 = local_t2p_l1322_756a391089_277
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = local_t2p_l1324_4e4b2a8f03_295
                value_392 = _Cell(value_391)
                _stmt_stack[-1].append(value_392)
                def value_393(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_chunk_react_mjs_t2p_call_1717____ec2522da2d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_394 = capture0.get()
                        value_395 = _Cell(value_394)
                        value_396 = capture1.get()
                        value_397 = _Cell(value_396)
                        return value_393(value_395, value_397)
                    return _Function(fn_chunk_react_mjs_t2p_call_1717____ec2522da2d, invoke, clone, state._function_code(fn_chunk_react_mjs_t2p_call_1717____ec2522da2d), (state, capture0, capture1,))
                value_398 = _roots.keep(value_393(value_390, value_392))
                value_399 = _Cell(value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_384, value_385, value_386, value_387, value_388, value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = _Cell(value_400)
                _stmt_stack[-1].append(value_401)
                value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_383, value_401)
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
                value_403 = local_t2p_l1294_54ab7f0ac5_25
                value_404 = _Cell(value_403)
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell("ComponentDummy")
                _stmt_stack[-1].append(value_405)
                value_406 = _Cell(0.0)
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell("function ComponentDummy(){}")
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell(True)
                _stmt_stack[-1].append(value_408)
                value_409 = _Cell(True)
                _stmt_stack[-1].append(value_409)
                def value_410():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_2351____a6899171cb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_410()
                    return _Function(unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_2351____a6899171cb, invoke, clone, state._function_code(unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_2351____a6899171cb), (state, ))
                value_411 = _roots.keep(value_410())
                value_412 = _Cell(value_411)
                _stmt_stack[-1].append(value_412)
                value_413 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_405, value_406, value_407, value_408, value_409, value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = _Cell(value_413)
                _stmt_stack[-1].append(value_414)
                value_415 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_404, value_414)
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
                value_416 = local_t2p_l1295_bfe53dcffb_34
                value_417 = _Cell(value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = _Cell("PureComponent")
                _stmt_stack[-1].append(value_418)
                value_419 = _Cell(3.0)
                _stmt_stack[-1].append(value_419)
                value_420 = _Cell("function PureComponent(props,context,updater){this.props=props;this.context=context;this.refs=emptyObject;this.updater=updater||ReactNoopUpdateQueue}")
                _stmt_stack[-1].append(value_420)
                value_421 = _Cell(True)
                _stmt_stack[-1].append(value_421)
                value_422 = _Cell(True)
                _stmt_stack[-1].append(value_422)
                value_423 = local_t2p_l1322_756a391089_277
                value_424 = _Cell(value_423)
                _stmt_stack[-1].append(value_424)
                value_425 = local_t2p_l1324_4e4b2a8f03_295
                value_426 = _Cell(value_425)
                _stmt_stack[-1].append(value_426)
                def value_427(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_2423____76603aa90d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_428 = capture0.get()
                        value_429 = _Cell(value_428)
                        value_430 = capture1.get()
                        value_431 = _Cell(value_430)
                        return value_427(value_429, value_431)
                    return _Function(unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_2423____76603aa90d, invoke, clone, state._function_code(unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_2423____76603aa90d), (state, capture0, capture1,))
                value_432 = _roots.keep(value_427(value_424, value_426))
                value_433 = _Cell(value_432)
                _stmt_stack[-1].append(value_433)
                value_434 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_418, value_419, value_420, value_421, value_422, value_433)
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell(value_434)
                _stmt_stack[-1].append(value_435)
                value_436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_417, value_435)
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
                value_437 = local_t2p_l1296_9c730cf0af_43
                value_438 = _Cell(value_437)
                _stmt_stack[-1].append(value_438)
                value_439 = _Cell("noop")
                _stmt_stack[-1].append(value_439)
                value_440 = _Cell(0.0)
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell("function noop(){}")
                _stmt_stack[-1].append(value_441)
                value_442 = _Cell(True)
                _stmt_stack[-1].append(value_442)
                value_443 = _Cell(True)
                _stmt_stack[-1].append(value_443)
                def value_444():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a0352038d6de.fn_chunk_react_mjs_t2p_call_2819____0a1ab4d9af(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_444()
                    return _Function(unit_a0352038d6de.fn_chunk_react_mjs_t2p_call_2819____0a1ab4d9af, invoke, clone, state._function_code(unit_a0352038d6de.fn_chunk_react_mjs_t2p_call_2819____0a1ab4d9af), (state, ))
                value_445 = _roots.keep(value_444())
                value_446 = _Cell(value_445)
                _stmt_stack[-1].append(value_446)
                value_447 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_439, value_440, value_441, value_442, value_443, value_446)
                _stmt_stack[-1].append(value_447)
                value_448 = _Cell(value_447)
                _stmt_stack[-1].append(value_448)
                value_449 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_438, value_448)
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
                value_450 = local_t2p_l1297_92a6578337_52
                value_451 = _Cell(value_450)
                _stmt_stack[-1].append(value_451)
                value_452 = _Cell("ReactElement")
                _stmt_stack[-1].append(value_452)
                value_453 = _Cell(3.0)
                _stmt_stack[-1].append(value_453)
                value_454 = _Cell("function ReactElement(type,key,props){var refProp=props.ref;return{$$typeof:REACT_ELEMENT_TYPE,type,key,ref:void 0!==refProp?refProp:null,props}}")
                _stmt_stack[-1].append(value_454)
                value_455 = _Cell(True)
                _stmt_stack[-1].append(value_455)
                value_456 = _Cell(True)
                _stmt_stack[-1].append(value_456)
                value_457 = local_t2p_l1308_189a6aafe6_151
                value_458 = _Cell(value_457)
                _stmt_stack[-1].append(value_458)
                def value_459(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_caee31b77d92.fn_chunk_react_mjs_t2p_call_2938____bd17c31d12(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_460 = capture0.get()
                        value_461 = _Cell(value_460)
                        return value_459(value_461)
                    return _Function(unit_caee31b77d92.fn_chunk_react_mjs_t2p_call_2938____bd17c31d12, invoke, clone, state._function_code(unit_caee31b77d92.fn_chunk_react_mjs_t2p_call_2938____bd17c31d12), (state, capture0,))
                value_462 = _roots.keep(value_459(value_458))
                value_463 = _Cell(value_462)
                _stmt_stack[-1].append(value_463)
                value_464 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_452, value_453, value_454, value_455, value_456, value_463)
                _stmt_stack[-1].append(value_464)
                value_465 = _Cell(value_464)
                _stmt_stack[-1].append(value_465)
                value_466 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_451, value_465)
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
                value_467 = local_t2p_l1298_908198bfe8_61
                value_468 = _Cell(value_467)
                _stmt_stack[-1].append(value_468)
                value_469 = _Cell("cloneAndReplaceKey")
                _stmt_stack[-1].append(value_469)
                value_470 = _Cell(2.0)
                _stmt_stack[-1].append(value_470)
                value_471 = _Cell("function cloneAndReplaceKey(oldElement,newKey){return ReactElement(oldElement.type,newKey,oldElement.props)}")
                _stmt_stack[-1].append(value_471)
                value_472 = _Cell(True)
                _stmt_stack[-1].append(value_472)
                value_473 = _Cell(True)
                _stmt_stack[-1].append(value_473)
                value_474 = local_t2p_l1297_92a6578337_52
                value_475 = _Cell(value_474)
                _stmt_stack[-1].append(value_475)
                def value_476(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_3083____b3a5235bb3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_477 = capture0.get()
                        value_478 = _Cell(value_477)
                        return value_476(value_478)
                    return _Function(unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_3083____b3a5235bb3, invoke, clone, state._function_code(unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_3083____b3a5235bb3), (state, capture0,))
                value_479 = _roots.keep(value_476(value_475))
                value_480 = _Cell(value_479)
                _stmt_stack[-1].append(value_480)
                value_481 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_469, value_470, value_471, value_472, value_473, value_480)
                _stmt_stack[-1].append(value_481)
                value_482 = _Cell(value_481)
                _stmt_stack[-1].append(value_482)
                value_483 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_468, value_482)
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
                value_484 = local_t2p_l1299_edf5fcfe9a_70
                value_485 = _Cell(value_484)
                _stmt_stack[-1].append(value_485)
                value_486 = _Cell("isValidElement")
                _stmt_stack[-1].append(value_486)
                value_487 = _Cell(1.0)
                _stmt_stack[-1].append(value_487)
                value_488 = _Cell("function isValidElement(object){return`object`===typeof object&&null!==object&&object.$$typeof===REACT_ELEMENT_TYPE}")
                _stmt_stack[-1].append(value_488)
                value_489 = _Cell(True)
                _stmt_stack[-1].append(value_489)
                value_490 = _Cell(True)
                _stmt_stack[-1].append(value_490)
                value_491 = local_t2p_l1308_189a6aafe6_151
                value_492 = _Cell(value_491)
                _stmt_stack[-1].append(value_492)
                def value_493(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_e7882a700f67.fn_chunk_react_mjs_t2p_call_3191____e36677ff14(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_494 = capture0.get()
                        value_495 = _Cell(value_494)
                        return value_493(value_495)
                    return _Function(unit_e7882a700f67.fn_chunk_react_mjs_t2p_call_3191____e36677ff14, invoke, clone, state._function_code(unit_e7882a700f67.fn_chunk_react_mjs_t2p_call_3191____e36677ff14), (state, capture0,))
                value_496 = _roots.keep(value_493(value_492))
                value_497 = _Cell(value_496)
                _stmt_stack[-1].append(value_497)
                value_498 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_486, value_487, value_488, value_489, value_490, value_497)
                _stmt_stack[-1].append(value_498)
                value_499 = _Cell(value_498)
                _stmt_stack[-1].append(value_499)
                value_500 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_485, value_499)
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
                value_501 = local_t2p_l1300_e1827f414e_79
                value_502 = _Cell(value_501)
                _stmt_stack[-1].append(value_502)
                value_503 = _Cell("escape")
                _stmt_stack[-1].append(value_503)
                value_504 = _Cell(1.0)
                _stmt_stack[-1].append(value_504)
                value_505 = _Cell("function escape(key){var escaperLookup={\"=\":`=0`,\":\":`=2`};return`$`+key.replace(/[=:]/g,function(match){return escaperLookup[match]})}")
                _stmt_stack[-1].append(value_505)
                value_506 = _Cell(True)
                _stmt_stack[-1].append(value_506)
                value_507 = _Cell(True)
                _stmt_stack[-1].append(value_507)
                def value_508():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_chunk_react_mjs_t2p_call_3307____75fcbd2d0d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_508()
                    return _Function(fn_chunk_react_mjs_t2p_call_3307____75fcbd2d0d, invoke, clone, state._function_code(fn_chunk_react_mjs_t2p_call_3307____75fcbd2d0d), (state, ))
                value_509 = _roots.keep(value_508())
                value_510 = _Cell(value_509)
                _stmt_stack[-1].append(value_510)
                value_511 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_503, value_504, value_505, value_506, value_507, value_510)
                _stmt_stack[-1].append(value_511)
                value_512 = _Cell(value_511)
                _stmt_stack[-1].append(value_512)
                value_513 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_502, value_512)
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
                value_514 = local_t2p_l1301_92099740ff_88
                value_515 = _Cell(value_514)
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell("getElementKey")
                _stmt_stack[-1].append(value_516)
                value_517 = _Cell(2.0)
                _stmt_stack[-1].append(value_517)
                value_518 = _Cell("function getElementKey(element,index){return`object`===typeof element&&null!==element&&null!=element.key?escape(``+element.key):index.toString(36)}")
                _stmt_stack[-1].append(value_518)
                value_519 = _Cell(True)
                _stmt_stack[-1].append(value_519)
                value_520 = _Cell(True)
                _stmt_stack[-1].append(value_520)
                value_521 = local_t2p_l1300_e1827f414e_79
                value_522 = _Cell(value_521)
                _stmt_stack[-1].append(value_522)
                def value_523(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_3480____6cc5df5ae7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_524 = capture0.get()
                        value_525 = _Cell(value_524)
                        return value_523(value_525)
                    return _Function(unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_3480____6cc5df5ae7, invoke, clone, state._function_code(unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_3480____6cc5df5ae7), (state, capture0,))
                value_526 = _roots.keep(value_523(value_522))
                value_527 = _Cell(value_526)
                _stmt_stack[-1].append(value_527)
                value_528 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_516, value_517, value_518, value_519, value_520, value_527)
                _stmt_stack[-1].append(value_528)
                value_529 = _Cell(value_528)
                _stmt_stack[-1].append(value_529)
                value_530 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_515, value_529)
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
                value_531 = local_t2p_l1302_fa0bc6be84_97
                value_532 = _Cell(value_531)
                _stmt_stack[-1].append(value_532)
                value_533 = _Cell("resolveThenable")
                _stmt_stack[-1].append(value_533)
                value_534 = _Cell(1.0)
                _stmt_stack[-1].append(value_534)
                value_535 = _Cell("function resolveThenable(thenable){switch(thenable.status){case`fulfilled`:return thenable.value;case`rejected`:throw thenable.reason;default:switch(`string`===typeof thenable.status?thenable.then(noop,noop):(thenable.status=`pending`,thenable.then(function(fulfilledValue){`pending`===thenable.status&&(thenable.status=`fulfilled`,thenable.value=fulfilledValue)},function(error){`pending`===thenable.status&&(thenable.status=`rejected`,thenable.reason=error)})),thenable.status){case`fulfilled`:return thenable.value;case`rejected`:throw thenable.reason}}throw thenable}")
                _stmt_stack[-1].append(value_535)
                value_536 = _Cell(True)
                _stmt_stack[-1].append(value_536)
                value_537 = _Cell(True)
                _stmt_stack[-1].append(value_537)
                value_538 = local_t2p_l1296_9c730cf0af_43
                value_539 = _Cell(value_538)
                _stmt_stack[-1].append(value_539)
                def value_540(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_3627____747af62f75(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_541 = capture0.get()
                        value_542 = _Cell(value_541)
                        return value_540(value_542)
                    return _Function(unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_3627____747af62f75, invoke, clone, state._function_code(unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_3627____747af62f75), (state, capture0,))
                value_543 = _roots.keep(value_540(value_539))
                value_544 = _Cell(value_543)
                _stmt_stack[-1].append(value_544)
                value_545 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_533, value_534, value_535, value_536, value_537, value_544)
                _stmt_stack[-1].append(value_545)
                value_546 = _Cell(value_545)
                _stmt_stack[-1].append(value_546)
                value_547 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_532, value_546)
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
                value_548 = local_t2p_l1303_885e366366_106
                value_549 = _Cell(value_548)
                _stmt_stack[-1].append(value_549)
                value_550 = _Cell("mapIntoArray")
                _stmt_stack[-1].append(value_550)
                value_551 = _Cell(5.0)
                _stmt_stack[-1].append(value_551)
                value_552 = _Cell("function mapIntoArray(children,array,escapedPrefix,nameSoFar,callback){var type=typeof children;if(`undefined`===type||`boolean`===type)children=null;var invokeCallback=!1;if(null===children)invokeCallback=!0;else switch(type){case`bigint`:case`string`:case`number`:invokeCallback=!0;break;case`object`:switch(children.$$typeof){case REACT_ELEMENT_TYPE:case REACT_PORTAL_TYPE:invokeCallback=!0;break;case REACT_LAZY_TYPE:return invokeCallback=children._init,mapIntoArray(invokeCallback(children._payload),array,escapedPrefix,nameSoFar,callback)}}if(invokeCallback)return callback=callback(children),invokeCallback=``===nameSoFar?`.`+getElementKey(children,0):nameSoFar,isArrayImpl(callback)?(escapedPrefix=``,null!=invokeCallback&&(escapedPrefix=invokeCallback.replace(userProvidedKeyEscapeRegex,`$&/`)+`/`),mapIntoArray(callback,array,escapedPrefix,``,function(c){return c})):null!=callback&&(isValidElement(callback)&&(callback=cloneAndReplaceKey(callback,escapedPrefix+(null==callback.key||children&&children.key===callback.key?``:(``+callback.key).replace(userProvidedKeyEscapeRegex,`$&/`)+`/`)+invokeCallback)),array.push(callback)),1;invokeCallback=0;var nextNamePrefix=``===nameSoFar?`.`:nameSoFar+`:`;if(isArrayImpl(children))for(var i=0;i<children.length;i++)nameSoFar=children[i],type=nextNamePrefix+getElementKey(nameSoFar,i),invokeCallback+=mapIntoArray(nameSoFar,array,escapedPrefix,type,callback);else if(i=getIteratorFn(children),`function`===typeof i)for(children=i.call(children),i=0;!(nameSoFar=children.next()).done;)nameSoFar=nameSoFar.value,type=nextNamePrefix+getElementKey(nameSoFar,i++),invokeCallback+=mapIntoArray(nameSoFar,array,escapedPrefix,type,callback);else if(`object`===type){if(`function`===typeof children.then)return mapIntoArray(resolveThenable(children),array,escapedPrefix,nameSoFar,callback);array=String(children);throw Error(`Objects are not valid as a React child (found: `+(`[object Object]`===array?`object with keys {`+Object.keys(children).join(`, `)+`}`:array)+`). If you meant to render a collection of children, use an array instead.`)}return invokeCallback}")
                _stmt_stack[-1].append(value_552)
                value_553 = _Cell(True)
                _stmt_stack[-1].append(value_553)
                value_554 = _Cell(True)
                _stmt_stack[-1].append(value_554)
                value_555 = local_t2p_l1308_189a6aafe6_151
                value_556 = _Cell(value_555)
                _stmt_stack[-1].append(value_556)
                value_557 = local_t2p_l1309_270e541cf8_160
                value_558 = _Cell(value_557)
                _stmt_stack[-1].append(value_558)
                value_559 = local_t2p_l1318_7602cd944c_241
                value_560 = _Cell(value_559)
                _stmt_stack[-1].append(value_560)
                value_561 = local_t2p_l1292_b7f473c893_7
                value_562 = _Cell(value_561)
                _stmt_stack[-1].append(value_562)
                value_563 = local_t2p_l1326_d8536add1b_313
                value_564 = _Cell(value_563)
                _stmt_stack[-1].append(value_564)
                value_565 = local_t2p_l1298_908198bfe8_61
                value_566 = _Cell(value_565)
                _stmt_stack[-1].append(value_566)
                value_567 = local_t2p_l1299_edf5fcfe9a_70
                value_568 = _Cell(value_567)
                _stmt_stack[-1].append(value_568)
                value_569 = local_t2p_l1329_27b9b079a7_340
                value_570 = _Cell(value_569)
                _stmt_stack[-1].append(value_570)
                value_571 = local_t2p_l1301_92099740ff_88
                value_572 = _Cell(value_571)
                _stmt_stack[-1].append(value_572)
                value_573 = local_t2p_l1302_fa0bc6be84_97
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = local_t2p_l1303_885e366366_106
                value_576 = _Cell(value_575)
                _stmt_stack[-1].append(value_576)
                def value_577(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11, argument12, argument13, argument14):
                        return unit_448534836553.fn_chunk_react_mjs_t2p_call_4198____9027274966(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11), _Cell(argument12), _Cell(argument13), _Cell(argument14))
                    def clone():
                        value_578 = capture0.get()
                        value_579 = _Cell(value_578)
                        value_580 = capture1.get()
                        value_581 = _Cell(value_580)
                        value_582 = capture2.get()
                        value_583 = _Cell(value_582)
                        value_584 = capture3.get()
                        value_585 = _Cell(value_584)
                        value_586 = capture4.get()
                        value_587 = _Cell(value_586)
                        value_588 = capture5.get()
                        value_589 = _Cell(value_588)
                        value_590 = capture6.get()
                        value_591 = _Cell(value_590)
                        value_592 = capture7.get()
                        value_593 = _Cell(value_592)
                        value_594 = capture8.get()
                        value_595 = _Cell(value_594)
                        value_596 = capture9.get()
                        value_597 = _Cell(value_596)
                        value_598 = capture10.get()
                        value_599 = _Cell(value_598)
                        return value_577(value_579, value_581, value_583, value_585, value_587, value_589, value_591, value_593, value_595, value_597, value_599)
                    return _Function(unit_448534836553.fn_chunk_react_mjs_t2p_call_4198____9027274966, invoke, clone, state._function_code(unit_448534836553.fn_chunk_react_mjs_t2p_call_4198____9027274966), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_600 = _roots.keep(value_577(value_556, value_558, value_560, value_562, value_564, value_566, value_568, value_570, value_572, value_574, value_576))
                value_601 = _Cell(value_600)
                _stmt_stack[-1].append(value_601)
                value_602 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_550, value_551, value_552, value_553, value_554, value_601)
                _stmt_stack[-1].append(value_602)
                value_603 = _Cell(value_602)
                _stmt_stack[-1].append(value_603)
                value_604 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_549, value_603)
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
                value_605 = local_t2p_l1304_72c49bd72d_115
                value_606 = _Cell(value_605)
                _stmt_stack[-1].append(value_606)
                value_607 = _Cell("mapChildren")
                _stmt_stack[-1].append(value_607)
                value_608 = _Cell(3.0)
                _stmt_stack[-1].append(value_608)
                value_609 = _Cell("function mapChildren(children,func,context){if(null==children)return children;var result=[],count=0;mapIntoArray(children,result,``,``,function(child){return func.call(context,child,count++)});return result}")
                _stmt_stack[-1].append(value_609)
                value_610 = _Cell(True)
                _stmt_stack[-1].append(value_610)
                value_611 = _Cell(True)
                _stmt_stack[-1].append(value_611)
                value_612 = local_t2p_l1303_885e366366_106
                value_613 = _Cell(value_612)
                _stmt_stack[-1].append(value_613)
                def value_614(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_83e8e62558a4.fn_chunk_react_mjs_t2p_call_6307____779d7edca9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_615 = capture0.get()
                        value_616 = _Cell(value_615)
                        return value_614(value_616)
                    return _Function(unit_83e8e62558a4.fn_chunk_react_mjs_t2p_call_6307____779d7edca9, invoke, clone, state._function_code(unit_83e8e62558a4.fn_chunk_react_mjs_t2p_call_6307____779d7edca9), (state, capture0,))
                value_617 = _roots.keep(value_614(value_613))
                value_618 = _Cell(value_617)
                _stmt_stack[-1].append(value_618)
                value_619 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_607, value_608, value_609, value_610, value_611, value_618)
                _stmt_stack[-1].append(value_619)
                value_620 = _Cell(value_619)
                _stmt_stack[-1].append(value_620)
                value_621 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_606, value_620)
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
                value_622 = local_t2p_l1305_e2e8581b30_124
                value_623 = _Cell(value_622)
                _stmt_stack[-1].append(value_623)
                value_624 = _Cell("lazyInitializer")
                _stmt_stack[-1].append(value_624)
                value_625 = _Cell(1.0)
                _stmt_stack[-1].append(value_625)
                value_626 = _Cell("function lazyInitializer(payload){if(-1===payload._status){var ctor=payload._result,thenable=ctor();thenable.then(function(moduleObject){if(0===payload._status||-1===payload._status)payload._status=1,payload._result=moduleObject,void 0===thenable.status&&(thenable.status=`fulfilled`,thenable.value=moduleObject)},function(error){if(0===payload._status||-1===payload._status)payload._status=2,payload._result=error,void 0===thenable.status&&(thenable.status=`rejected`,thenable.reason=error)});-1===payload._status&&(payload._status=0,payload._result=thenable)}if(1===payload._status)return payload._result.default;throw payload._result}")
                _stmt_stack[-1].append(value_626)
                value_627 = _Cell(True)
                _stmt_stack[-1].append(value_627)
                value_628 = _Cell(True)
                _stmt_stack[-1].append(value_628)
                def value_629():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_6514____dc423bbe72(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_629()
                    return _Function(unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_6514____dc423bbe72, invoke, clone, state._function_code(unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_6514____dc423bbe72), (state, ))
                value_630 = _roots.keep(value_629())
                value_631 = _Cell(value_630)
                _stmt_stack[-1].append(value_631)
                value_632 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_624, value_625, value_626, value_627, value_628, value_631)
                _stmt_stack[-1].append(value_632)
                value_633 = _Cell(value_632)
                _stmt_stack[-1].append(value_633)
                value_634 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_623, value_633)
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
                value_635 = local_t2p_l1306_3a991e7162_133
                value_636 = _Cell(value_635)
                _stmt_stack[-1].append(value_636)
                value_637 = _Cell("startTransition")
                _stmt_stack[-1].append(value_637)
                value_638 = _Cell(1.0)
                _stmt_stack[-1].append(value_638)
                value_639 = _Cell("function startTransition(scope){var prevTransition=ReactSharedInternals.T,currentTransition={};currentTransition.types=null!==prevTransition?prevTransition.types:null;ReactSharedInternals.T=currentTransition;try{var returnValue=scope(),onStartTransitionFinish=ReactSharedInternals.S;null!==onStartTransitionFinish&&onStartTransitionFinish(currentTransition,returnValue);`object`===typeof returnValue&&null!==returnValue&&`function`===typeof returnValue.then&&returnValue.then(noop,reportGlobalError)}catch(error){reportGlobalError(error)}finally{null!==prevTransition&&null!==currentTransition.types&&(prevTransition.types=currentTransition.types),ReactSharedInternals.T=prevTransition}}")
                _stmt_stack[-1].append(value_639)
                value_640 = _Cell(True)
                _stmt_stack[-1].append(value_640)
                value_641 = _Cell(True)
                _stmt_stack[-1].append(value_641)
                value_642 = local_t2p_l1296_9c730cf0af_43
                value_643 = _Cell(value_642)
                _stmt_stack[-1].append(value_643)
                value_644 = local_t2p_l1327_535037eea0_322
                value_645 = _Cell(value_644)
                _stmt_stack[-1].append(value_645)
                value_646 = local_t2p_l1330_c9453930cf_349
                value_647 = _Cell(value_646)
                _stmt_stack[-1].append(value_647)
                def value_648(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_7667____bf70ecb989(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_649 = capture0.get()
                        value_650 = _Cell(value_649)
                        value_651 = capture1.get()
                        value_652 = _Cell(value_651)
                        value_653 = capture2.get()
                        value_654 = _Cell(value_653)
                        return value_648(value_650, value_652, value_654)
                    return _Function(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_7667____bf70ecb989, invoke, clone, state._function_code(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_7667____bf70ecb989), (state, capture0, capture1, capture2,))
                value_655 = _roots.keep(value_648(value_643, value_645, value_647))
                value_656 = _Cell(value_655)
                _stmt_stack[-1].append(value_656)
                value_657 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_637, value_638, value_639, value_640, value_641, value_656)
                _stmt_stack[-1].append(value_657)
                value_658 = _Cell(value_657)
                _stmt_stack[-1].append(value_658)
                value_659 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_636, value_658)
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
                value_660 = local_t2p_l1307_19d812566a_142
                value_661 = _Cell(value_660)
                _stmt_stack[-1].append(value_661)
                value_662 = _Cell("addTransitionType")
                _stmt_stack[-1].append(value_662)
                value_663 = _Cell(1.0)
                _stmt_stack[-1].append(value_663)
                value_664 = _Cell("function addTransitionType(type){var transition=ReactSharedInternals.T;if(null!==transition){var transitionTypes=transition.types;null===transitionTypes?transition.types=[type]:-1===transitionTypes.indexOf(type)&&transitionTypes.push(type)}else startTransition(addTransitionType.bind(null,type))}")
                _stmt_stack[-1].append(value_664)
                value_665 = _Cell(True)
                _stmt_stack[-1].append(value_665)
                value_666 = _Cell(True)
                _stmt_stack[-1].append(value_666)
                value_667 = local_t2p_l1327_535037eea0_322
                value_668 = _Cell(value_667)
                _stmt_stack[-1].append(value_668)
                value_669 = local_t2p_l1306_3a991e7162_133
                value_670 = _Cell(value_669)
                _stmt_stack[-1].append(value_670)
                value_671 = local_t2p_l1307_19d812566a_142
                value_672 = _Cell(value_671)
                _stmt_stack[-1].append(value_672)
                def value_673(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_8354____cdb7f208a2(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_674 = capture0.get()
                        value_675 = _Cell(value_674)
                        value_676 = capture1.get()
                        value_677 = _Cell(value_676)
                        value_678 = capture2.get()
                        value_679 = _Cell(value_678)
                        return value_673(value_675, value_677, value_679)
                    return _Function(unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_8354____cdb7f208a2, invoke, clone, state._function_code(unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_8354____cdb7f208a2), (state, capture0, capture1, capture2,))
                value_680 = _roots.keep(value_673(value_668, value_670, value_672))
                value_681 = _Cell(value_680)
                _stmt_stack[-1].append(value_681)
                value_682 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_662, value_663, value_664, value_665, value_666, value_681)
                _stmt_stack[-1].append(value_682)
                value_683 = _Cell(value_682)
                _stmt_stack[-1].append(value_683)
                value_684 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_661, value_683)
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
                value_685 = local_t2p_l1308_189a6aafe6_151
                value_686 = _Cell(value_685)
                _stmt_stack[-1].append(value_686)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_687 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_687)
                        value_688 = _Cell(True)
                        _stmt_stack[-1].append(value_688)
                        value_689 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_687, value_688)
                        _stmt_stack[-1].append(value_689)
                        local_t2p_l1332_d3a753b02b_689 = value_689
                        _roots.scopes[-1].append(local_t2p_l1332_d3a753b02b_689)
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
                        value_691 = local_t2p_l1332_d3a753b02b_689
                        value_692 = _Cell(value_691)
                        _stmt_stack[-1].append(value_692)
                        value_693 = "for"
                        value_694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_693,))
                        _stmt_stack[-1].append(value_694)
                        value_695 = _Cell(value_694)
                        _stmt_stack[-1].append(value_695)
                        value_696 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_692, value_695)
                        _stmt_stack[-1].append(value_696)
                        local_t2p_l1333_9295fcca58_696 = value_696
                        _roots.scopes[-1].append(local_t2p_l1333_9295fcca58_696)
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
                        value_698 = local_t2p_l1332_d3a753b02b_689
                        value_699 = _Cell(value_698)
                        _stmt_stack[-1].append(value_699)
                        value_700 = local_t2p_l1333_9295fcca58_696
                        value_701 = _Cell(value_700)
                        _stmt_stack[-1].append(value_701)
                        value_702 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_699, value_701)
                        _stmt_stack[-1].append(value_702)
                        local_t2p_l1334_c303ee934b_702 = value_702
                        _roots.scopes[-1].append(local_t2p_l1334_c303ee934b_702)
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
                    value_704 = local_t2p_l1334_c303ee934b_702
                    value_705 = _Cell(value_704)
                    _stmt_stack[-1].append(value_705)
                    value_706 = local_t2p_l1332_d3a753b02b_689
                    value_707 = _Cell(value_706)
                    _stmt_stack[-1].append(value_707)
                    value_708 = local_t2p_l1333_9295fcca58_696
                    value_709 = _Cell(value_708)
                    _stmt_stack[-1].append(value_709)
                    with _roots.heap.scope_context:
                        try:
                            value_710 = "react.transitional.element"
                            value_711 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_710,))
                            value_712 = _Cell(value_711)
                            value_713 = _Vector([value_712], 1)
                            local_t2p_l1335_3202cb875a_713 = _roots.bind(_Cell(value_713))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_715 = _roots.keep(local_t2p_l1335_3202cb875a_713)
                        value_716 = value_715
                    value_717 = _Cell(value_716)
                    _stmt_stack[-1].append(value_717)
                    value_718 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_705, value_707, value_709, value_717)
                    _stmt_stack[-1].append(value_718)
                    value_719 = value_718
                value_720 = _Cell(value_719)
                _stmt_stack[-1].append(value_720)
                value_721 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_686, value_720)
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
                value_722 = local_t2p_l1309_270e541cf8_160
                value_723 = _Cell(value_722)
                _stmt_stack[-1].append(value_723)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_724 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_724)
                        value_725 = _Cell(True)
                        _stmt_stack[-1].append(value_725)
                        value_726 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_724, value_725)
                        _stmt_stack[-1].append(value_726)
                        local_t2p_l1336_2c2947d66e_726 = value_726
                        _roots.scopes[-1].append(local_t2p_l1336_2c2947d66e_726)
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
                        value_728 = local_t2p_l1336_2c2947d66e_726
                        value_729 = _Cell(value_728)
                        _stmt_stack[-1].append(value_729)
                        value_730 = "for"
                        value_731 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_730,))
                        _stmt_stack[-1].append(value_731)
                        value_732 = _Cell(value_731)
                        _stmt_stack[-1].append(value_732)
                        value_733 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_729, value_732)
                        _stmt_stack[-1].append(value_733)
                        local_t2p_l1337_2c99b6794c_733 = value_733
                        _roots.scopes[-1].append(local_t2p_l1337_2c99b6794c_733)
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
                        value_735 = local_t2p_l1336_2c2947d66e_726
                        value_736 = _Cell(value_735)
                        _stmt_stack[-1].append(value_736)
                        value_737 = local_t2p_l1337_2c99b6794c_733
                        value_738 = _Cell(value_737)
                        _stmt_stack[-1].append(value_738)
                        value_739 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_736, value_738)
                        _stmt_stack[-1].append(value_739)
                        local_t2p_l1338_7ba322e636_739 = value_739
                        _roots.scopes[-1].append(local_t2p_l1338_7ba322e636_739)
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
                    value_741 = local_t2p_l1338_7ba322e636_739
                    value_742 = _Cell(value_741)
                    _stmt_stack[-1].append(value_742)
                    value_743 = local_t2p_l1336_2c2947d66e_726
                    value_744 = _Cell(value_743)
                    _stmt_stack[-1].append(value_744)
                    value_745 = local_t2p_l1337_2c99b6794c_733
                    value_746 = _Cell(value_745)
                    _stmt_stack[-1].append(value_746)
                    with _roots.heap.scope_context:
                        try:
                            value_747 = "react.portal"
                            value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_747,))
                            value_749 = _Cell(value_748)
                            value_750 = _Vector([value_749], 1)
                            local_t2p_l1339_d829d05837_750 = _roots.bind(_Cell(value_750))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_752 = _roots.keep(local_t2p_l1339_d829d05837_750)
                        value_753 = value_752
                    value_754 = _Cell(value_753)
                    _stmt_stack[-1].append(value_754)
                    value_755 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_742, value_744, value_746, value_754)
                    _stmt_stack[-1].append(value_755)
                    value_756 = value_755
                value_757 = _Cell(value_756)
                _stmt_stack[-1].append(value_757)
                value_758 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_723, value_757)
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
                value_759 = local_t2p_l1310_3613d8cd44_169
                value_760 = _Cell(value_759)
                _stmt_stack[-1].append(value_760)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_761 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_761)
                        value_762 = _Cell(True)
                        _stmt_stack[-1].append(value_762)
                        value_763 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_761, value_762)
                        _stmt_stack[-1].append(value_763)
                        local_t2p_l1340_856eb1152f_763 = value_763
                        _roots.scopes[-1].append(local_t2p_l1340_856eb1152f_763)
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
                        value_765 = local_t2p_l1340_856eb1152f_763
                        value_766 = _Cell(value_765)
                        _stmt_stack[-1].append(value_766)
                        value_767 = "for"
                        value_768 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_767,))
                        _stmt_stack[-1].append(value_768)
                        value_769 = _Cell(value_768)
                        _stmt_stack[-1].append(value_769)
                        value_770 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_766, value_769)
                        _stmt_stack[-1].append(value_770)
                        local_t2p_l1341_bd7abc058d_770 = value_770
                        _roots.scopes[-1].append(local_t2p_l1341_bd7abc058d_770)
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
                        value_772 = local_t2p_l1340_856eb1152f_763
                        value_773 = _Cell(value_772)
                        _stmt_stack[-1].append(value_773)
                        value_774 = local_t2p_l1341_bd7abc058d_770
                        value_775 = _Cell(value_774)
                        _stmt_stack[-1].append(value_775)
                        value_776 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_773, value_775)
                        _stmt_stack[-1].append(value_776)
                        local_t2p_l1342_ce08cb95c6_776 = value_776
                        _roots.scopes[-1].append(local_t2p_l1342_ce08cb95c6_776)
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
                    value_778 = local_t2p_l1342_ce08cb95c6_776
                    value_779 = _Cell(value_778)
                    _stmt_stack[-1].append(value_779)
                    value_780 = local_t2p_l1340_856eb1152f_763
                    value_781 = _Cell(value_780)
                    _stmt_stack[-1].append(value_781)
                    value_782 = local_t2p_l1341_bd7abc058d_770
                    value_783 = _Cell(value_782)
                    _stmt_stack[-1].append(value_783)
                    with _roots.heap.scope_context:
                        try:
                            value_784 = "react.fragment"
                            value_785 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_784,))
                            value_786 = _Cell(value_785)
                            value_787 = _Vector([value_786], 1)
                            local_t2p_l1343_5f626a2bcc_787 = _roots.bind(_Cell(value_787))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_789 = _roots.keep(local_t2p_l1343_5f626a2bcc_787)
                        value_790 = value_789
                    value_791 = _Cell(value_790)
                    _stmt_stack[-1].append(value_791)
                    value_792 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_779, value_781, value_783, value_791)
                    _stmt_stack[-1].append(value_792)
                    value_793 = value_792
                value_794 = _Cell(value_793)
                _stmt_stack[-1].append(value_794)
                value_795 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_760, value_794)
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
                value_796 = local_t2p_l1311_97e8d11cca_178
                value_797 = _Cell(value_796)
                _stmt_stack[-1].append(value_797)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_798 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_798)
                        value_799 = _Cell(True)
                        _stmt_stack[-1].append(value_799)
                        value_800 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_798, value_799)
                        _stmt_stack[-1].append(value_800)
                        local_t2p_l1344_a1f778db97_800 = value_800
                        _roots.scopes[-1].append(local_t2p_l1344_a1f778db97_800)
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
                        value_802 = local_t2p_l1344_a1f778db97_800
                        value_803 = _Cell(value_802)
                        _stmt_stack[-1].append(value_803)
                        value_804 = "for"
                        value_805 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_804,))
                        _stmt_stack[-1].append(value_805)
                        value_806 = _Cell(value_805)
                        _stmt_stack[-1].append(value_806)
                        value_807 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_803, value_806)
                        _stmt_stack[-1].append(value_807)
                        local_t2p_l1345_5857ac74f1_807 = value_807
                        _roots.scopes[-1].append(local_t2p_l1345_5857ac74f1_807)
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
                        value_809 = local_t2p_l1344_a1f778db97_800
                        value_810 = _Cell(value_809)
                        _stmt_stack[-1].append(value_810)
                        value_811 = local_t2p_l1345_5857ac74f1_807
                        value_812 = _Cell(value_811)
                        _stmt_stack[-1].append(value_812)
                        value_813 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_810, value_812)
                        _stmt_stack[-1].append(value_813)
                        local_t2p_l1346_ad29a86e6d_813 = value_813
                        _roots.scopes[-1].append(local_t2p_l1346_ad29a86e6d_813)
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
                    value_815 = local_t2p_l1346_ad29a86e6d_813
                    value_816 = _Cell(value_815)
                    _stmt_stack[-1].append(value_816)
                    value_817 = local_t2p_l1344_a1f778db97_800
                    value_818 = _Cell(value_817)
                    _stmt_stack[-1].append(value_818)
                    value_819 = local_t2p_l1345_5857ac74f1_807
                    value_820 = _Cell(value_819)
                    _stmt_stack[-1].append(value_820)
                    with _roots.heap.scope_context:
                        try:
                            value_821 = "react.strict_mode"
                            value_822 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_821,))
                            value_823 = _Cell(value_822)
                            value_824 = _Vector([value_823], 1)
                            local_t2p_l1347_9a48aa4f2f_824 = _roots.bind(_Cell(value_824))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_826 = _roots.keep(local_t2p_l1347_9a48aa4f2f_824)
                        value_827 = value_826
                    value_828 = _Cell(value_827)
                    _stmt_stack[-1].append(value_828)
                    value_829 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_816, value_818, value_820, value_828)
                    _stmt_stack[-1].append(value_829)
                    value_830 = value_829
                value_831 = _Cell(value_830)
                _stmt_stack[-1].append(value_831)
                value_832 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_797, value_831)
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
                value_833 = local_t2p_l1312_27ee713011_187
                value_834 = _Cell(value_833)
                _stmt_stack[-1].append(value_834)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_835 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_835)
                        value_836 = _Cell(True)
                        _stmt_stack[-1].append(value_836)
                        value_837 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_835, value_836)
                        _stmt_stack[-1].append(value_837)
                        local_t2p_l1348_742556e8e3_837 = value_837
                        _roots.scopes[-1].append(local_t2p_l1348_742556e8e3_837)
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
                        value_839 = local_t2p_l1348_742556e8e3_837
                        value_840 = _Cell(value_839)
                        _stmt_stack[-1].append(value_840)
                        value_841 = "for"
                        value_842 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_841,))
                        _stmt_stack[-1].append(value_842)
                        value_843 = _Cell(value_842)
                        _stmt_stack[-1].append(value_843)
                        value_844 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_840, value_843)
                        _stmt_stack[-1].append(value_844)
                        local_t2p_l1349_ff749b0420_844 = value_844
                        _roots.scopes[-1].append(local_t2p_l1349_ff749b0420_844)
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
                        value_846 = local_t2p_l1348_742556e8e3_837
                        value_847 = _Cell(value_846)
                        _stmt_stack[-1].append(value_847)
                        value_848 = local_t2p_l1349_ff749b0420_844
                        value_849 = _Cell(value_848)
                        _stmt_stack[-1].append(value_849)
                        value_850 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_847, value_849)
                        _stmt_stack[-1].append(value_850)
                        local_t2p_l1350_ddfdc68450_850 = value_850
                        _roots.scopes[-1].append(local_t2p_l1350_ddfdc68450_850)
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
                    value_852 = local_t2p_l1350_ddfdc68450_850
                    value_853 = _Cell(value_852)
                    _stmt_stack[-1].append(value_853)
                    value_854 = local_t2p_l1348_742556e8e3_837
                    value_855 = _Cell(value_854)
                    _stmt_stack[-1].append(value_855)
                    value_856 = local_t2p_l1349_ff749b0420_844
                    value_857 = _Cell(value_856)
                    _stmt_stack[-1].append(value_857)
                    with _roots.heap.scope_context:
                        try:
                            value_858 = "react.profiler"
                            value_859 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_858,))
                            value_860 = _Cell(value_859)
                            value_861 = _Vector([value_860], 1)
                            local_t2p_l1351_23c3010850_861 = _roots.bind(_Cell(value_861))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_863 = _roots.keep(local_t2p_l1351_23c3010850_861)
                        value_864 = value_863
                    value_865 = _Cell(value_864)
                    _stmt_stack[-1].append(value_865)
                    value_866 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_853, value_855, value_857, value_865)
                    _stmt_stack[-1].append(value_866)
                    value_867 = value_866
                value_868 = _Cell(value_867)
                _stmt_stack[-1].append(value_868)
                value_869 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_834, value_868)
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
                value_870 = local_t2p_l1313_2e9ecc8816_196
                value_871 = _Cell(value_870)
                _stmt_stack[-1].append(value_871)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_872 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_872)
                        value_873 = _Cell(True)
                        _stmt_stack[-1].append(value_873)
                        value_874 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_872, value_873)
                        _stmt_stack[-1].append(value_874)
                        local_t2p_l1352_e7558644dc_874 = value_874
                        _roots.scopes[-1].append(local_t2p_l1352_e7558644dc_874)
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
                        value_876 = local_t2p_l1352_e7558644dc_874
                        value_877 = _Cell(value_876)
                        _stmt_stack[-1].append(value_877)
                        value_878 = "for"
                        value_879 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_878,))
                        _stmt_stack[-1].append(value_879)
                        value_880 = _Cell(value_879)
                        _stmt_stack[-1].append(value_880)
                        value_881 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_877, value_880)
                        _stmt_stack[-1].append(value_881)
                        local_t2p_l1353_bd557e7b70_881 = value_881
                        _roots.scopes[-1].append(local_t2p_l1353_bd557e7b70_881)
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
                        value_883 = local_t2p_l1352_e7558644dc_874
                        value_884 = _Cell(value_883)
                        _stmt_stack[-1].append(value_884)
                        value_885 = local_t2p_l1353_bd557e7b70_881
                        value_886 = _Cell(value_885)
                        _stmt_stack[-1].append(value_886)
                        value_887 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_884, value_886)
                        _stmt_stack[-1].append(value_887)
                        local_t2p_l1354_a2d2b0bb8e_887 = value_887
                        _roots.scopes[-1].append(local_t2p_l1354_a2d2b0bb8e_887)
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
                    value_889 = local_t2p_l1354_a2d2b0bb8e_887
                    value_890 = _Cell(value_889)
                    _stmt_stack[-1].append(value_890)
                    value_891 = local_t2p_l1352_e7558644dc_874
                    value_892 = _Cell(value_891)
                    _stmt_stack[-1].append(value_892)
                    value_893 = local_t2p_l1353_bd557e7b70_881
                    value_894 = _Cell(value_893)
                    _stmt_stack[-1].append(value_894)
                    with _roots.heap.scope_context:
                        try:
                            value_895 = "react.consumer"
                            value_896 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_895,))
                            value_897 = _Cell(value_896)
                            value_898 = _Vector([value_897], 1)
                            local_t2p_l1355_cc238665f7_898 = _roots.bind(_Cell(value_898))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_900 = _roots.keep(local_t2p_l1355_cc238665f7_898)
                        value_901 = value_900
                    value_902 = _Cell(value_901)
                    _stmt_stack[-1].append(value_902)
                    value_903 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_890, value_892, value_894, value_902)
                    _stmt_stack[-1].append(value_903)
                    value_904 = value_903
                value_905 = _Cell(value_904)
                _stmt_stack[-1].append(value_905)
                value_906 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_871, value_905)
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
                value_907 = local_t2p_l1314_037bf3f312_205
                value_908 = _Cell(value_907)
                _stmt_stack[-1].append(value_908)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_909 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_909)
                        value_910 = _Cell(True)
                        _stmt_stack[-1].append(value_910)
                        value_911 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_909, value_910)
                        _stmt_stack[-1].append(value_911)
                        local_t2p_l1356_f950d85c5f_911 = value_911
                        _roots.scopes[-1].append(local_t2p_l1356_f950d85c5f_911)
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
                        value_913 = local_t2p_l1356_f950d85c5f_911
                        value_914 = _Cell(value_913)
                        _stmt_stack[-1].append(value_914)
                        value_915 = "for"
                        value_916 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_915,))
                        _stmt_stack[-1].append(value_916)
                        value_917 = _Cell(value_916)
                        _stmt_stack[-1].append(value_917)
                        value_918 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_914, value_917)
                        _stmt_stack[-1].append(value_918)
                        local_t2p_l1357_64ca0be185_918 = value_918
                        _roots.scopes[-1].append(local_t2p_l1357_64ca0be185_918)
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
                        value_920 = local_t2p_l1356_f950d85c5f_911
                        value_921 = _Cell(value_920)
                        _stmt_stack[-1].append(value_921)
                        value_922 = local_t2p_l1357_64ca0be185_918
                        value_923 = _Cell(value_922)
                        _stmt_stack[-1].append(value_923)
                        value_924 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_921, value_923)
                        _stmt_stack[-1].append(value_924)
                        local_t2p_l1358_38189c236d_924 = value_924
                        _roots.scopes[-1].append(local_t2p_l1358_38189c236d_924)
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
                    value_926 = local_t2p_l1358_38189c236d_924
                    value_927 = _Cell(value_926)
                    _stmt_stack[-1].append(value_927)
                    value_928 = local_t2p_l1356_f950d85c5f_911
                    value_929 = _Cell(value_928)
                    _stmt_stack[-1].append(value_929)
                    value_930 = local_t2p_l1357_64ca0be185_918
                    value_931 = _Cell(value_930)
                    _stmt_stack[-1].append(value_931)
                    with _roots.heap.scope_context:
                        try:
                            value_932 = "react.context"
                            value_933 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_932,))
                            value_934 = _Cell(value_933)
                            value_935 = _Vector([value_934], 1)
                            local_t2p_l1359_dba9e304f4_935 = _roots.bind(_Cell(value_935))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_937 = _roots.keep(local_t2p_l1359_dba9e304f4_935)
                        value_938 = value_937
                    value_939 = _Cell(value_938)
                    _stmt_stack[-1].append(value_939)
                    value_940 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_927, value_929, value_931, value_939)
                    _stmt_stack[-1].append(value_940)
                    value_941 = value_940
                value_942 = _Cell(value_941)
                _stmt_stack[-1].append(value_942)
                value_943 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_908, value_942)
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
                value_944 = local_t2p_l1315_6d85839cc5_214
                value_945 = _Cell(value_944)
                _stmt_stack[-1].append(value_945)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_946 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_946)
                        value_947 = _Cell(True)
                        _stmt_stack[-1].append(value_947)
                        value_948 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_946, value_947)
                        _stmt_stack[-1].append(value_948)
                        local_t2p_l1360_d60e91241d_948 = value_948
                        _roots.scopes[-1].append(local_t2p_l1360_d60e91241d_948)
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
                        value_950 = local_t2p_l1360_d60e91241d_948
                        value_951 = _Cell(value_950)
                        _stmt_stack[-1].append(value_951)
                        value_952 = "for"
                        value_953 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_952,))
                        _stmt_stack[-1].append(value_953)
                        value_954 = _Cell(value_953)
                        _stmt_stack[-1].append(value_954)
                        value_955 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_951, value_954)
                        _stmt_stack[-1].append(value_955)
                        local_t2p_l1361_81e2d0bbaa_955 = value_955
                        _roots.scopes[-1].append(local_t2p_l1361_81e2d0bbaa_955)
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
                        value_957 = local_t2p_l1360_d60e91241d_948
                        value_958 = _Cell(value_957)
                        _stmt_stack[-1].append(value_958)
                        value_959 = local_t2p_l1361_81e2d0bbaa_955
                        value_960 = _Cell(value_959)
                        _stmt_stack[-1].append(value_960)
                        value_961 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_958, value_960)
                        _stmt_stack[-1].append(value_961)
                        local_t2p_l1362_19ec6714a5_961 = value_961
                        _roots.scopes[-1].append(local_t2p_l1362_19ec6714a5_961)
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
                    value_963 = local_t2p_l1362_19ec6714a5_961
                    value_964 = _Cell(value_963)
                    _stmt_stack[-1].append(value_964)
                    value_965 = local_t2p_l1360_d60e91241d_948
                    value_966 = _Cell(value_965)
                    _stmt_stack[-1].append(value_966)
                    value_967 = local_t2p_l1361_81e2d0bbaa_955
                    value_968 = _Cell(value_967)
                    _stmt_stack[-1].append(value_968)
                    with _roots.heap.scope_context:
                        try:
                            value_969 = "react.forward_ref"
                            value_970 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_969,))
                            value_971 = _Cell(value_970)
                            value_972 = _Vector([value_971], 1)
                            local_t2p_l1363_a1cdd80621_972 = _roots.bind(_Cell(value_972))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_974 = _roots.keep(local_t2p_l1363_a1cdd80621_972)
                        value_975 = value_974
                    value_976 = _Cell(value_975)
                    _stmt_stack[-1].append(value_976)
                    value_977 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_964, value_966, value_968, value_976)
                    _stmt_stack[-1].append(value_977)
                    value_978 = value_977
                value_979 = _Cell(value_978)
                _stmt_stack[-1].append(value_979)
                value_980 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_945, value_979)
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
                value_981 = local_t2p_l1316_94b83c0777_223
                value_982 = _Cell(value_981)
                _stmt_stack[-1].append(value_982)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_983 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_983)
                        value_984 = _Cell(True)
                        _stmt_stack[-1].append(value_984)
                        value_985 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_983, value_984)
                        _stmt_stack[-1].append(value_985)
                        local_t2p_l1364_02d590daf2_985 = value_985
                        _roots.scopes[-1].append(local_t2p_l1364_02d590daf2_985)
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
                        value_987 = local_t2p_l1364_02d590daf2_985
                        value_988 = _Cell(value_987)
                        _stmt_stack[-1].append(value_988)
                        value_989 = "for"
                        value_990 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_989,))
                        _stmt_stack[-1].append(value_990)
                        value_991 = _Cell(value_990)
                        _stmt_stack[-1].append(value_991)
                        value_992 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_988, value_991)
                        _stmt_stack[-1].append(value_992)
                        local_t2p_l1365_b7974e2deb_992 = value_992
                        _roots.scopes[-1].append(local_t2p_l1365_b7974e2deb_992)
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
                        value_994 = local_t2p_l1364_02d590daf2_985
                        value_995 = _Cell(value_994)
                        _stmt_stack[-1].append(value_995)
                        value_996 = local_t2p_l1365_b7974e2deb_992
                        value_997 = _Cell(value_996)
                        _stmt_stack[-1].append(value_997)
                        value_998 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_995, value_997)
                        _stmt_stack[-1].append(value_998)
                        local_t2p_l1366_2ccc6e7158_998 = value_998
                        _roots.scopes[-1].append(local_t2p_l1366_2ccc6e7158_998)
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
                    value_1000 = local_t2p_l1366_2ccc6e7158_998
                    value_1001 = _Cell(value_1000)
                    _stmt_stack[-1].append(value_1001)
                    value_1002 = local_t2p_l1364_02d590daf2_985
                    value_1003 = _Cell(value_1002)
                    _stmt_stack[-1].append(value_1003)
                    value_1004 = local_t2p_l1365_b7974e2deb_992
                    value_1005 = _Cell(value_1004)
                    _stmt_stack[-1].append(value_1005)
                    with _roots.heap.scope_context:
                        try:
                            value_1006 = "react.suspense"
                            value_1007 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1006,))
                            value_1008 = _Cell(value_1007)
                            value_1009 = _Vector([value_1008], 1)
                            local_t2p_l1367_ce48224e42_1009 = _roots.bind(_Cell(value_1009))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1011 = _roots.keep(local_t2p_l1367_ce48224e42_1009)
                        value_1012 = value_1011
                    value_1013 = _Cell(value_1012)
                    _stmt_stack[-1].append(value_1013)
                    value_1014 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_1001, value_1003, value_1005, value_1013)
                    _stmt_stack[-1].append(value_1014)
                    value_1015 = value_1014
                value_1016 = _Cell(value_1015)
                _stmt_stack[-1].append(value_1016)
                value_1017 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_982, value_1016)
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
                value_1018 = local_t2p_l1317_65ba9e4b78_232
                value_1019 = _Cell(value_1018)
                _stmt_stack[-1].append(value_1019)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1020 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_1020)
                        value_1021 = _Cell(True)
                        _stmt_stack[-1].append(value_1021)
                        value_1022 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1020, value_1021)
                        _stmt_stack[-1].append(value_1022)
                        local_t2p_l1368_9f37d3b063_1022 = value_1022
                        _roots.scopes[-1].append(local_t2p_l1368_9f37d3b063_1022)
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
                        value_1024 = local_t2p_l1368_9f37d3b063_1022
                        value_1025 = _Cell(value_1024)
                        _stmt_stack[-1].append(value_1025)
                        value_1026 = "for"
                        value_1027 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1026,))
                        _stmt_stack[-1].append(value_1027)
                        value_1028 = _Cell(value_1027)
                        _stmt_stack[-1].append(value_1028)
                        value_1029 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_1025, value_1028)
                        _stmt_stack[-1].append(value_1029)
                        local_t2p_l1369_e6ab000651_1029 = value_1029
                        _roots.scopes[-1].append(local_t2p_l1369_e6ab000651_1029)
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
                        value_1031 = local_t2p_l1368_9f37d3b063_1022
                        value_1032 = _Cell(value_1031)
                        _stmt_stack[-1].append(value_1032)
                        value_1033 = local_t2p_l1369_e6ab000651_1029
                        value_1034 = _Cell(value_1033)
                        _stmt_stack[-1].append(value_1034)
                        value_1035 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_1032, value_1034)
                        _stmt_stack[-1].append(value_1035)
                        local_t2p_l1370_e51ccdc48c_1035 = value_1035
                        _roots.scopes[-1].append(local_t2p_l1370_e51ccdc48c_1035)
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
                    value_1037 = local_t2p_l1370_e51ccdc48c_1035
                    value_1038 = _Cell(value_1037)
                    _stmt_stack[-1].append(value_1038)
                    value_1039 = local_t2p_l1368_9f37d3b063_1022
                    value_1040 = _Cell(value_1039)
                    _stmt_stack[-1].append(value_1040)
                    value_1041 = local_t2p_l1369_e6ab000651_1029
                    value_1042 = _Cell(value_1041)
                    _stmt_stack[-1].append(value_1042)
                    with _roots.heap.scope_context:
                        try:
                            value_1043 = "react.memo"
                            value_1044 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1043,))
                            value_1045 = _Cell(value_1044)
                            value_1046 = _Vector([value_1045], 1)
                            local_t2p_l1371_3aa010e72e_1046 = _roots.bind(_Cell(value_1046))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1048 = _roots.keep(local_t2p_l1371_3aa010e72e_1046)
                        value_1049 = value_1048
                    value_1050 = _Cell(value_1049)
                    _stmt_stack[-1].append(value_1050)
                    value_1051 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_1038, value_1040, value_1042, value_1050)
                    _stmt_stack[-1].append(value_1051)
                    value_1052 = value_1051
                value_1053 = _Cell(value_1052)
                _stmt_stack[-1].append(value_1053)
                value_1054 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1019, value_1053)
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
                value_1055 = local_t2p_l1318_7602cd944c_241
                value_1056 = _Cell(value_1055)
                _stmt_stack[-1].append(value_1056)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1057 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_1057)
                        value_1058 = _Cell(True)
                        _stmt_stack[-1].append(value_1058)
                        value_1059 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1057, value_1058)
                        _stmt_stack[-1].append(value_1059)
                        local_t2p_l1372_b4130465be_1059 = value_1059
                        _roots.scopes[-1].append(local_t2p_l1372_b4130465be_1059)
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
                        value_1061 = local_t2p_l1372_b4130465be_1059
                        value_1062 = _Cell(value_1061)
                        _stmt_stack[-1].append(value_1062)
                        value_1063 = "for"
                        value_1064 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1063,))
                        _stmt_stack[-1].append(value_1064)
                        value_1065 = _Cell(value_1064)
                        _stmt_stack[-1].append(value_1065)
                        value_1066 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_1062, value_1065)
                        _stmt_stack[-1].append(value_1066)
                        local_t2p_l1373_3dd7f02064_1066 = value_1066
                        _roots.scopes[-1].append(local_t2p_l1373_3dd7f02064_1066)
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
                        value_1068 = local_t2p_l1372_b4130465be_1059
                        value_1069 = _Cell(value_1068)
                        _stmt_stack[-1].append(value_1069)
                        value_1070 = local_t2p_l1373_3dd7f02064_1066
                        value_1071 = _Cell(value_1070)
                        _stmt_stack[-1].append(value_1071)
                        value_1072 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_1069, value_1071)
                        _stmt_stack[-1].append(value_1072)
                        local_t2p_l1374_66dc219c2c_1072 = value_1072
                        _roots.scopes[-1].append(local_t2p_l1374_66dc219c2c_1072)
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
                    value_1074 = local_t2p_l1374_66dc219c2c_1072
                    value_1075 = _Cell(value_1074)
                    _stmt_stack[-1].append(value_1075)
                    value_1076 = local_t2p_l1372_b4130465be_1059
                    value_1077 = _Cell(value_1076)
                    _stmt_stack[-1].append(value_1077)
                    value_1078 = local_t2p_l1373_3dd7f02064_1066
                    value_1079 = _Cell(value_1078)
                    _stmt_stack[-1].append(value_1079)
                    with _roots.heap.scope_context:
                        try:
                            value_1080 = "react.lazy"
                            value_1081 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1080,))
                            value_1082 = _Cell(value_1081)
                            value_1083 = _Vector([value_1082], 1)
                            local_t2p_l1375_ec670c2adc_1083 = _roots.bind(_Cell(value_1083))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1085 = _roots.keep(local_t2p_l1375_ec670c2adc_1083)
                        value_1086 = value_1085
                    value_1087 = _Cell(value_1086)
                    _stmt_stack[-1].append(value_1087)
                    value_1088 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_1075, value_1077, value_1079, value_1087)
                    _stmt_stack[-1].append(value_1088)
                    value_1089 = value_1088
                value_1090 = _Cell(value_1089)
                _stmt_stack[-1].append(value_1090)
                value_1091 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1056, value_1090)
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
                value_1092 = local_t2p_l1319_8e6c12d567_250
                value_1093 = _Cell(value_1092)
                _stmt_stack[-1].append(value_1093)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1094 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_1094)
                        value_1095 = _Cell(True)
                        _stmt_stack[-1].append(value_1095)
                        value_1096 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1094, value_1095)
                        _stmt_stack[-1].append(value_1096)
                        local_t2p_l1376_1843ceeb01_1096 = value_1096
                        _roots.scopes[-1].append(local_t2p_l1376_1843ceeb01_1096)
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
                        value_1098 = local_t2p_l1376_1843ceeb01_1096
                        value_1099 = _Cell(value_1098)
                        _stmt_stack[-1].append(value_1099)
                        value_1100 = "for"
                        value_1101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1100,))
                        _stmt_stack[-1].append(value_1101)
                        value_1102 = _Cell(value_1101)
                        _stmt_stack[-1].append(value_1102)
                        value_1103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_1099, value_1102)
                        _stmt_stack[-1].append(value_1103)
                        local_t2p_l1377_36a11e78b3_1103 = value_1103
                        _roots.scopes[-1].append(local_t2p_l1377_36a11e78b3_1103)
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
                        value_1105 = local_t2p_l1376_1843ceeb01_1096
                        value_1106 = _Cell(value_1105)
                        _stmt_stack[-1].append(value_1106)
                        value_1107 = local_t2p_l1377_36a11e78b3_1103
                        value_1108 = _Cell(value_1107)
                        _stmt_stack[-1].append(value_1108)
                        value_1109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_1106, value_1108)
                        _stmt_stack[-1].append(value_1109)
                        local_t2p_l1378_074fdf6454_1109 = value_1109
                        _roots.scopes[-1].append(local_t2p_l1378_074fdf6454_1109)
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
                    value_1111 = local_t2p_l1378_074fdf6454_1109
                    value_1112 = _Cell(value_1111)
                    _stmt_stack[-1].append(value_1112)
                    value_1113 = local_t2p_l1376_1843ceeb01_1096
                    value_1114 = _Cell(value_1113)
                    _stmt_stack[-1].append(value_1114)
                    value_1115 = local_t2p_l1377_36a11e78b3_1103
                    value_1116 = _Cell(value_1115)
                    _stmt_stack[-1].append(value_1116)
                    with _roots.heap.scope_context:
                        try:
                            value_1117 = "react.activity"
                            value_1118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1117,))
                            value_1119 = _Cell(value_1118)
                            value_1120 = _Vector([value_1119], 1)
                            local_t2p_l1379_4a04cc4616_1120 = _roots.bind(_Cell(value_1120))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1122 = _roots.keep(local_t2p_l1379_4a04cc4616_1120)
                        value_1123 = value_1122
                    value_1124 = _Cell(value_1123)
                    _stmt_stack[-1].append(value_1124)
                    value_1125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_1112, value_1114, value_1116, value_1124)
                    _stmt_stack[-1].append(value_1125)
                    value_1126 = value_1125
                value_1127 = _Cell(value_1126)
                _stmt_stack[-1].append(value_1127)
                value_1128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1093, value_1127)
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
                value_1129 = local_t2p_l1320_0e63055124_259
                value_1130 = _Cell(value_1129)
                _stmt_stack[-1].append(value_1130)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1131 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_1131)
                        value_1132 = _Cell(True)
                        _stmt_stack[-1].append(value_1132)
                        value_1133 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1131, value_1132)
                        _stmt_stack[-1].append(value_1133)
                        local_t2p_l1380_0cf11bbdad_1133 = value_1133
                        _roots.scopes[-1].append(local_t2p_l1380_0cf11bbdad_1133)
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
                        value_1135 = local_t2p_l1380_0cf11bbdad_1133
                        value_1136 = _Cell(value_1135)
                        _stmt_stack[-1].append(value_1136)
                        value_1137 = "for"
                        value_1138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1137,))
                        _stmt_stack[-1].append(value_1138)
                        value_1139 = _Cell(value_1138)
                        _stmt_stack[-1].append(value_1139)
                        value_1140 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_1136, value_1139)
                        _stmt_stack[-1].append(value_1140)
                        local_t2p_l1381_01a430b33d_1140 = value_1140
                        _roots.scopes[-1].append(local_t2p_l1381_01a430b33d_1140)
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
                        value_1142 = local_t2p_l1380_0cf11bbdad_1133
                        value_1143 = _Cell(value_1142)
                        _stmt_stack[-1].append(value_1143)
                        value_1144 = local_t2p_l1381_01a430b33d_1140
                        value_1145 = _Cell(value_1144)
                        _stmt_stack[-1].append(value_1145)
                        value_1146 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_1143, value_1145)
                        _stmt_stack[-1].append(value_1146)
                        local_t2p_l1382_39d7107cdb_1146 = value_1146
                        _roots.scopes[-1].append(local_t2p_l1382_39d7107cdb_1146)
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
                    value_1148 = local_t2p_l1382_39d7107cdb_1146
                    value_1149 = _Cell(value_1148)
                    _stmt_stack[-1].append(value_1149)
                    value_1150 = local_t2p_l1380_0cf11bbdad_1133
                    value_1151 = _Cell(value_1150)
                    _stmt_stack[-1].append(value_1151)
                    value_1152 = local_t2p_l1381_01a430b33d_1140
                    value_1153 = _Cell(value_1152)
                    _stmt_stack[-1].append(value_1153)
                    with _roots.heap.scope_context:
                        try:
                            value_1154 = "react.view_transition"
                            value_1155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1154,))
                            value_1156 = _Cell(value_1155)
                            value_1157 = _Vector([value_1156], 1)
                            local_t2p_l1383_af411e62a2_1157 = _roots.bind(_Cell(value_1157))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1159 = _roots.keep(local_t2p_l1383_af411e62a2_1157)
                        value_1160 = value_1159
                    value_1161 = _Cell(value_1160)
                    _stmt_stack[-1].append(value_1161)
                    value_1162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_1149, value_1151, value_1153, value_1161)
                    _stmt_stack[-1].append(value_1162)
                    value_1163 = value_1162
                value_1164 = _Cell(value_1163)
                _stmt_stack[-1].append(value_1164)
                value_1165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1130, value_1164)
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
                value_1166 = local_t2p_l1321_25514f801d_268
                value_1167 = _Cell(value_1166)
                _stmt_stack[-1].append(value_1167)
                value_1168 = _Cell("Symbol")
                _stmt_stack[-1].append(value_1168)
                value_1169 = _Cell(True)
                _stmt_stack[-1].append(value_1169)
                value_1170 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1168, value_1169)
                _stmt_stack[-1].append(value_1170)
                value_1171 = _Cell(value_1170)
                _stmt_stack[-1].append(value_1171)
                value_1172 = _Cell("iterator")
                _stmt_stack[-1].append(value_1172)
                value_1173 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_1171, value_1172)
                _stmt_stack[-1].append(value_1173)
                value_1174 = _Cell(value_1173)
                _stmt_stack[-1].append(value_1174)
                value_1175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1167, value_1174)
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
                value_1176 = local_t2p_l1322_756a391089_277
                value_1177 = _Cell(value_1176)
                _stmt_stack[-1].append(value_1177)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1178 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_1178)
                        local_t2p_l1384_fdd4fd397e_1178 = value_1178
                        _roots.scopes[-1].append(local_t2p_l1384_fdd4fd397e_1178)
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
                        value_1180 = local_t2p_l1384_fdd4fd397e_1178
                        value_1181 = _Cell(value_1180)
                        _stmt_stack[-1].append(value_1181)
                        value_1182 = _Cell("isMounted")
                        _stmt_stack[-1].append(value_1182)
                        value_1183 = _Cell("isMounted")
                        _stmt_stack[-1].append(value_1183)
                        value_1184 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1184)
                        value_1185 = _Cell("function(){return!1}")
                        _stmt_stack[-1].append(value_1185)
                        value_1186 = _Cell(True)
                        _stmt_stack[-1].append(value_1186)
                        value_1187 = _Cell(True)
                        _stmt_stack[-1].append(value_1187)
                        def value_1188():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_e7882a700f67.fn_chunk_react_mjs_t2p_call_1565____1184528593(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1188()
                            return _Function(unit_e7882a700f67.fn_chunk_react_mjs_t2p_call_1565____1184528593, invoke, clone, state._function_code(unit_e7882a700f67.fn_chunk_react_mjs_t2p_call_1565____1184528593), (state, ))
                        value_1189 = _roots.keep(value_1188())
                        value_1190 = _Cell(value_1189)
                        _stmt_stack[-1].append(value_1190)
                        value_1191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1183, value_1184, value_1185, value_1186, value_1187, value_1190)
                        _stmt_stack[-1].append(value_1191)
                        value_1192 = _Cell(value_1191)
                        _stmt_stack[-1].append(value_1192)
                        value_1193 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1181, value_1182, value_1192)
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
                        value_1194 = local_t2p_l1384_fdd4fd397e_1178
                        value_1195 = _Cell(value_1194)
                        _stmt_stack[-1].append(value_1195)
                        value_1196 = _Cell("enqueueForceUpdate")
                        _stmt_stack[-1].append(value_1196)
                        value_1197 = _Cell("enqueueForceUpdate")
                        _stmt_stack[-1].append(value_1197)
                        value_1198 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1198)
                        value_1199 = _Cell("function(){}")
                        _stmt_stack[-1].append(value_1199)
                        value_1200 = _Cell(True)
                        _stmt_stack[-1].append(value_1200)
                        value_1201 = _Cell(True)
                        _stmt_stack[-1].append(value_1201)
                        def value_1202():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_448534836553.fn_chunk_react_mjs_t2p_call_1605____73d4853425(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1202()
                            return _Function(unit_448534836553.fn_chunk_react_mjs_t2p_call_1605____73d4853425, invoke, clone, state._function_code(unit_448534836553.fn_chunk_react_mjs_t2p_call_1605____73d4853425), (state, ))
                        value_1203 = _roots.keep(value_1202())
                        value_1204 = _Cell(value_1203)
                        _stmt_stack[-1].append(value_1204)
                        value_1205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1197, value_1198, value_1199, value_1200, value_1201, value_1204)
                        _stmt_stack[-1].append(value_1205)
                        value_1206 = _Cell(value_1205)
                        _stmt_stack[-1].append(value_1206)
                        value_1207 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1195, value_1196, value_1206)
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
                        value_1208 = local_t2p_l1384_fdd4fd397e_1178
                        value_1209 = _Cell(value_1208)
                        _stmt_stack[-1].append(value_1209)
                        value_1210 = _Cell("enqueueReplaceState")
                        _stmt_stack[-1].append(value_1210)
                        value_1211 = _Cell("enqueueReplaceState")
                        _stmt_stack[-1].append(value_1211)
                        value_1212 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1212)
                        value_1213 = _Cell("function(){}")
                        _stmt_stack[-1].append(value_1213)
                        value_1214 = _Cell(True)
                        _stmt_stack[-1].append(value_1214)
                        value_1215 = _Cell(True)
                        _stmt_stack[-1].append(value_1215)
                        def value_1216():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1216()
                            return _Function(unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5, invoke, clone, state._function_code(unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5), (state, ))
                        value_1217 = _roots.keep(value_1216())
                        value_1218 = _Cell(value_1217)
                        _stmt_stack[-1].append(value_1218)
                        value_1219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1211, value_1212, value_1213, value_1214, value_1215, value_1218)
                        _stmt_stack[-1].append(value_1219)
                        value_1220 = _Cell(value_1219)
                        _stmt_stack[-1].append(value_1220)
                        value_1221 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1209, value_1210, value_1220)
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
                        value_1222 = local_t2p_l1384_fdd4fd397e_1178
                        value_1223 = _Cell(value_1222)
                        _stmt_stack[-1].append(value_1223)
                        value_1224 = _Cell("enqueueSetState")
                        _stmt_stack[-1].append(value_1224)
                        value_1225 = _Cell("enqueueSetState")
                        _stmt_stack[-1].append(value_1225)
                        value_1226 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1226)
                        value_1227 = _Cell("function(){}")
                        _stmt_stack[-1].append(value_1227)
                        value_1228 = _Cell(True)
                        _stmt_stack[-1].append(value_1228)
                        value_1229 = _Cell(True)
                        _stmt_stack[-1].append(value_1229)
                        def value_1230():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_chunk_react_mjs_t2p_call_1667____89821c857d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1230()
                            return _Function(fn_chunk_react_mjs_t2p_call_1667____89821c857d, invoke, clone, state._function_code(fn_chunk_react_mjs_t2p_call_1667____89821c857d), (state, ))
                        value_1231 = _roots.keep(value_1230())
                        value_1232 = _Cell(value_1231)
                        _stmt_stack[-1].append(value_1232)
                        value_1233 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1225, value_1226, value_1227, value_1228, value_1229, value_1232)
                        _stmt_stack[-1].append(value_1233)
                        value_1234 = _Cell(value_1233)
                        _stmt_stack[-1].append(value_1234)
                        value_1235 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1223, value_1224, value_1234)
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
                    value_1236 = local_t2p_l1384_fdd4fd397e_1178
                    value_1237 = value_1236
                value_1238 = _Cell(value_1237)
                _stmt_stack[-1].append(value_1238)
                value_1239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1177, value_1238)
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
                value_1240 = local_t2p_l1323_d093f98300_286
                value_1241 = _Cell(value_1240)
                _stmt_stack[-1].append(value_1241)
                value_1242 = _Cell("Object")
                _stmt_stack[-1].append(value_1242)
                value_1243 = _Cell(True)
                _stmt_stack[-1].append(value_1243)
                value_1244 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1242, value_1243)
                _stmt_stack[-1].append(value_1244)
                value_1245 = _Cell(value_1244)
                _stmt_stack[-1].append(value_1245)
                value_1246 = _Cell("assign")
                _stmt_stack[-1].append(value_1246)
                value_1247 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_1245, value_1246)
                _stmt_stack[-1].append(value_1247)
                value_1248 = _Cell(value_1247)
                _stmt_stack[-1].append(value_1248)
                value_1249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1241, value_1248)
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
                value_1250 = local_t2p_l1324_4e4b2a8f03_295
                value_1251 = _Cell(value_1250)
                _stmt_stack[-1].append(value_1251)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1252 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_1252)
                        local_t2p_l1385_7ba36f6e3a_1252 = value_1252
                        _roots.scopes[-1].append(local_t2p_l1385_7ba36f6e3a_1252)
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
                    value_1254 = local_t2p_l1385_7ba36f6e3a_1252
                    value_1255 = value_1254
                value_1256 = _Cell(value_1255)
                _stmt_stack[-1].append(value_1256)
                value_1257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1251, value_1256)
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
                        value_1258 = local_t2p_l1293_d1227a5353_16
                        value_1259 = _Cell(value_1258)
                        _stmt_stack[-1].append(value_1259)
                        value_1260 = _Cell("Component")
                        _stmt_stack[-1].append(value_1260)
                        value_1261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1259, value_1260)
                        _stmt_stack[-1].append(value_1261)
                        value_1262 = _Cell(value_1261)
                        _stmt_stack[-1].append(value_1262)
                        value_1263 = _Cell("prototype")
                        _stmt_stack[-1].append(value_1263)
                        value_1264 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_1262, value_1263)
                        _stmt_stack[-1].append(value_1264)
                        local_t2p_l1386_3afbee3b07_1264 = value_1264
                        _roots.scopes[-1].append(local_t2p_l1386_3afbee3b07_1264)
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
                        value_1266 = "isReactComponent"
                        value_1267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1266,))
                        local_t2p_l1387_105cce1737_1267 = value_1267
                        _roots.scopes[-1].append(local_t2p_l1387_105cce1737_1267)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1269 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_1269)
                                    local_t2p_l1388_4c3a0f93fa_1269 = value_1269
                                    _roots.scopes[-1].append(local_t2p_l1388_4c3a0f93fa_1269)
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
                                value_1271 = local_t2p_l1388_4c3a0f93fa_1269
                                value_1272 = value_1271
                            local_t2p_l1389_9c7da1fcaa_1272 = value_1272
                            _roots.scopes[-1].append(local_t2p_l1389_9c7da1fcaa_1272)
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
                            value_1274 = local_t2p_l1386_3afbee3b07_1264
                            value_1275 = _Cell(value_1274)
                            _stmt_stack[-1].append(value_1275)
                            value_1276 = local_t2p_l1387_105cce1737_1267
                            value_1277 = _Cell(value_1276)
                            _stmt_stack[-1].append(value_1277)
                            value_1278 = local_t2p_l1389_9c7da1fcaa_1272
                            value_1279 = _Cell(value_1278)
                            _stmt_stack[-1].append(value_1279)
                            value_1280 = _Cell(True)
                            _stmt_stack[-1].append(value_1280)
                            value_1281 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1275, value_1277, value_1279, value_1280)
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
                        value_1282 = local_t2p_l1389_9c7da1fcaa_1272
                        value_1283 = value_1282
                    value_1284 = _roots.keep(value_1283)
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
                        value_1285 = local_t2p_l1293_d1227a5353_16
                        value_1286 = _Cell(value_1285)
                        _stmt_stack[-1].append(value_1286)
                        value_1287 = _Cell("Component")
                        _stmt_stack[-1].append(value_1287)
                        value_1288 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1286, value_1287)
                        _stmt_stack[-1].append(value_1288)
                        value_1289 = _Cell(value_1288)
                        _stmt_stack[-1].append(value_1289)
                        value_1290 = _Cell("prototype")
                        _stmt_stack[-1].append(value_1290)
                        value_1291 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_1289, value_1290)
                        _stmt_stack[-1].append(value_1291)
                        local_t2p_l1390_68d6b882e2_1291 = value_1291
                        _roots.scopes[-1].append(local_t2p_l1390_68d6b882e2_1291)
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
                        value_1293 = "setState"
                        value_1294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1293,))
                        local_t2p_l1391_81777cf70c_1294 = value_1294
                        _roots.scopes[-1].append(local_t2p_l1391_81777cf70c_1294)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1296 = _Cell("")
                            _stmt_stack[-1].append(value_1296)
                            value_1297 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1297)
                            value_1298 = _Cell("function(partialState,callback){if(`object`!==typeof partialState&&`function`!==typeof partialState&&null!=partialState)throw Error(`takes an object of state variables to update or a function which returns an object of state variables.`);this.updater.enqueueSetState(this,partialState,callback,`setState`)}")
                            _stmt_stack[-1].append(value_1298)
                            value_1299 = _Cell(True)
                            _stmt_stack[-1].append(value_1299)
                            value_1300 = _Cell(True)
                            _stmt_stack[-1].append(value_1300)
                            def value_1301():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_18aded78191e.fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1301()
                                return _Function(unit_18aded78191e.fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c, invoke, clone, state._function_code(unit_18aded78191e.fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c), (state, ))
                            value_1302 = _roots.keep(value_1301())
                            value_1303 = _Cell(value_1302)
                            _stmt_stack[-1].append(value_1303)
                            value_1304 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1296, value_1297, value_1298, value_1299, value_1300, value_1303)
                            _stmt_stack[-1].append(value_1304)
                            local_t2p_l1392_2607ed0ebc_1304 = value_1304
                            _roots.scopes[-1].append(local_t2p_l1392_2607ed0ebc_1304)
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
                            value_1306 = local_t2p_l1390_68d6b882e2_1291
                            value_1307 = _Cell(value_1306)
                            _stmt_stack[-1].append(value_1307)
                            value_1308 = local_t2p_l1391_81777cf70c_1294
                            value_1309 = _Cell(value_1308)
                            _stmt_stack[-1].append(value_1309)
                            value_1310 = local_t2p_l1392_2607ed0ebc_1304
                            value_1311 = _Cell(value_1310)
                            _stmt_stack[-1].append(value_1311)
                            value_1312 = _Cell(True)
                            _stmt_stack[-1].append(value_1312)
                            value_1313 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1307, value_1309, value_1311, value_1312)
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
                        value_1314 = local_t2p_l1392_2607ed0ebc_1304
                        value_1315 = value_1314
                    value_1316 = _roots.keep(value_1315)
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
                        value_1317 = local_t2p_l1293_d1227a5353_16
                        value_1318 = _Cell(value_1317)
                        _stmt_stack[-1].append(value_1318)
                        value_1319 = _Cell("Component")
                        _stmt_stack[-1].append(value_1319)
                        value_1320 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1318, value_1319)
                        _stmt_stack[-1].append(value_1320)
                        value_1321 = _Cell(value_1320)
                        _stmt_stack[-1].append(value_1321)
                        value_1322 = _Cell("prototype")
                        _stmt_stack[-1].append(value_1322)
                        value_1323 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_1321, value_1322)
                        _stmt_stack[-1].append(value_1323)
                        local_t2p_l1393_f40d76a80a_1323 = value_1323
                        _roots.scopes[-1].append(local_t2p_l1393_f40d76a80a_1323)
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
                        value_1325 = "forceUpdate"
                        value_1326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1325,))
                        local_t2p_l1394_5457be2611_1326 = value_1326
                        _roots.scopes[-1].append(local_t2p_l1394_5457be2611_1326)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1328 = _Cell("")
                            _stmt_stack[-1].append(value_1328)
                            value_1329 = _Cell(1.0)
                            _stmt_stack[-1].append(value_1329)
                            value_1330 = _Cell("function(callback){this.updater.enqueueForceUpdate(this,callback,`forceUpdate`)}")
                            _stmt_stack[-1].append(value_1330)
                            value_1331 = _Cell(True)
                            _stmt_stack[-1].append(value_1331)
                            value_1332 = _Cell(True)
                            _stmt_stack[-1].append(value_1332)
                            def value_1333():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_448534836553.fn_chunk_react_mjs_t2p_call_2270____3f5144b505(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1333()
                                return _Function(unit_448534836553.fn_chunk_react_mjs_t2p_call_2270____3f5144b505, invoke, clone, state._function_code(unit_448534836553.fn_chunk_react_mjs_t2p_call_2270____3f5144b505), (state, ))
                            value_1334 = _roots.keep(value_1333())
                            value_1335 = _Cell(value_1334)
                            _stmt_stack[-1].append(value_1335)
                            value_1336 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1328, value_1329, value_1330, value_1331, value_1332, value_1335)
                            _stmt_stack[-1].append(value_1336)
                            local_t2p_l1395_1bd7a035ca_1336 = value_1336
                            _roots.scopes[-1].append(local_t2p_l1395_1bd7a035ca_1336)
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
                            value_1338 = local_t2p_l1393_f40d76a80a_1323
                            value_1339 = _Cell(value_1338)
                            _stmt_stack[-1].append(value_1339)
                            value_1340 = local_t2p_l1394_5457be2611_1326
                            value_1341 = _Cell(value_1340)
                            _stmt_stack[-1].append(value_1341)
                            value_1342 = local_t2p_l1395_1bd7a035ca_1336
                            value_1343 = _Cell(value_1342)
                            _stmt_stack[-1].append(value_1343)
                            value_1344 = _Cell(True)
                            _stmt_stack[-1].append(value_1344)
                            value_1345 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1339, value_1341, value_1343, value_1344)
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
                        value_1346 = local_t2p_l1395_1bd7a035ca_1336
                        value_1347 = value_1346
                    value_1348 = _roots.keep(value_1347)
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
                        value_1349 = local_t2p_l1294_54ab7f0ac5_25
                        value_1350 = _Cell(value_1349)
                        _stmt_stack[-1].append(value_1350)
                        value_1351 = _Cell("ComponentDummy")
                        _stmt_stack[-1].append(value_1351)
                        value_1352 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1350, value_1351)
                        _stmt_stack[-1].append(value_1352)
                        local_t2p_l1396_0bf571c5f2_1352 = value_1352
                        _roots.scopes[-1].append(local_t2p_l1396_0bf571c5f2_1352)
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
                        value_1354 = "prototype"
                        value_1355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1354,))
                        local_t2p_l1397_5bbd5d7212_1355 = value_1355
                        _roots.scopes[-1].append(local_t2p_l1397_5bbd5d7212_1355)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1357 = local_t2p_l1293_d1227a5353_16
                            value_1358 = _Cell(value_1357)
                            _stmt_stack[-1].append(value_1358)
                            value_1359 = _Cell("Component")
                            _stmt_stack[-1].append(value_1359)
                            value_1360 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1358, value_1359)
                            _stmt_stack[-1].append(value_1360)
                            value_1361 = _Cell(value_1360)
                            _stmt_stack[-1].append(value_1361)
                            value_1362 = _Cell("prototype")
                            _stmt_stack[-1].append(value_1362)
                            value_1363 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_1361, value_1362)
                            _stmt_stack[-1].append(value_1363)
                            local_t2p_l1398_3ea74f2555_1363 = value_1363
                            _roots.scopes[-1].append(local_t2p_l1398_3ea74f2555_1363)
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
                            value_1365 = local_t2p_l1396_0bf571c5f2_1352
                            value_1366 = _Cell(value_1365)
                            _stmt_stack[-1].append(value_1366)
                            value_1367 = local_t2p_l1397_5bbd5d7212_1355
                            value_1368 = _Cell(value_1367)
                            _stmt_stack[-1].append(value_1368)
                            value_1369 = local_t2p_l1398_3ea74f2555_1363
                            value_1370 = _Cell(value_1369)
                            _stmt_stack[-1].append(value_1370)
                            value_1371 = _Cell(True)
                            _stmt_stack[-1].append(value_1371)
                            value_1372 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1366, value_1368, value_1370, value_1371)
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
                        value_1373 = local_t2p_l1398_3ea74f2555_1363
                        value_1374 = value_1373
                    value_1375 = _roots.keep(value_1374)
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
                value_1376 = local_t2p_l1325_1b71715160_304
                value_1377 = _Cell(value_1376)
                _stmt_stack[-1].append(value_1377)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1378 = local_t2p_l1295_bfe53dcffb_34
                        value_1379 = _Cell(value_1378)
                        _stmt_stack[-1].append(value_1379)
                        value_1380 = _Cell("PureComponent")
                        _stmt_stack[-1].append(value_1380)
                        value_1381 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1379, value_1380)
                        _stmt_stack[-1].append(value_1381)
                        local_t2p_l1399_366d1f1bdd_1381 = value_1381
                        _roots.scopes[-1].append(local_t2p_l1399_366d1f1bdd_1381)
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
                        value_1383 = "prototype"
                        value_1384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1383,))
                        local_t2p_l1400_13202c67ed_1384 = value_1384
                        _roots.scopes[-1].append(local_t2p_l1400_13202c67ed_1384)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1386 = local_t2p_l1294_54ab7f0ac5_25
                            value_1387 = _Cell(value_1386)
                            _stmt_stack[-1].append(value_1387)
                            value_1388 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1387)
                            _stmt_stack[-1].append(value_1388)
                            value_1389 = _Cell(value_1388)
                            _stmt_stack[-1].append(value_1389)
                            with _roots.heap.scope_context:
                                try:
                                    value_1390 = _Vector([], 0)
                                    local_t2p_l1401_297f19986d_1390 = _roots.bind(_Cell(value_1390))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1392 = _roots.keep(local_t2p_l1401_297f19986d_1390)
                                value_1393 = value_1392
                            value_1394 = _Cell(value_1393)
                            _stmt_stack[-1].append(value_1394)
                            value_1395 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsConstruct_92536____eb569546dd(state, value_1389, value_1394)
                            _stmt_stack[-1].append(value_1395)
                            local_t2p_l1402_bacab908d2_1395 = value_1395
                            _roots.scopes[-1].append(local_t2p_l1402_bacab908d2_1395)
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
                            value_1397 = local_t2p_l1399_366d1f1bdd_1381
                            value_1398 = _Cell(value_1397)
                            _stmt_stack[-1].append(value_1398)
                            value_1399 = local_t2p_l1400_13202c67ed_1384
                            value_1400 = _Cell(value_1399)
                            _stmt_stack[-1].append(value_1400)
                            value_1401 = local_t2p_l1402_bacab908d2_1395
                            value_1402 = _Cell(value_1401)
                            _stmt_stack[-1].append(value_1402)
                            value_1403 = _Cell(True)
                            _stmt_stack[-1].append(value_1403)
                            value_1404 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1398, value_1400, value_1402, value_1403)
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
                        value_1405 = local_t2p_l1402_bacab908d2_1395
                        value_1406 = value_1405
                    value_1407 = _roots.keep(value_1406)
                value_1408 = _Cell(value_1407)
                _stmt_stack[-1].append(value_1408)
                value_1409 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1377, value_1408)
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
                        value_1410 = local_t2p_l1325_1b71715160_304
                        value_1411 = _Cell(value_1410)
                        _stmt_stack[-1].append(value_1411)
                        value_1412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1411)
                        _stmt_stack[-1].append(value_1412)
                        local_t2p_l1403_a9d081a42f_1412 = value_1412
                        _roots.scopes[-1].append(local_t2p_l1403_a9d081a42f_1412)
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
                        value_1414 = "constructor"
                        value_1415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1414,))
                        local_t2p_l1404_188807efad_1415 = value_1415
                        _roots.scopes[-1].append(local_t2p_l1404_188807efad_1415)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1417 = local_t2p_l1295_bfe53dcffb_34
                            value_1418 = _Cell(value_1417)
                            _stmt_stack[-1].append(value_1418)
                            value_1419 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1418)
                            _stmt_stack[-1].append(value_1419)
                            local_t2p_l1405_b7bec9590d_1419 = value_1419
                            _roots.scopes[-1].append(local_t2p_l1405_b7bec9590d_1419)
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
                            value_1421 = local_t2p_l1403_a9d081a42f_1412
                            value_1422 = _Cell(value_1421)
                            _stmt_stack[-1].append(value_1422)
                            value_1423 = local_t2p_l1404_188807efad_1415
                            value_1424 = _Cell(value_1423)
                            _stmt_stack[-1].append(value_1424)
                            value_1425 = local_t2p_l1405_b7bec9590d_1419
                            value_1426 = _Cell(value_1425)
                            _stmt_stack[-1].append(value_1426)
                            value_1427 = _Cell(True)
                            _stmt_stack[-1].append(value_1427)
                            value_1428 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1422, value_1424, value_1426, value_1427)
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
                        value_1429 = local_t2p_l1405_b7bec9590d_1419
                        value_1430 = value_1429
                    value_1431 = _roots.keep(value_1430)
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
                value_1432 = local_t2p_l1323_d093f98300_286
                value_1433 = _Cell(value_1432)
                _stmt_stack[-1].append(value_1433)
                value_1434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1433)
                _stmt_stack[-1].append(value_1434)
                value_1435 = _Cell(value_1434)
                _stmt_stack[-1].append(value_1435)
                value_1436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1436)
                value_1437 = _Cell(value_1436)
                _stmt_stack[-1].append(value_1437)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1438 = local_t2p_l1325_1b71715160_304
                        value_1439 = _Cell(value_1438)
                        _stmt_stack[-1].append(value_1439)
                        value_1440 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1439)
                        _stmt_stack[-1].append(value_1440)
                        value_1441 = _Cell(value_1440)
                        _stmt_stack[-1].append(value_1441)
                        value_1442 = local_t2p_l1293_d1227a5353_16
                        value_1443 = _Cell(value_1442)
                        _stmt_stack[-1].append(value_1443)
                        value_1444 = _Cell("Component")
                        _stmt_stack[-1].append(value_1444)
                        value_1445 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1443, value_1444)
                        _stmt_stack[-1].append(value_1445)
                        value_1446 = _Cell(value_1445)
                        _stmt_stack[-1].append(value_1446)
                        value_1447 = _Cell("prototype")
                        _stmt_stack[-1].append(value_1447)
                        value_1448 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_1446, value_1447)
                        _stmt_stack[-1].append(value_1448)
                        value_1449 = _Cell(value_1448)
                        _stmt_stack[-1].append(value_1449)
                        value_1450 = _roots.keep(_Vector([value_1441, value_1449], 2))
                        local_t2p_l1406_76b3f97177_1450 = _roots.bind(_Cell(value_1450))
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
                    value_1452 = _roots.keep(local_t2p_l1406_76b3f97177_1450)
                    value_1453 = value_1452
                value_1454 = _Cell(value_1453)
                _stmt_stack[-1].append(value_1454)
                value_1455 = _Cell("assign")
                _stmt_stack[-1].append(value_1455)
                value_1456 = _Cell(True)
                _stmt_stack[-1].append(value_1456)
                value_1457 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_1435, value_1437, value_1454, value_1455, value_1456)
                _stmt_stack[-1].append(value_1457)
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
                        value_1458 = local_t2p_l1325_1b71715160_304
                        value_1459 = _Cell(value_1458)
                        _stmt_stack[-1].append(value_1459)
                        value_1460 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1459)
                        _stmt_stack[-1].append(value_1460)
                        local_t2p_l1407_8ae3dcc2cb_1460 = value_1460
                        _roots.scopes[-1].append(local_t2p_l1407_8ae3dcc2cb_1460)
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
                        value_1462 = "isPureReactComponent"
                        value_1463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1462,))
                        local_t2p_l1408_9f7670c680_1463 = value_1463
                        _roots.scopes[-1].append(local_t2p_l1408_9f7670c680_1463)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1465 = 0.0
                            value_1466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1465,))
                            _stmt_stack[-1].append(value_1466)
                            value_1467 = _Cell(value_1466)
                            _stmt_stack[-1].append(value_1467)
                            value_1468 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_1467)
                            value_1469 = not (value_1468)
                            value_1470 = value_1469
                            value_1471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1470,))
                            _stmt_stack[-1].append(value_1471)
                            local_t2p_l1409_8ad94046d1_1471 = value_1471
                            _roots.scopes[-1].append(local_t2p_l1409_8ad94046d1_1471)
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
                            value_1473 = local_t2p_l1407_8ae3dcc2cb_1460
                            value_1474 = _Cell(value_1473)
                            _stmt_stack[-1].append(value_1474)
                            value_1475 = local_t2p_l1408_9f7670c680_1463
                            value_1476 = _Cell(value_1475)
                            _stmt_stack[-1].append(value_1476)
                            value_1477 = local_t2p_l1409_8ad94046d1_1471
                            value_1478 = _Cell(value_1477)
                            _stmt_stack[-1].append(value_1478)
                            value_1479 = _Cell(True)
                            _stmt_stack[-1].append(value_1479)
                            value_1480 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1474, value_1476, value_1478, value_1479)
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
                        value_1481 = local_t2p_l1409_8ad94046d1_1471
                        value_1482 = value_1481
                    value_1483 = _roots.keep(value_1482)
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
                value_1484 = local_t2p_l1326_d8536add1b_313
                value_1485 = _Cell(value_1484)
                _stmt_stack[-1].append(value_1485)
                value_1486 = _Cell("Array")
                _stmt_stack[-1].append(value_1486)
                value_1487 = _Cell(True)
                _stmt_stack[-1].append(value_1487)
                value_1488 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1486, value_1487)
                _stmt_stack[-1].append(value_1488)
                value_1489 = _Cell(value_1488)
                _stmt_stack[-1].append(value_1489)
                value_1490 = _Cell("isArray")
                _stmt_stack[-1].append(value_1490)
                value_1491 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_1489, value_1490)
                _stmt_stack[-1].append(value_1491)
                value_1492 = _Cell(value_1491)
                _stmt_stack[-1].append(value_1492)
                value_1493 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1485, value_1492)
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
                value_1494 = local_t2p_l1327_535037eea0_322
                value_1495 = _Cell(value_1494)
                _stmt_stack[-1].append(value_1495)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1496 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_1496)
                        local_t2p_l1410_94bf5acd57_1496 = value_1496
                        _roots.scopes[-1].append(local_t2p_l1410_94bf5acd57_1496)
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
                        value_1498 = local_t2p_l1410_94bf5acd57_1496
                        value_1499 = _Cell(value_1498)
                        _stmt_stack[-1].append(value_1499)
                        value_1500 = _Cell("H")
                        _stmt_stack[-1].append(value_1500)
                        value_1501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1501)
                        value_1502 = _Cell(value_1501)
                        _stmt_stack[-1].append(value_1502)
                        value_1503 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1499, value_1500, value_1502)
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
                        value_1504 = local_t2p_l1410_94bf5acd57_1496
                        value_1505 = _Cell(value_1504)
                        _stmt_stack[-1].append(value_1505)
                        value_1506 = _Cell("A")
                        _stmt_stack[-1].append(value_1506)
                        value_1507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1507)
                        value_1508 = _Cell(value_1507)
                        _stmt_stack[-1].append(value_1508)
                        value_1509 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1505, value_1506, value_1508)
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
                        value_1510 = local_t2p_l1410_94bf5acd57_1496
                        value_1511 = _Cell(value_1510)
                        _stmt_stack[-1].append(value_1511)
                        value_1512 = _Cell("T")
                        _stmt_stack[-1].append(value_1512)
                        value_1513 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1513)
                        value_1514 = _Cell(value_1513)
                        _stmt_stack[-1].append(value_1514)
                        value_1515 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1511, value_1512, value_1514)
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
                        value_1516 = local_t2p_l1410_94bf5acd57_1496
                        value_1517 = _Cell(value_1516)
                        _stmt_stack[-1].append(value_1517)
                        value_1518 = _Cell("S")
                        _stmt_stack[-1].append(value_1518)
                        value_1519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1519)
                        value_1520 = _Cell(value_1519)
                        _stmt_stack[-1].append(value_1520)
                        value_1521 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1517, value_1518, value_1520)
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
                    value_1522 = local_t2p_l1410_94bf5acd57_1496
                    value_1523 = value_1522
                value_1524 = _Cell(value_1523)
                _stmt_stack[-1].append(value_1524)
                value_1525 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1495, value_1524)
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
                value_1526 = local_t2p_l1328_df27689e03_331
                value_1527 = _Cell(value_1526)
                _stmt_stack[-1].append(value_1527)
                value_1528 = _Cell("Object")
                _stmt_stack[-1].append(value_1528)
                value_1529 = _Cell(True)
                _stmt_stack[-1].append(value_1529)
                value_1530 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1528, value_1529)
                _stmt_stack[-1].append(value_1530)
                value_1531 = _Cell(value_1530)
                _stmt_stack[-1].append(value_1531)
                value_1532 = _Cell("prototype")
                _stmt_stack[-1].append(value_1532)
                value_1533 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_1531, value_1532)
                _stmt_stack[-1].append(value_1533)
                value_1534 = _Cell(value_1533)
                _stmt_stack[-1].append(value_1534)
                value_1535 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_1535)
                value_1536 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_1534, value_1535)
                _stmt_stack[-1].append(value_1536)
                value_1537 = _Cell(value_1536)
                _stmt_stack[-1].append(value_1537)
                value_1538 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1527, value_1537)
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
                value_1539 = local_t2p_l1329_27b9b079a7_340
                value_1540 = _Cell(value_1539)
                _stmt_stack[-1].append(value_1540)
                value_1541 = _Cell("/\\/+/g")
                _stmt_stack[-1].append(value_1541)
                value_1542 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_1541)
                _stmt_stack[-1].append(value_1542)
                value_1543 = _Cell(value_1542)
                _stmt_stack[-1].append(value_1543)
                value_1544 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1540, value_1543)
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
                value_1545 = local_t2p_l1330_c9453930cf_349
                value_1546 = _Cell(value_1545)
                _stmt_stack[-1].append(value_1546)
                value_1547 = "function"
                value_1548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1547,))
                _stmt_stack[-1].append(value_1548)
                value_1549 = _Cell(value_1548)
                _stmt_stack[-1].append(value_1549)
                value_1550 = _Cell("reportError")
                _stmt_stack[-1].append(value_1550)
                value_1551 = _Cell(True)
                _stmt_stack[-1].append(value_1551)
                value_1552 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_1550, value_1551)
                value_1553 = value_1552
                value_1554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1553,))
                _stmt_stack[-1].append(value_1554)
                value_1555 = _Cell(value_1554)
                _stmt_stack[-1].append(value_1555)
                value_1556 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_1549, value_1555)
                value_1557 = value_1556
                value_1558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1557,))
                _stmt_stack[-1].append(value_1558)
                value_1559 = _Cell(value_1558)
                _stmt_stack[-1].append(value_1559)
                value_1560 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_1559)
                if value_1560:
                    value_1562 = _Cell("reportError")
                    _stmt_stack[-1].append(value_1562)
                    value_1563 = _Cell(True)
                    _stmt_stack[-1].append(value_1563)
                    value_1564 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1562, value_1563)
                    _stmt_stack[-1].append(value_1564)
                    value_1561 = value_1564
                else:
                    value_1565 = _Cell("")
                    _stmt_stack[-1].append(value_1565)
                    value_1566 = _Cell(1.0)
                    _stmt_stack[-1].append(value_1566)
                    value_1567 = _Cell("function(error){if(`object`===typeof window&&`function`===typeof window.ErrorEvent){var event=new window.ErrorEvent(`error`,{bubbles:!0,cancelable:!0,message:`object`===typeof error&&null!==error&&`string`===typeof error.message?String(error.message):String(error),error});if(!window.dispatchEvent(event))return}else if(`object`===typeof process&&`function`===typeof process.emit){process.emit(`uncaughtException`,error);return}console.error(error)}")
                    _stmt_stack[-1].append(value_1567)
                    value_1568 = _Cell(True)
                    _stmt_stack[-1].append(value_1568)
                    value_1569 = _Cell(True)
                    _stmt_stack[-1].append(value_1569)
                    def value_1570():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_18aded78191e.fn_chunk_react_mjs_t2p_call_7217____1fa006a839(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_1570()
                        return _Function(unit_18aded78191e.fn_chunk_react_mjs_t2p_call_7217____1fa006a839, invoke, clone, state._function_code(unit_18aded78191e.fn_chunk_react_mjs_t2p_call_7217____1fa006a839), (state, ))
                    value_1571 = _roots.keep(value_1570())
                    value_1572 = _Cell(value_1571)
                    _stmt_stack[-1].append(value_1572)
                    value_1573 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1565, value_1566, value_1567, value_1568, value_1569, value_1572)
                    _stmt_stack[-1].append(value_1573)
                    value_1561 = value_1573
                value_1574 = _Cell(value_1561)
                _stmt_stack[-1].append(value_1574)
                value_1575 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1546, value_1574)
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
                value_1576 = local_t2p_l1331_4485f46601_358
                value_1577 = _Cell(value_1576)
                _stmt_stack[-1].append(value_1577)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1578 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_1578)
                        local_t2p_l1411_4909ad9f3c_1578 = value_1578
                        _roots.scopes[-1].append(local_t2p_l1411_4909ad9f3c_1578)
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
                        value_1580 = local_t2p_l1411_4909ad9f3c_1578
                        value_1581 = _Cell(value_1580)
                        _stmt_stack[-1].append(value_1581)
                        value_1582 = _Cell("map")
                        _stmt_stack[-1].append(value_1582)
                        value_1583 = local_t2p_l1304_72c49bd72d_115
                        value_1584 = _Cell(value_1583)
                        _stmt_stack[-1].append(value_1584)
                        value_1585 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1584)
                        _stmt_stack[-1].append(value_1585)
                        value_1586 = _Cell(value_1585)
                        _stmt_stack[-1].append(value_1586)
                        value_1587 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1581, value_1582, value_1586)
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
                        value_1588 = local_t2p_l1411_4909ad9f3c_1578
                        value_1589 = _Cell(value_1588)
                        _stmt_stack[-1].append(value_1589)
                        value_1590 = _Cell("forEach")
                        _stmt_stack[-1].append(value_1590)
                        value_1591 = _Cell("forEach")
                        _stmt_stack[-1].append(value_1591)
                        value_1592 = _Cell(3.0)
                        _stmt_stack[-1].append(value_1592)
                        value_1593 = _Cell("function(children,forEachFunc,forEachContext){mapChildren(children,function(){forEachFunc.apply(this,arguments)},forEachContext)}")
                        _stmt_stack[-1].append(value_1593)
                        value_1594 = _Cell(True)
                        _stmt_stack[-1].append(value_1594)
                        value_1595 = _Cell(True)
                        _stmt_stack[-1].append(value_1595)
                        value_1596 = local_t2p_l1304_72c49bd72d_115
                        value_1597 = _Cell(value_1596)
                        _stmt_stack[-1].append(value_1597)
                        def value_1598(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_8688____ad1f20f177(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_1599 = capture0.get()
                                value_1600 = _Cell(value_1599)
                                return value_1598(value_1600)
                            return _Function(unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_8688____ad1f20f177, invoke, clone, state._function_code(unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_8688____ad1f20f177), (state, capture0,))
                        value_1601 = _roots.keep(value_1598(value_1597))
                        value_1602 = _Cell(value_1601)
                        _stmt_stack[-1].append(value_1602)
                        value_1603 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1591, value_1592, value_1593, value_1594, value_1595, value_1602)
                        _stmt_stack[-1].append(value_1603)
                        value_1604 = _Cell(value_1603)
                        _stmt_stack[-1].append(value_1604)
                        value_1605 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1589, value_1590, value_1604)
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
                        value_1606 = local_t2p_l1411_4909ad9f3c_1578
                        value_1607 = _Cell(value_1606)
                        _stmt_stack[-1].append(value_1607)
                        value_1608 = _Cell("count")
                        _stmt_stack[-1].append(value_1608)
                        value_1609 = _Cell("count")
                        _stmt_stack[-1].append(value_1609)
                        value_1610 = _Cell(1.0)
                        _stmt_stack[-1].append(value_1610)
                        value_1611 = _Cell("function(children){var n=0;mapChildren(children,function(){n++});return n}")
                        _stmt_stack[-1].append(value_1611)
                        value_1612 = _Cell(True)
                        _stmt_stack[-1].append(value_1612)
                        value_1613 = _Cell(True)
                        _stmt_stack[-1].append(value_1613)
                        value_1614 = local_t2p_l1304_72c49bd72d_115
                        value_1615 = _Cell(value_1614)
                        _stmt_stack[-1].append(value_1615)
                        def value_1616(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_8824____0a5f397396(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_1617 = capture0.get()
                                value_1618 = _Cell(value_1617)
                                return value_1616(value_1618)
                            return _Function(unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_8824____0a5f397396, invoke, clone, state._function_code(unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_8824____0a5f397396), (state, capture0,))
                        value_1619 = _roots.keep(value_1616(value_1615))
                        value_1620 = _Cell(value_1619)
                        _stmt_stack[-1].append(value_1620)
                        value_1621 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1609, value_1610, value_1611, value_1612, value_1613, value_1620)
                        _stmt_stack[-1].append(value_1621)
                        value_1622 = _Cell(value_1621)
                        _stmt_stack[-1].append(value_1622)
                        value_1623 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1607, value_1608, value_1622)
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
                        value_1624 = local_t2p_l1411_4909ad9f3c_1578
                        value_1625 = _Cell(value_1624)
                        _stmt_stack[-1].append(value_1625)
                        value_1626 = _Cell("toArray")
                        _stmt_stack[-1].append(value_1626)
                        value_1627 = _Cell("toArray")
                        _stmt_stack[-1].append(value_1627)
                        value_1628 = _Cell(1.0)
                        _stmt_stack[-1].append(value_1628)
                        value_1629 = _Cell("function(children){return mapChildren(children,function(child){return child})||[]}")
                        _stmt_stack[-1].append(value_1629)
                        value_1630 = _Cell(True)
                        _stmt_stack[-1].append(value_1630)
                        value_1631 = _Cell(True)
                        _stmt_stack[-1].append(value_1631)
                        value_1632 = local_t2p_l1304_72c49bd72d_115
                        value_1633 = _Cell(value_1632)
                        _stmt_stack[-1].append(value_1633)
                        def value_1634(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_f7fbc2355203.fn_chunk_react_mjs_t2p_call_8907____d08e7c2fe3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_1635 = capture0.get()
                                value_1636 = _Cell(value_1635)
                                return value_1634(value_1636)
                            return _Function(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_call_8907____d08e7c2fe3, invoke, clone, state._function_code(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_call_8907____d08e7c2fe3), (state, capture0,))
                        value_1637 = _roots.keep(value_1634(value_1633))
                        value_1638 = _Cell(value_1637)
                        _stmt_stack[-1].append(value_1638)
                        value_1639 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1627, value_1628, value_1629, value_1630, value_1631, value_1638)
                        _stmt_stack[-1].append(value_1639)
                        value_1640 = _Cell(value_1639)
                        _stmt_stack[-1].append(value_1640)
                        value_1641 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1625, value_1626, value_1640)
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
                        value_1642 = local_t2p_l1411_4909ad9f3c_1578
                        value_1643 = _Cell(value_1642)
                        _stmt_stack[-1].append(value_1643)
                        value_1644 = _Cell("only")
                        _stmt_stack[-1].append(value_1644)
                        value_1645 = _Cell("only")
                        _stmt_stack[-1].append(value_1645)
                        value_1646 = _Cell(1.0)
                        _stmt_stack[-1].append(value_1646)
                        value_1647 = _Cell("function(children){if(!isValidElement(children))throw Error(`React.Children.only expected to receive a single React element child.`);return children}")
                        _stmt_stack[-1].append(value_1647)
                        value_1648 = _Cell(True)
                        _stmt_stack[-1].append(value_1648)
                        value_1649 = _Cell(True)
                        _stmt_stack[-1].append(value_1649)
                        value_1650 = local_t2p_l1299_edf5fcfe9a_70
                        value_1651 = _Cell(value_1650)
                        _stmt_stack[-1].append(value_1651)
                        def value_1652(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_8995____69eda0d702(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_1653 = capture0.get()
                                value_1654 = _Cell(value_1653)
                                return value_1652(value_1654)
                            return _Function(unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_8995____69eda0d702, invoke, clone, state._function_code(unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_8995____69eda0d702), (state, capture0,))
                        value_1655 = _roots.keep(value_1652(value_1651))
                        value_1656 = _Cell(value_1655)
                        _stmt_stack[-1].append(value_1656)
                        value_1657 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1645, value_1646, value_1647, value_1648, value_1649, value_1656)
                        _stmt_stack[-1].append(value_1657)
                        value_1658 = _Cell(value_1657)
                        _stmt_stack[-1].append(value_1658)
                        value_1659 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1643, value_1644, value_1658)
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
                    value_1660 = local_t2p_l1411_4909ad9f3c_1578
                    value_1661 = value_1660
                value_1662 = _Cell(value_1661)
                _stmt_stack[-1].append(value_1662)
                value_1663 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1577, value_1662)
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
                        value_1664 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1412_ae748a23bd_1664 = value_1664
                        _roots.scopes[-1].append(local_t2p_l1412_ae748a23bd_1664)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1666 = "Activity"
                        value_1667 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1666,))
                        local_t2p_l1413_db7f8324f5_1667 = value_1667
                        _roots.scopes[-1].append(local_t2p_l1413_db7f8324f5_1667)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1669 = local_t2p_l1319_8e6c12d567_250
                            value_1670 = _Cell(value_1669)
                            _stmt_stack[-1].append(value_1670)
                            value_1671 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1670)
                            _stmt_stack[-1].append(value_1671)
                            local_t2p_l1414_bb53569d08_1671 = value_1671
                            _roots.scopes[-1].append(local_t2p_l1414_bb53569d08_1671)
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
                            value_1673 = local_t2p_l1412_ae748a23bd_1664
                            value_1674 = _Cell(value_1673)
                            _stmt_stack[-1].append(value_1674)
                            value_1675 = local_t2p_l1413_db7f8324f5_1667
                            value_1676 = _Cell(value_1675)
                            _stmt_stack[-1].append(value_1676)
                            value_1677 = local_t2p_l1414_bb53569d08_1671
                            value_1678 = _Cell(value_1677)
                            _stmt_stack[-1].append(value_1678)
                            value_1679 = _Cell(True)
                            _stmt_stack[-1].append(value_1679)
                            value_1680 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1674, value_1676, value_1678, value_1679)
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
                        value_1681 = local_t2p_l1414_bb53569d08_1671
                        value_1682 = value_1681
                    value_1683 = _roots.keep(value_1682)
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
                        value_1684 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1415_7f79b0c548_1684 = value_1684
                        _roots.scopes[-1].append(local_t2p_l1415_7f79b0c548_1684)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1686 = "Children"
                        value_1687 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1686,))
                        local_t2p_l1416_b1b9360b0e_1687 = value_1687
                        _roots.scopes[-1].append(local_t2p_l1416_b1b9360b0e_1687)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1689 = local_t2p_l1331_4485f46601_358
                            value_1690 = _Cell(value_1689)
                            _stmt_stack[-1].append(value_1690)
                            value_1691 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1690)
                            _stmt_stack[-1].append(value_1691)
                            local_t2p_l1417_99a0287a9e_1691 = value_1691
                            _roots.scopes[-1].append(local_t2p_l1417_99a0287a9e_1691)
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
                            value_1693 = local_t2p_l1415_7f79b0c548_1684
                            value_1694 = _Cell(value_1693)
                            _stmt_stack[-1].append(value_1694)
                            value_1695 = local_t2p_l1416_b1b9360b0e_1687
                            value_1696 = _Cell(value_1695)
                            _stmt_stack[-1].append(value_1696)
                            value_1697 = local_t2p_l1417_99a0287a9e_1691
                            value_1698 = _Cell(value_1697)
                            _stmt_stack[-1].append(value_1698)
                            value_1699 = _Cell(True)
                            _stmt_stack[-1].append(value_1699)
                            value_1700 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1694, value_1696, value_1698, value_1699)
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
                        value_1701 = local_t2p_l1417_99a0287a9e_1691
                        value_1702 = value_1701
                    value_1703 = _roots.keep(value_1702)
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
                        value_1704 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1418_902e7ed3e9_1704 = value_1704
                        _roots.scopes[-1].append(local_t2p_l1418_902e7ed3e9_1704)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1706 = "Component"
                        value_1707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1706,))
                        local_t2p_l1419_3bca362783_1707 = value_1707
                        _roots.scopes[-1].append(local_t2p_l1419_3bca362783_1707)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1709 = local_t2p_l1293_d1227a5353_16
                            value_1710 = _Cell(value_1709)
                            _stmt_stack[-1].append(value_1710)
                            value_1711 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1710)
                            _stmt_stack[-1].append(value_1711)
                            local_t2p_l1420_5cc24457d0_1711 = value_1711
                            _roots.scopes[-1].append(local_t2p_l1420_5cc24457d0_1711)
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
                            value_1713 = local_t2p_l1418_902e7ed3e9_1704
                            value_1714 = _Cell(value_1713)
                            _stmt_stack[-1].append(value_1714)
                            value_1715 = local_t2p_l1419_3bca362783_1707
                            value_1716 = _Cell(value_1715)
                            _stmt_stack[-1].append(value_1716)
                            value_1717 = local_t2p_l1420_5cc24457d0_1711
                            value_1718 = _Cell(value_1717)
                            _stmt_stack[-1].append(value_1718)
                            value_1719 = _Cell(True)
                            _stmt_stack[-1].append(value_1719)
                            value_1720 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1714, value_1716, value_1718, value_1719)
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
                        value_1721 = local_t2p_l1420_5cc24457d0_1711
                        value_1722 = value_1721
                    value_1723 = _roots.keep(value_1722)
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
                        value_1724 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1421_7a7f85c6ff_1724 = value_1724
                        _roots.scopes[-1].append(local_t2p_l1421_7a7f85c6ff_1724)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1726 = "Fragment"
                        value_1727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1726,))
                        local_t2p_l1422_0c1ef68a4a_1727 = value_1727
                        _roots.scopes[-1].append(local_t2p_l1422_0c1ef68a4a_1727)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1729 = local_t2p_l1310_3613d8cd44_169
                            value_1730 = _Cell(value_1729)
                            _stmt_stack[-1].append(value_1730)
                            value_1731 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1730)
                            _stmt_stack[-1].append(value_1731)
                            local_t2p_l1423_b61c97da51_1731 = value_1731
                            _roots.scopes[-1].append(local_t2p_l1423_b61c97da51_1731)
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
                            value_1733 = local_t2p_l1421_7a7f85c6ff_1724
                            value_1734 = _Cell(value_1733)
                            _stmt_stack[-1].append(value_1734)
                            value_1735 = local_t2p_l1422_0c1ef68a4a_1727
                            value_1736 = _Cell(value_1735)
                            _stmt_stack[-1].append(value_1736)
                            value_1737 = local_t2p_l1423_b61c97da51_1731
                            value_1738 = _Cell(value_1737)
                            _stmt_stack[-1].append(value_1738)
                            value_1739 = _Cell(True)
                            _stmt_stack[-1].append(value_1739)
                            value_1740 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1734, value_1736, value_1738, value_1739)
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
                        value_1741 = local_t2p_l1423_b61c97da51_1731
                        value_1742 = value_1741
                    value_1743 = _roots.keep(value_1742)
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
                        value_1744 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1424_668479c746_1744 = value_1744
                        _roots.scopes[-1].append(local_t2p_l1424_668479c746_1744)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1746 = "Profiler"
                        value_1747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1746,))
                        local_t2p_l1425_1dcc05f7da_1747 = value_1747
                        _roots.scopes[-1].append(local_t2p_l1425_1dcc05f7da_1747)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1749 = local_t2p_l1312_27ee713011_187
                            value_1750 = _Cell(value_1749)
                            _stmt_stack[-1].append(value_1750)
                            value_1751 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1750)
                            _stmt_stack[-1].append(value_1751)
                            local_t2p_l1426_ff7fc8d328_1751 = value_1751
                            _roots.scopes[-1].append(local_t2p_l1426_ff7fc8d328_1751)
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
                            value_1753 = local_t2p_l1424_668479c746_1744
                            value_1754 = _Cell(value_1753)
                            _stmt_stack[-1].append(value_1754)
                            value_1755 = local_t2p_l1425_1dcc05f7da_1747
                            value_1756 = _Cell(value_1755)
                            _stmt_stack[-1].append(value_1756)
                            value_1757 = local_t2p_l1426_ff7fc8d328_1751
                            value_1758 = _Cell(value_1757)
                            _stmt_stack[-1].append(value_1758)
                            value_1759 = _Cell(True)
                            _stmt_stack[-1].append(value_1759)
                            value_1760 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1754, value_1756, value_1758, value_1759)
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
                        value_1761 = local_t2p_l1426_ff7fc8d328_1751
                        value_1762 = value_1761
                    value_1763 = _roots.keep(value_1762)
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
                        value_1764 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1427_6d872f23b1_1764 = value_1764
                        _roots.scopes[-1].append(local_t2p_l1427_6d872f23b1_1764)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1766 = "PureComponent"
                        value_1767 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1766,))
                        local_t2p_l1428_22cf8ad1d7_1767 = value_1767
                        _roots.scopes[-1].append(local_t2p_l1428_22cf8ad1d7_1767)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1769 = local_t2p_l1295_bfe53dcffb_34
                            value_1770 = _Cell(value_1769)
                            _stmt_stack[-1].append(value_1770)
                            value_1771 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1770)
                            _stmt_stack[-1].append(value_1771)
                            local_t2p_l1429_2adeb15a29_1771 = value_1771
                            _roots.scopes[-1].append(local_t2p_l1429_2adeb15a29_1771)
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
                            value_1773 = local_t2p_l1427_6d872f23b1_1764
                            value_1774 = _Cell(value_1773)
                            _stmt_stack[-1].append(value_1774)
                            value_1775 = local_t2p_l1428_22cf8ad1d7_1767
                            value_1776 = _Cell(value_1775)
                            _stmt_stack[-1].append(value_1776)
                            value_1777 = local_t2p_l1429_2adeb15a29_1771
                            value_1778 = _Cell(value_1777)
                            _stmt_stack[-1].append(value_1778)
                            value_1779 = _Cell(True)
                            _stmt_stack[-1].append(value_1779)
                            value_1780 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1774, value_1776, value_1778, value_1779)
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
                        value_1781 = local_t2p_l1429_2adeb15a29_1771
                        value_1782 = value_1781
                    value_1783 = _roots.keep(value_1782)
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
                        value_1784 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1430_1111e09a5c_1784 = value_1784
                        _roots.scopes[-1].append(local_t2p_l1430_1111e09a5c_1784)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1786 = "StrictMode"
                        value_1787 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1786,))
                        local_t2p_l1431_9c67c33386_1787 = value_1787
                        _roots.scopes[-1].append(local_t2p_l1431_9c67c33386_1787)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1789 = local_t2p_l1311_97e8d11cca_178
                            value_1790 = _Cell(value_1789)
                            _stmt_stack[-1].append(value_1790)
                            value_1791 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1790)
                            _stmt_stack[-1].append(value_1791)
                            local_t2p_l1432_f66f0d12da_1791 = value_1791
                            _roots.scopes[-1].append(local_t2p_l1432_f66f0d12da_1791)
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
                            value_1793 = local_t2p_l1430_1111e09a5c_1784
                            value_1794 = _Cell(value_1793)
                            _stmt_stack[-1].append(value_1794)
                            value_1795 = local_t2p_l1431_9c67c33386_1787
                            value_1796 = _Cell(value_1795)
                            _stmt_stack[-1].append(value_1796)
                            value_1797 = local_t2p_l1432_f66f0d12da_1791
                            value_1798 = _Cell(value_1797)
                            _stmt_stack[-1].append(value_1798)
                            value_1799 = _Cell(True)
                            _stmt_stack[-1].append(value_1799)
                            value_1800 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1794, value_1796, value_1798, value_1799)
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
                        value_1801 = local_t2p_l1432_f66f0d12da_1791
                        value_1802 = value_1801
                    value_1803 = _roots.keep(value_1802)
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
                        value_1804 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1433_0edc1c16a8_1804 = value_1804
                        _roots.scopes[-1].append(local_t2p_l1433_0edc1c16a8_1804)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1806 = "Suspense"
                        value_1807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1806,))
                        local_t2p_l1434_1598aff987_1807 = value_1807
                        _roots.scopes[-1].append(local_t2p_l1434_1598aff987_1807)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1809 = local_t2p_l1316_94b83c0777_223
                            value_1810 = _Cell(value_1809)
                            _stmt_stack[-1].append(value_1810)
                            value_1811 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1810)
                            _stmt_stack[-1].append(value_1811)
                            local_t2p_l1435_bc94475ec9_1811 = value_1811
                            _roots.scopes[-1].append(local_t2p_l1435_bc94475ec9_1811)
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
                            value_1813 = local_t2p_l1433_0edc1c16a8_1804
                            value_1814 = _Cell(value_1813)
                            _stmt_stack[-1].append(value_1814)
                            value_1815 = local_t2p_l1434_1598aff987_1807
                            value_1816 = _Cell(value_1815)
                            _stmt_stack[-1].append(value_1816)
                            value_1817 = local_t2p_l1435_bc94475ec9_1811
                            value_1818 = _Cell(value_1817)
                            _stmt_stack[-1].append(value_1818)
                            value_1819 = _Cell(True)
                            _stmt_stack[-1].append(value_1819)
                            value_1820 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1814, value_1816, value_1818, value_1819)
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
                        value_1821 = local_t2p_l1435_bc94475ec9_1811
                        value_1822 = value_1821
                    value_1823 = _roots.keep(value_1822)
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
                        value_1824 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1436_130cf73c22_1824 = value_1824
                        _roots.scopes[-1].append(local_t2p_l1436_130cf73c22_1824)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1826 = "ViewTransition"
                        value_1827 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1826,))
                        local_t2p_l1437_9a268fad33_1827 = value_1827
                        _roots.scopes[-1].append(local_t2p_l1437_9a268fad33_1827)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1829 = local_t2p_l1320_0e63055124_259
                            value_1830 = _Cell(value_1829)
                            _stmt_stack[-1].append(value_1830)
                            value_1831 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1830)
                            _stmt_stack[-1].append(value_1831)
                            local_t2p_l1438_abc0c0ef06_1831 = value_1831
                            _roots.scopes[-1].append(local_t2p_l1438_abc0c0ef06_1831)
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
                            value_1833 = local_t2p_l1436_130cf73c22_1824
                            value_1834 = _Cell(value_1833)
                            _stmt_stack[-1].append(value_1834)
                            value_1835 = local_t2p_l1437_9a268fad33_1827
                            value_1836 = _Cell(value_1835)
                            _stmt_stack[-1].append(value_1836)
                            value_1837 = local_t2p_l1438_abc0c0ef06_1831
                            value_1838 = _Cell(value_1837)
                            _stmt_stack[-1].append(value_1838)
                            value_1839 = _Cell(True)
                            _stmt_stack[-1].append(value_1839)
                            value_1840 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1834, value_1836, value_1838, value_1839)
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
                        value_1841 = local_t2p_l1438_abc0c0ef06_1831
                        value_1842 = value_1841
                    value_1843 = _roots.keep(value_1842)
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
                        value_1844 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1439_1cd52adf1f_1844 = value_1844
                        _roots.scopes[-1].append(local_t2p_l1439_1cd52adf1f_1844)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1846 = "__CLIENT_INTERNALS_DO_NOT_USE_OR_WARN_USERS_THEY_CANNOT_UPGRADE"
                        value_1847 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1846,))
                        local_t2p_l1440_c582685831_1847 = value_1847
                        _roots.scopes[-1].append(local_t2p_l1440_c582685831_1847)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1849 = local_t2p_l1327_535037eea0_322
                            value_1850 = _Cell(value_1849)
                            _stmt_stack[-1].append(value_1850)
                            value_1851 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1850)
                            _stmt_stack[-1].append(value_1851)
                            local_t2p_l1441_1104785d51_1851 = value_1851
                            _roots.scopes[-1].append(local_t2p_l1441_1104785d51_1851)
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
                            value_1853 = local_t2p_l1439_1cd52adf1f_1844
                            value_1854 = _Cell(value_1853)
                            _stmt_stack[-1].append(value_1854)
                            value_1855 = local_t2p_l1440_c582685831_1847
                            value_1856 = _Cell(value_1855)
                            _stmt_stack[-1].append(value_1856)
                            value_1857 = local_t2p_l1441_1104785d51_1851
                            value_1858 = _Cell(value_1857)
                            _stmt_stack[-1].append(value_1858)
                            value_1859 = _Cell(True)
                            _stmt_stack[-1].append(value_1859)
                            value_1860 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1854, value_1856, value_1858, value_1859)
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
                        value_1861 = local_t2p_l1441_1104785d51_1851
                        value_1862 = value_1861
                    value_1863 = _roots.keep(value_1862)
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
                        value_1864 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1442_929abd217e_1864 = value_1864
                        _roots.scopes[-1].append(local_t2p_l1442_929abd217e_1864)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1866 = "__COMPILER_RUNTIME"
                        value_1867 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1866,))
                        local_t2p_l1443_15e02f24ea_1867 = value_1867
                        _roots.scopes[-1].append(local_t2p_l1443_15e02f24ea_1867)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1869 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_1869)
                                    local_t2p_l1444_54e75e0d24_1869 = value_1869
                                    _roots.scopes[-1].append(local_t2p_l1444_54e75e0d24_1869)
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
                                    value_1871 = local_t2p_l1444_54e75e0d24_1869
                                    value_1872 = _Cell(value_1871)
                                    _stmt_stack[-1].append(value_1872)
                                    value_1873 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_1873)
                                    value_1874 = _Cell(value_1873)
                                    _stmt_stack[-1].append(value_1874)
                                    value_1875 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLiteralPrototype_21231__c481a8ae13(state, value_1872, value_1874)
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
                                    value_1876 = local_t2p_l1444_54e75e0d24_1869
                                    value_1877 = _Cell(value_1876)
                                    _stmt_stack[-1].append(value_1877)
                                    value_1878 = _Cell("c")
                                    _stmt_stack[-1].append(value_1878)
                                    value_1879 = _Cell("c")
                                    _stmt_stack[-1].append(value_1879)
                                    value_1880 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_1880)
                                    value_1881 = _Cell("function(size){return ReactSharedInternals.H.useMemoCache(size)}")
                                    _stmt_stack[-1].append(value_1881)
                                    value_1882 = _Cell(True)
                                    _stmt_stack[-1].append(value_1882)
                                    value_1883 = _Cell(True)
                                    _stmt_stack[-1].append(value_1883)
                                    value_1884 = local_t2p_l1327_535037eea0_322
                                    value_1885 = _Cell(value_1884)
                                    _stmt_stack[-1].append(value_1885)
                                    def value_1886(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_e7882a700f67.fn_chunk_react_mjs_t2p_call_9614____4327fa7707(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1887 = capture0.get()
                                            value_1888 = _Cell(value_1887)
                                            return value_1886(value_1888)
                                        return _Function(unit_e7882a700f67.fn_chunk_react_mjs_t2p_call_9614____4327fa7707, invoke, clone, state._function_code(unit_e7882a700f67.fn_chunk_react_mjs_t2p_call_9614____4327fa7707), (state, capture0,))
                                    value_1889 = _roots.keep(value_1886(value_1885))
                                    value_1890 = _Cell(value_1889)
                                    _stmt_stack[-1].append(value_1890)
                                    value_1891 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1879, value_1880, value_1881, value_1882, value_1883, value_1890)
                                    _stmt_stack[-1].append(value_1891)
                                    value_1892 = _Cell(value_1891)
                                    _stmt_stack[-1].append(value_1892)
                                    value_1893 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_1877, value_1878, value_1892)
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
                                value_1894 = local_t2p_l1444_54e75e0d24_1869
                                value_1895 = value_1894
                            local_t2p_l1445_e3624a5e63_1895 = value_1895
                            _roots.scopes[-1].append(local_t2p_l1445_e3624a5e63_1895)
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
                            value_1897 = local_t2p_l1442_929abd217e_1864
                            value_1898 = _Cell(value_1897)
                            _stmt_stack[-1].append(value_1898)
                            value_1899 = local_t2p_l1443_15e02f24ea_1867
                            value_1900 = _Cell(value_1899)
                            _stmt_stack[-1].append(value_1900)
                            value_1901 = local_t2p_l1445_e3624a5e63_1895
                            value_1902 = _Cell(value_1901)
                            _stmt_stack[-1].append(value_1902)
                            value_1903 = _Cell(True)
                            _stmt_stack[-1].append(value_1903)
                            value_1904 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1898, value_1900, value_1902, value_1903)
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
                        value_1905 = local_t2p_l1445_e3624a5e63_1895
                        value_1906 = value_1905
                    value_1907 = _roots.keep(value_1906)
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
                        value_1908 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1446_00fdbe6111_1908 = value_1908
                        _roots.scopes[-1].append(local_t2p_l1446_00fdbe6111_1908)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1910 = "addTransitionType"
                        value_1911 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1910,))
                        local_t2p_l1447_d40dc0db3a_1911 = value_1911
                        _roots.scopes[-1].append(local_t2p_l1447_d40dc0db3a_1911)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1913 = local_t2p_l1307_19d812566a_142
                            value_1914 = _Cell(value_1913)
                            _stmt_stack[-1].append(value_1914)
                            value_1915 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1914)
                            _stmt_stack[-1].append(value_1915)
                            local_t2p_l1448_57f6fbc394_1915 = value_1915
                            _roots.scopes[-1].append(local_t2p_l1448_57f6fbc394_1915)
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
                            value_1917 = local_t2p_l1446_00fdbe6111_1908
                            value_1918 = _Cell(value_1917)
                            _stmt_stack[-1].append(value_1918)
                            value_1919 = local_t2p_l1447_d40dc0db3a_1911
                            value_1920 = _Cell(value_1919)
                            _stmt_stack[-1].append(value_1920)
                            value_1921 = local_t2p_l1448_57f6fbc394_1915
                            value_1922 = _Cell(value_1921)
                            _stmt_stack[-1].append(value_1922)
                            value_1923 = _Cell(True)
                            _stmt_stack[-1].append(value_1923)
                            value_1924 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1918, value_1920, value_1922, value_1923)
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
                        value_1925 = local_t2p_l1448_57f6fbc394_1915
                        value_1926 = value_1925
                    value_1927 = _roots.keep(value_1926)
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
                        value_1928 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1449_bccc8241d6_1928 = value_1928
                        _roots.scopes[-1].append(local_t2p_l1449_bccc8241d6_1928)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1930 = "cache"
                        value_1931 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1930,))
                        local_t2p_l1450_b5967a632e_1931 = value_1931
                        _roots.scopes[-1].append(local_t2p_l1450_b5967a632e_1931)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1933 = _Cell("")
                            _stmt_stack[-1].append(value_1933)
                            value_1934 = _Cell(1.0)
                            _stmt_stack[-1].append(value_1934)
                            value_1935 = _Cell("function(fn){return function(){return fn.apply(null,arguments)}}")
                            _stmt_stack[-1].append(value_1935)
                            value_1936 = _Cell(True)
                            _stmt_stack[-1].append(value_1936)
                            value_1937 = _Cell(True)
                            _stmt_stack[-1].append(value_1937)
                            def value_1938():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_9738____9997d8a9fb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1938()
                                return _Function(unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_9738____9997d8a9fb, invoke, clone, state._function_code(unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_9738____9997d8a9fb), (state, ))
                            value_1939 = _roots.keep(value_1938())
                            value_1940 = _Cell(value_1939)
                            _stmt_stack[-1].append(value_1940)
                            value_1941 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1933, value_1934, value_1935, value_1936, value_1937, value_1940)
                            _stmt_stack[-1].append(value_1941)
                            local_t2p_l1451_1d76c18c75_1941 = value_1941
                            _roots.scopes[-1].append(local_t2p_l1451_1d76c18c75_1941)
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
                            value_1943 = local_t2p_l1449_bccc8241d6_1928
                            value_1944 = _Cell(value_1943)
                            _stmt_stack[-1].append(value_1944)
                            value_1945 = local_t2p_l1450_b5967a632e_1931
                            value_1946 = _Cell(value_1945)
                            _stmt_stack[-1].append(value_1946)
                            value_1947 = local_t2p_l1451_1d76c18c75_1941
                            value_1948 = _Cell(value_1947)
                            _stmt_stack[-1].append(value_1948)
                            value_1949 = _Cell(True)
                            _stmt_stack[-1].append(value_1949)
                            value_1950 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1944, value_1946, value_1948, value_1949)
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
                        value_1951 = local_t2p_l1451_1d76c18c75_1941
                        value_1952 = value_1951
                    value_1953 = _roots.keep(value_1952)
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
                        value_1954 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1452_e5cf3b933a_1954 = value_1954
                        _roots.scopes[-1].append(local_t2p_l1452_e5cf3b933a_1954)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1956 = "cacheSignal"
                        value_1957 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1956,))
                        local_t2p_l1453_f235627b99_1957 = value_1957
                        _roots.scopes[-1].append(local_t2p_l1453_f235627b99_1957)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1959 = _Cell("")
                            _stmt_stack[-1].append(value_1959)
                            value_1960 = _Cell(0.0)
                            _stmt_stack[-1].append(value_1960)
                            value_1961 = _Cell("function(){return null}")
                            _stmt_stack[-1].append(value_1961)
                            value_1962 = _Cell(True)
                            _stmt_stack[-1].append(value_1962)
                            value_1963 = _Cell(True)
                            _stmt_stack[-1].append(value_1963)
                            def value_1964():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_9823____1032d79070(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1964()
                                return _Function(unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_9823____1032d79070, invoke, clone, state._function_code(unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_9823____1032d79070), (state, ))
                            value_1965 = _roots.keep(value_1964())
                            value_1966 = _Cell(value_1965)
                            _stmt_stack[-1].append(value_1966)
                            value_1967 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1959, value_1960, value_1961, value_1962, value_1963, value_1966)
                            _stmt_stack[-1].append(value_1967)
                            local_t2p_l1454_ea662182fb_1967 = value_1967
                            _roots.scopes[-1].append(local_t2p_l1454_ea662182fb_1967)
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
                            value_1969 = local_t2p_l1452_e5cf3b933a_1954
                            value_1970 = _Cell(value_1969)
                            _stmt_stack[-1].append(value_1970)
                            value_1971 = local_t2p_l1453_f235627b99_1957
                            value_1972 = _Cell(value_1971)
                            _stmt_stack[-1].append(value_1972)
                            value_1973 = local_t2p_l1454_ea662182fb_1967
                            value_1974 = _Cell(value_1973)
                            _stmt_stack[-1].append(value_1974)
                            value_1975 = _Cell(True)
                            _stmt_stack[-1].append(value_1975)
                            value_1976 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1970, value_1972, value_1974, value_1975)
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
                        value_1977 = local_t2p_l1454_ea662182fb_1967
                        value_1978 = value_1977
                    value_1979 = _roots.keep(value_1978)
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
                        value_1980 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1455_12aa55b642_1980 = value_1980
                        _roots.scopes[-1].append(local_t2p_l1455_12aa55b642_1980)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1982 = "cloneElement"
                        value_1983 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1982,))
                        local_t2p_l1456_c9ca9afa10_1983 = value_1983
                        _roots.scopes[-1].append(local_t2p_l1456_c9ca9afa10_1983)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1985 = _Cell("")
                            _stmt_stack[-1].append(value_1985)
                            value_1986 = _Cell(3.0)
                            _stmt_stack[-1].append(value_1986)
                            value_1987 = _Cell("function(element,config,children){if(null===element||void 0===element)throw Error(`The argument must be a React element, but you passed `+element+`.`);var props=assign({},element.props),key=element.key;if(null!=config)for(propName in void 0!==config.key&&(key=``+config.key),config)!hasOwnProperty.call(config,propName)||`key`===propName||`__self`===propName||`__source`===propName||`ref`===propName&&void 0===config.ref||(props[propName]=config[propName]);var propName=arguments.length-2;if(1===propName)props.children=children;else if(1<propName){for(var childArray=Array(propName),i=0;i<propName;i++)childArray[i]=arguments[i+2];props.children=childArray}return ReactElement(element.type,key,props)}")
                            _stmt_stack[-1].append(value_1987)
                            value_1988 = _Cell(True)
                            _stmt_stack[-1].append(value_1988)
                            value_1989 = _Cell(True)
                            _stmt_stack[-1].append(value_1989)
                            value_1990 = local_t2p_l1323_d093f98300_286
                            value_1991 = _Cell(value_1990)
                            _stmt_stack[-1].append(value_1991)
                            value_1992 = local_t2p_l1328_df27689e03_331
                            value_1993 = _Cell(value_1992)
                            _stmt_stack[-1].append(value_1993)
                            value_1994 = local_t2p_l1297_92a6578337_52
                            value_1995 = _Cell(value_1994)
                            _stmt_stack[-1].append(value_1995)
                            def value_1996(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_9868____06ffcfbb8e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_1997 = capture0.get()
                                    value_1998 = _Cell(value_1997)
                                    value_1999 = capture1.get()
                                    value_2000 = _Cell(value_1999)
                                    value_2001 = capture2.get()
                                    value_2002 = _Cell(value_2001)
                                    return value_1996(value_1998, value_2000, value_2002)
                                return _Function(unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_9868____06ffcfbb8e, invoke, clone, state._function_code(unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_9868____06ffcfbb8e), (state, capture0, capture1, capture2,))
                            value_2003 = _roots.keep(value_1996(value_1991, value_1993, value_1995))
                            value_2004 = _Cell(value_2003)
                            _stmt_stack[-1].append(value_2004)
                            value_2005 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1985, value_1986, value_1987, value_1988, value_1989, value_2004)
                            _stmt_stack[-1].append(value_2005)
                            local_t2p_l1457_fed9838c88_2005 = value_2005
                            _roots.scopes[-1].append(local_t2p_l1457_fed9838c88_2005)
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
                            value_2007 = local_t2p_l1455_12aa55b642_1980
                            value_2008 = _Cell(value_2007)
                            _stmt_stack[-1].append(value_2008)
                            value_2009 = local_t2p_l1456_c9ca9afa10_1983
                            value_2010 = _Cell(value_2009)
                            _stmt_stack[-1].append(value_2010)
                            value_2011 = local_t2p_l1457_fed9838c88_2005
                            value_2012 = _Cell(value_2011)
                            _stmt_stack[-1].append(value_2012)
                            value_2013 = _Cell(True)
                            _stmt_stack[-1].append(value_2013)
                            value_2014 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2008, value_2010, value_2012, value_2013)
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
                        value_2015 = local_t2p_l1457_fed9838c88_2005
                        value_2016 = value_2015
                    value_2017 = _roots.keep(value_2016)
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
                        value_2018 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1458_85e10000f8_2018 = value_2018
                        _roots.scopes[-1].append(local_t2p_l1458_85e10000f8_2018)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2020 = "createContext"
                        value_2021 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2020,))
                        local_t2p_l1459_5bea5bb229_2021 = value_2021
                        _roots.scopes[-1].append(local_t2p_l1459_5bea5bb229_2021)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2023 = _Cell("")
                            _stmt_stack[-1].append(value_2023)
                            value_2024 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2024)
                            value_2025 = _Cell("function(defaultValue){defaultValue={$$typeof:REACT_CONTEXT_TYPE,_currentValue:defaultValue,_currentValue2:defaultValue,_threadCount:0,Provider:null,Consumer:null};defaultValue.Provider=defaultValue;defaultValue.Consumer={$$typeof:REACT_CONSUMER_TYPE,_context:defaultValue};return defaultValue}")
                            _stmt_stack[-1].append(value_2025)
                            value_2026 = _Cell(True)
                            _stmt_stack[-1].append(value_2026)
                            value_2027 = _Cell(True)
                            _stmt_stack[-1].append(value_2027)
                            value_2028 = local_t2p_l1313_2e9ecc8816_196
                            value_2029 = _Cell(value_2028)
                            _stmt_stack[-1].append(value_2029)
                            value_2030 = local_t2p_l1314_037bf3f312_205
                            value_2031 = _Cell(value_2030)
                            _stmt_stack[-1].append(value_2031)
                            def value_2032(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_10593____2c184c25d6(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2033 = capture0.get()
                                    value_2034 = _Cell(value_2033)
                                    value_2035 = capture1.get()
                                    value_2036 = _Cell(value_2035)
                                    return value_2032(value_2034, value_2036)
                                return _Function(unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_10593____2c184c25d6, invoke, clone, state._function_code(unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_10593____2c184c25d6), (state, capture0, capture1,))
                            value_2037 = _roots.keep(value_2032(value_2029, value_2031))
                            value_2038 = _Cell(value_2037)
                            _stmt_stack[-1].append(value_2038)
                            value_2039 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2023, value_2024, value_2025, value_2026, value_2027, value_2038)
                            _stmt_stack[-1].append(value_2039)
                            local_t2p_l1460_7bb92ece33_2039 = value_2039
                            _roots.scopes[-1].append(local_t2p_l1460_7bb92ece33_2039)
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
                            value_2041 = local_t2p_l1458_85e10000f8_2018
                            value_2042 = _Cell(value_2041)
                            _stmt_stack[-1].append(value_2042)
                            value_2043 = local_t2p_l1459_5bea5bb229_2021
                            value_2044 = _Cell(value_2043)
                            _stmt_stack[-1].append(value_2044)
                            value_2045 = local_t2p_l1460_7bb92ece33_2039
                            value_2046 = _Cell(value_2045)
                            _stmt_stack[-1].append(value_2046)
                            value_2047 = _Cell(True)
                            _stmt_stack[-1].append(value_2047)
                            value_2048 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2042, value_2044, value_2046, value_2047)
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
                        value_2049 = local_t2p_l1460_7bb92ece33_2039
                        value_2050 = value_2049
                    value_2051 = _roots.keep(value_2050)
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
                        value_2052 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1461_aebc4dd60f_2052 = value_2052
                        _roots.scopes[-1].append(local_t2p_l1461_aebc4dd60f_2052)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2054 = "createElement"
                        value_2055 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2054,))
                        local_t2p_l1462_2b7c72c32e_2055 = value_2055
                        _roots.scopes[-1].append(local_t2p_l1462_2b7c72c32e_2055)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2057 = _Cell("")
                            _stmt_stack[-1].append(value_2057)
                            value_2058 = _Cell(3.0)
                            _stmt_stack[-1].append(value_2058)
                            value_2059 = _Cell("function(type,config,children){var propName,props={},key=null;if(null!=config)for(propName in void 0!==config.key&&(key=``+config.key),config)hasOwnProperty.call(config,propName)&&`key`!==propName&&`__self`!==propName&&`__source`!==propName&&(props[propName]=config[propName]);var childrenLength=arguments.length-2;if(1===childrenLength)props.children=children;else if(1<childrenLength){for(var childArray=Array(childrenLength),i=0;i<childrenLength;i++)childArray[i]=arguments[i+2];props.children=childArray}if(type&&type.defaultProps)for(propName in childrenLength=type.defaultProps,childrenLength)void 0===props[propName]&&(props[propName]=childrenLength[propName]);return ReactElement(type,key,props)}")
                            _stmt_stack[-1].append(value_2059)
                            value_2060 = _Cell(True)
                            _stmt_stack[-1].append(value_2060)
                            value_2061 = _Cell(True)
                            _stmt_stack[-1].append(value_2061)
                            value_2062 = local_t2p_l1328_df27689e03_331
                            value_2063 = _Cell(value_2062)
                            _stmt_stack[-1].append(value_2063)
                            value_2064 = local_t2p_l1297_92a6578337_52
                            value_2065 = _Cell(value_2064)
                            _stmt_stack[-1].append(value_2065)
                            def value_2066(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_448534836553.fn_chunk_react_mjs_t2p_call_10910____afea8599a0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2067 = capture0.get()
                                    value_2068 = _Cell(value_2067)
                                    value_2069 = capture1.get()
                                    value_2070 = _Cell(value_2069)
                                    return value_2066(value_2068, value_2070)
                                return _Function(unit_448534836553.fn_chunk_react_mjs_t2p_call_10910____afea8599a0, invoke, clone, state._function_code(unit_448534836553.fn_chunk_react_mjs_t2p_call_10910____afea8599a0), (state, capture0, capture1,))
                            value_2071 = _roots.keep(value_2066(value_2063, value_2065))
                            value_2072 = _Cell(value_2071)
                            _stmt_stack[-1].append(value_2072)
                            value_2073 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2057, value_2058, value_2059, value_2060, value_2061, value_2072)
                            _stmt_stack[-1].append(value_2073)
                            local_t2p_l1463_1d138152f1_2073 = value_2073
                            _roots.scopes[-1].append(local_t2p_l1463_1d138152f1_2073)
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
                            value_2075 = local_t2p_l1461_aebc4dd60f_2052
                            value_2076 = _Cell(value_2075)
                            _stmt_stack[-1].append(value_2076)
                            value_2077 = local_t2p_l1462_2b7c72c32e_2055
                            value_2078 = _Cell(value_2077)
                            _stmt_stack[-1].append(value_2078)
                            value_2079 = local_t2p_l1463_1d138152f1_2073
                            value_2080 = _Cell(value_2079)
                            _stmt_stack[-1].append(value_2080)
                            value_2081 = _Cell(True)
                            _stmt_stack[-1].append(value_2081)
                            value_2082 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2076, value_2078, value_2080, value_2081)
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
                        value_2083 = local_t2p_l1463_1d138152f1_2073
                        value_2084 = value_2083
                    value_2085 = _roots.keep(value_2084)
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
                        value_2086 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1464_3128207296_2086 = value_2086
                        _roots.scopes[-1].append(local_t2p_l1464_3128207296_2086)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2088 = "createRef"
                        value_2089 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2088,))
                        local_t2p_l1465_f4a0fcda21_2089 = value_2089
                        _roots.scopes[-1].append(local_t2p_l1465_f4a0fcda21_2089)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2091 = _Cell("")
                            _stmt_stack[-1].append(value_2091)
                            value_2092 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2092)
                            value_2093 = _Cell("function(){return{current:null}}")
                            _stmt_stack[-1].append(value_2093)
                            value_2094 = _Cell(True)
                            _stmt_stack[-1].append(value_2094)
                            value_2095 = _Cell(True)
                            _stmt_stack[-1].append(value_2095)
                            def value_2096():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_448534836553.fn_chunk_react_mjs_t2p_call_11633____3881ce9ea5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_2096()
                                return _Function(unit_448534836553.fn_chunk_react_mjs_t2p_call_11633____3881ce9ea5, invoke, clone, state._function_code(unit_448534836553.fn_chunk_react_mjs_t2p_call_11633____3881ce9ea5), (state, ))
                            value_2097 = _roots.keep(value_2096())
                            value_2098 = _Cell(value_2097)
                            _stmt_stack[-1].append(value_2098)
                            value_2099 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2091, value_2092, value_2093, value_2094, value_2095, value_2098)
                            _stmt_stack[-1].append(value_2099)
                            local_t2p_l1466_d158c475a8_2099 = value_2099
                            _roots.scopes[-1].append(local_t2p_l1466_d158c475a8_2099)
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
                            value_2101 = local_t2p_l1464_3128207296_2086
                            value_2102 = _Cell(value_2101)
                            _stmt_stack[-1].append(value_2102)
                            value_2103 = local_t2p_l1465_f4a0fcda21_2089
                            value_2104 = _Cell(value_2103)
                            _stmt_stack[-1].append(value_2104)
                            value_2105 = local_t2p_l1466_d158c475a8_2099
                            value_2106 = _Cell(value_2105)
                            _stmt_stack[-1].append(value_2106)
                            value_2107 = _Cell(True)
                            _stmt_stack[-1].append(value_2107)
                            value_2108 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2102, value_2104, value_2106, value_2107)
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
                        value_2109 = local_t2p_l1466_d158c475a8_2099
                        value_2110 = value_2109
                    value_2111 = _roots.keep(value_2110)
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
                        value_2112 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1467_43e691ddd3_2112 = value_2112
                        _roots.scopes[-1].append(local_t2p_l1467_43e691ddd3_2112)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2114 = "forwardRef"
                        value_2115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2114,))
                        local_t2p_l1468_99361554e0_2115 = value_2115
                        _roots.scopes[-1].append(local_t2p_l1468_99361554e0_2115)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2117 = _Cell("")
                            _stmt_stack[-1].append(value_2117)
                            value_2118 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2118)
                            value_2119 = _Cell("function(render){return{$$typeof:REACT_FORWARD_REF_TYPE,render}}")
                            _stmt_stack[-1].append(value_2119)
                            value_2120 = _Cell(True)
                            _stmt_stack[-1].append(value_2120)
                            value_2121 = _Cell(True)
                            _stmt_stack[-1].append(value_2121)
                            value_2122 = local_t2p_l1315_6d85839cc5_214
                            value_2123 = _Cell(value_2122)
                            _stmt_stack[-1].append(value_2123)
                            def value_2124(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_f7fbc2355203.fn_chunk_react_mjs_t2p_call_11685____81fc10b719(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2125 = capture0.get()
                                    value_2126 = _Cell(value_2125)
                                    return value_2124(value_2126)
                                return _Function(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_call_11685____81fc10b719, invoke, clone, state._function_code(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_call_11685____81fc10b719), (state, capture0,))
                            value_2127 = _roots.keep(value_2124(value_2123))
                            value_2128 = _Cell(value_2127)
                            _stmt_stack[-1].append(value_2128)
                            value_2129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2117, value_2118, value_2119, value_2120, value_2121, value_2128)
                            _stmt_stack[-1].append(value_2129)
                            local_t2p_l1469_c888454b4f_2129 = value_2129
                            _roots.scopes[-1].append(local_t2p_l1469_c888454b4f_2129)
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
                            value_2131 = local_t2p_l1467_43e691ddd3_2112
                            value_2132 = _Cell(value_2131)
                            _stmt_stack[-1].append(value_2132)
                            value_2133 = local_t2p_l1468_99361554e0_2115
                            value_2134 = _Cell(value_2133)
                            _stmt_stack[-1].append(value_2134)
                            value_2135 = local_t2p_l1469_c888454b4f_2129
                            value_2136 = _Cell(value_2135)
                            _stmt_stack[-1].append(value_2136)
                            value_2137 = _Cell(True)
                            _stmt_stack[-1].append(value_2137)
                            value_2138 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2132, value_2134, value_2136, value_2137)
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
                        value_2139 = local_t2p_l1469_c888454b4f_2129
                        value_2140 = value_2139
                    value_2141 = _roots.keep(value_2140)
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
                        value_2142 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1470_f9526dd42e_2142 = value_2142
                        _roots.scopes[-1].append(local_t2p_l1470_f9526dd42e_2142)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2144 = "isValidElement"
                        value_2145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2144,))
                        local_t2p_l1471_c1b24d0379_2145 = value_2145
                        _roots.scopes[-1].append(local_t2p_l1471_c1b24d0379_2145)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2147 = local_t2p_l1299_edf5fcfe9a_70
                            value_2148 = _Cell(value_2147)
                            _stmt_stack[-1].append(value_2148)
                            value_2149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2148)
                            _stmt_stack[-1].append(value_2149)
                            local_t2p_l1472_3e9a4efca9_2149 = value_2149
                            _roots.scopes[-1].append(local_t2p_l1472_3e9a4efca9_2149)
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
                            value_2151 = local_t2p_l1470_f9526dd42e_2142
                            value_2152 = _Cell(value_2151)
                            _stmt_stack[-1].append(value_2152)
                            value_2153 = local_t2p_l1471_c1b24d0379_2145
                            value_2154 = _Cell(value_2153)
                            _stmt_stack[-1].append(value_2154)
                            value_2155 = local_t2p_l1472_3e9a4efca9_2149
                            value_2156 = _Cell(value_2155)
                            _stmt_stack[-1].append(value_2156)
                            value_2157 = _Cell(True)
                            _stmt_stack[-1].append(value_2157)
                            value_2158 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2152, value_2154, value_2156, value_2157)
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
                        value_2159 = local_t2p_l1472_3e9a4efca9_2149
                        value_2160 = value_2159
                    value_2161 = _roots.keep(value_2160)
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
                        value_2162 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1473_33b15d7068_2162 = value_2162
                        _roots.scopes[-1].append(local_t2p_l1473_33b15d7068_2162)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2164 = "lazy"
                        value_2165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2164,))
                        local_t2p_l1474_7692a397d6_2165 = value_2165
                        _roots.scopes[-1].append(local_t2p_l1474_7692a397d6_2165)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2167 = _Cell("")
                            _stmt_stack[-1].append(value_2167)
                            value_2168 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2168)
                            value_2169 = _Cell("function(ctor){return{$$typeof:REACT_LAZY_TYPE,_payload:{_status:-1,_result:ctor},_init:lazyInitializer}}")
                            _stmt_stack[-1].append(value_2169)
                            value_2170 = _Cell(True)
                            _stmt_stack[-1].append(value_2170)
                            value_2171 = _Cell(True)
                            _stmt_stack[-1].append(value_2171)
                            value_2172 = local_t2p_l1318_7602cd944c_241
                            value_2173 = _Cell(value_2172)
                            _stmt_stack[-1].append(value_2173)
                            value_2174 = local_t2p_l1305_e2e8581b30_124
                            value_2175 = _Cell(value_2174)
                            _stmt_stack[-1].append(value_2175)
                            def value_2176(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_11801____731a4c2ce8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2177 = capture0.get()
                                    value_2178 = _Cell(value_2177)
                                    value_2179 = capture1.get()
                                    value_2180 = _Cell(value_2179)
                                    return value_2176(value_2178, value_2180)
                                return _Function(unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_11801____731a4c2ce8, invoke, clone, state._function_code(unit_32c13d1df817.fn_chunk_react_mjs_t2p_call_11801____731a4c2ce8), (state, capture0, capture1,))
                            value_2181 = _roots.keep(value_2176(value_2173, value_2175))
                            value_2182 = _Cell(value_2181)
                            _stmt_stack[-1].append(value_2182)
                            value_2183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2167, value_2168, value_2169, value_2170, value_2171, value_2182)
                            _stmt_stack[-1].append(value_2183)
                            local_t2p_l1475_3ec11760ae_2183 = value_2183
                            _roots.scopes[-1].append(local_t2p_l1475_3ec11760ae_2183)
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
                            value_2185 = local_t2p_l1473_33b15d7068_2162
                            value_2186 = _Cell(value_2185)
                            _stmt_stack[-1].append(value_2186)
                            value_2187 = local_t2p_l1474_7692a397d6_2165
                            value_2188 = _Cell(value_2187)
                            _stmt_stack[-1].append(value_2188)
                            value_2189 = local_t2p_l1475_3ec11760ae_2183
                            value_2190 = _Cell(value_2189)
                            _stmt_stack[-1].append(value_2190)
                            value_2191 = _Cell(True)
                            _stmt_stack[-1].append(value_2191)
                            value_2192 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2186, value_2188, value_2190, value_2191)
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
                        value_2193 = local_t2p_l1475_3ec11760ae_2183
                        value_2194 = value_2193
                    value_2195 = _roots.keep(value_2194)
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
                        value_2196 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1476_18da7eec56_2196 = value_2196
                        _roots.scopes[-1].append(local_t2p_l1476_18da7eec56_2196)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2198 = "memo"
                        value_2199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2198,))
                        local_t2p_l1477_e6f7eae089_2199 = value_2199
                        _roots.scopes[-1].append(local_t2p_l1477_e6f7eae089_2199)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2201 = _Cell("")
                            _stmt_stack[-1].append(value_2201)
                            value_2202 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2202)
                            value_2203 = _Cell("function(type,compare){return{$$typeof:REACT_MEMO_TYPE,type,compare:void 0===compare?null:compare}}")
                            _stmt_stack[-1].append(value_2203)
                            value_2204 = _Cell(True)
                            _stmt_stack[-1].append(value_2204)
                            value_2205 = _Cell(True)
                            _stmt_stack[-1].append(value_2205)
                            value_2206 = local_t2p_l1317_65ba9e4b78_232
                            value_2207 = _Cell(value_2206)
                            _stmt_stack[-1].append(value_2207)
                            def value_2208(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_chunk_react_mjs_t2p_call_11920____50216d3e02(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2209 = capture0.get()
                                    value_2210 = _Cell(value_2209)
                                    return value_2208(value_2210)
                                return _Function(fn_chunk_react_mjs_t2p_call_11920____50216d3e02, invoke, clone, state._function_code(fn_chunk_react_mjs_t2p_call_11920____50216d3e02), (state, capture0,))
                            value_2211 = _roots.keep(value_2208(value_2207))
                            value_2212 = _Cell(value_2211)
                            _stmt_stack[-1].append(value_2212)
                            value_2213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2201, value_2202, value_2203, value_2204, value_2205, value_2212)
                            _stmt_stack[-1].append(value_2213)
                            local_t2p_l1478_9de4f182bf_2213 = value_2213
                            _roots.scopes[-1].append(local_t2p_l1478_9de4f182bf_2213)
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
                            value_2215 = local_t2p_l1476_18da7eec56_2196
                            value_2216 = _Cell(value_2215)
                            _stmt_stack[-1].append(value_2216)
                            value_2217 = local_t2p_l1477_e6f7eae089_2199
                            value_2218 = _Cell(value_2217)
                            _stmt_stack[-1].append(value_2218)
                            value_2219 = local_t2p_l1478_9de4f182bf_2213
                            value_2220 = _Cell(value_2219)
                            _stmt_stack[-1].append(value_2220)
                            value_2221 = _Cell(True)
                            _stmt_stack[-1].append(value_2221)
                            value_2222 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2216, value_2218, value_2220, value_2221)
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
                        value_2223 = local_t2p_l1478_9de4f182bf_2213
                        value_2224 = value_2223
                    value_2225 = _roots.keep(value_2224)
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
                        value_2226 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1479_a540d97b25_2226 = value_2226
                        _roots.scopes[-1].append(local_t2p_l1479_a540d97b25_2226)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2228 = "startTransition"
                        value_2229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2228,))
                        local_t2p_l1480_981f205935_2229 = value_2229
                        _roots.scopes[-1].append(local_t2p_l1480_981f205935_2229)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2231 = local_t2p_l1306_3a991e7162_133
                            value_2232 = _Cell(value_2231)
                            _stmt_stack[-1].append(value_2232)
                            value_2233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2232)
                            _stmt_stack[-1].append(value_2233)
                            local_t2p_l1481_4fb054f1df_2233 = value_2233
                            _roots.scopes[-1].append(local_t2p_l1481_4fb054f1df_2233)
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
                            value_2235 = local_t2p_l1479_a540d97b25_2226
                            value_2236 = _Cell(value_2235)
                            _stmt_stack[-1].append(value_2236)
                            value_2237 = local_t2p_l1480_981f205935_2229
                            value_2238 = _Cell(value_2237)
                            _stmt_stack[-1].append(value_2238)
                            value_2239 = local_t2p_l1481_4fb054f1df_2233
                            value_2240 = _Cell(value_2239)
                            _stmt_stack[-1].append(value_2240)
                            value_2241 = _Cell(True)
                            _stmt_stack[-1].append(value_2241)
                            value_2242 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2236, value_2238, value_2240, value_2241)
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
                        value_2243 = local_t2p_l1481_4fb054f1df_2233
                        value_2244 = value_2243
                    value_2245 = _roots.keep(value_2244)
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
                        value_2246 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1482_aa6db7a8dd_2246 = value_2246
                        _roots.scopes[-1].append(local_t2p_l1482_aa6db7a8dd_2246)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2248 = "unstable_useCacheRefresh"
                        value_2249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2248,))
                        local_t2p_l1483_6c868bb847_2249 = value_2249
                        _roots.scopes[-1].append(local_t2p_l1483_6c868bb847_2249)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2251 = _Cell("")
                            _stmt_stack[-1].append(value_2251)
                            value_2252 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2252)
                            value_2253 = _Cell("function(){return ReactSharedInternals.H.useCacheRefresh()}")
                            _stmt_stack[-1].append(value_2253)
                            value_2254 = _Cell(True)
                            _stmt_stack[-1].append(value_2254)
                            value_2255 = _Cell(True)
                            _stmt_stack[-1].append(value_2255)
                            value_2256 = local_t2p_l1327_535037eea0_322
                            value_2257 = _Cell(value_2256)
                            _stmt_stack[-1].append(value_2257)
                            def value_2258(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_caee31b77d92.fn_chunk_react_mjs_t2p_call_12093____0a22e3a033(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2259 = capture0.get()
                                    value_2260 = _Cell(value_2259)
                                    return value_2258(value_2260)
                                return _Function(unit_caee31b77d92.fn_chunk_react_mjs_t2p_call_12093____0a22e3a033, invoke, clone, state._function_code(unit_caee31b77d92.fn_chunk_react_mjs_t2p_call_12093____0a22e3a033), (state, capture0,))
                            value_2261 = _roots.keep(value_2258(value_2257))
                            value_2262 = _Cell(value_2261)
                            _stmt_stack[-1].append(value_2262)
                            value_2263 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2251, value_2252, value_2253, value_2254, value_2255, value_2262)
                            _stmt_stack[-1].append(value_2263)
                            local_t2p_l1484_3f2dd37de8_2263 = value_2263
                            _roots.scopes[-1].append(local_t2p_l1484_3f2dd37de8_2263)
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
                            value_2265 = local_t2p_l1482_aa6db7a8dd_2246
                            value_2266 = _Cell(value_2265)
                            _stmt_stack[-1].append(value_2266)
                            value_2267 = local_t2p_l1483_6c868bb847_2249
                            value_2268 = _Cell(value_2267)
                            _stmt_stack[-1].append(value_2268)
                            value_2269 = local_t2p_l1484_3f2dd37de8_2263
                            value_2270 = _Cell(value_2269)
                            _stmt_stack[-1].append(value_2270)
                            value_2271 = _Cell(True)
                            _stmt_stack[-1].append(value_2271)
                            value_2272 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2266, value_2268, value_2270, value_2271)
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
                        value_2273 = local_t2p_l1484_3f2dd37de8_2263
                        value_2274 = value_2273
                    value_2275 = _roots.keep(value_2274)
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
                        value_2276 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1485_573a8904c7_2276 = value_2276
                        _roots.scopes[-1].append(local_t2p_l1485_573a8904c7_2276)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2278 = "use"
                        value_2279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2278,))
                        local_t2p_l1486_be99b795f5_2279 = value_2279
                        _roots.scopes[-1].append(local_t2p_l1486_be99b795f5_2279)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2281 = _Cell("")
                            _stmt_stack[-1].append(value_2281)
                            value_2282 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2282)
                            value_2283 = _Cell("function(usable){return ReactSharedInternals.H.use(usable)}")
                            _stmt_stack[-1].append(value_2283)
                            value_2284 = _Cell(True)
                            _stmt_stack[-1].append(value_2284)
                            value_2285 = _Cell(True)
                            _stmt_stack[-1].append(value_2285)
                            value_2286 = local_t2p_l1327_535037eea0_322
                            value_2287 = _Cell(value_2286)
                            _stmt_stack[-1].append(value_2287)
                            def value_2288(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_18aded78191e.fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2289 = capture0.get()
                                    value_2290 = _Cell(value_2289)
                                    return value_2288(value_2290)
                                return _Function(unit_18aded78191e.fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234, invoke, clone, state._function_code(unit_18aded78191e.fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234), (state, capture0,))
                            value_2291 = _roots.keep(value_2288(value_2287))
                            value_2292 = _Cell(value_2291)
                            _stmt_stack[-1].append(value_2292)
                            value_2293 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2281, value_2282, value_2283, value_2284, value_2285, value_2292)
                            _stmt_stack[-1].append(value_2293)
                            local_t2p_l1487_b1015d86fd_2293 = value_2293
                            _roots.scopes[-1].append(local_t2p_l1487_b1015d86fd_2293)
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
                            value_2295 = local_t2p_l1485_573a8904c7_2276
                            value_2296 = _Cell(value_2295)
                            _stmt_stack[-1].append(value_2296)
                            value_2297 = local_t2p_l1486_be99b795f5_2279
                            value_2298 = _Cell(value_2297)
                            _stmt_stack[-1].append(value_2298)
                            value_2299 = local_t2p_l1487_b1015d86fd_2293
                            value_2300 = _Cell(value_2299)
                            _stmt_stack[-1].append(value_2300)
                            value_2301 = _Cell(True)
                            _stmt_stack[-1].append(value_2301)
                            value_2302 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2296, value_2298, value_2300, value_2301)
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
                        value_2303 = local_t2p_l1487_b1015d86fd_2293
                        value_2304 = value_2303
                    value_2305 = _roots.keep(value_2304)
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
                        value_2306 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1488_22110936e9_2306 = value_2306
                        _roots.scopes[-1].append(local_t2p_l1488_22110936e9_2306)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2308 = "useActionState"
                        value_2309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2308,))
                        local_t2p_l1489_0387b22330_2309 = value_2309
                        _roots.scopes[-1].append(local_t2p_l1489_0387b22330_2309)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2311 = _Cell("")
                            _stmt_stack[-1].append(value_2311)
                            value_2312 = _Cell(3.0)
                            _stmt_stack[-1].append(value_2312)
                            value_2313 = _Cell("function(action,initialState,permalink){return ReactSharedInternals.H.useActionState(action,initialState,permalink)}")
                            _stmt_stack[-1].append(value_2313)
                            value_2314 = _Cell(True)
                            _stmt_stack[-1].append(value_2314)
                            value_2315 = _Cell(True)
                            _stmt_stack[-1].append(value_2315)
                            value_2316 = local_t2p_l1327_535037eea0_322
                            value_2317 = _Cell(value_2316)
                            _stmt_stack[-1].append(value_2317)
                            def value_2318(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_12248____db97d2dfed(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2319 = capture0.get()
                                    value_2320 = _Cell(value_2319)
                                    return value_2318(value_2320)
                                return _Function(unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_12248____db97d2dfed, invoke, clone, state._function_code(unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_12248____db97d2dfed), (state, capture0,))
                            value_2321 = _roots.keep(value_2318(value_2317))
                            value_2322 = _Cell(value_2321)
                            _stmt_stack[-1].append(value_2322)
                            value_2323 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2311, value_2312, value_2313, value_2314, value_2315, value_2322)
                            _stmt_stack[-1].append(value_2323)
                            local_t2p_l1490_39ba8a5477_2323 = value_2323
                            _roots.scopes[-1].append(local_t2p_l1490_39ba8a5477_2323)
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
                            value_2325 = local_t2p_l1488_22110936e9_2306
                            value_2326 = _Cell(value_2325)
                            _stmt_stack[-1].append(value_2326)
                            value_2327 = local_t2p_l1489_0387b22330_2309
                            value_2328 = _Cell(value_2327)
                            _stmt_stack[-1].append(value_2328)
                            value_2329 = local_t2p_l1490_39ba8a5477_2323
                            value_2330 = _Cell(value_2329)
                            _stmt_stack[-1].append(value_2330)
                            value_2331 = _Cell(True)
                            _stmt_stack[-1].append(value_2331)
                            value_2332 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2326, value_2328, value_2330, value_2331)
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
                        value_2333 = local_t2p_l1490_39ba8a5477_2323
                        value_2334 = value_2333
                    value_2335 = _roots.keep(value_2334)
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
                        value_2336 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1491_dd7adf9f24_2336 = value_2336
                        _roots.scopes[-1].append(local_t2p_l1491_dd7adf9f24_2336)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2338 = "useCallback"
                        value_2339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2338,))
                        local_t2p_l1492_348720cefc_2339 = value_2339
                        _roots.scopes[-1].append(local_t2p_l1492_348720cefc_2339)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2341 = _Cell("")
                            _stmt_stack[-1].append(value_2341)
                            value_2342 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2342)
                            value_2343 = _Cell("function(callback,deps){return ReactSharedInternals.H.useCallback(callback,deps)}")
                            _stmt_stack[-1].append(value_2343)
                            value_2344 = _Cell(True)
                            _stmt_stack[-1].append(value_2344)
                            value_2345 = _Cell(True)
                            _stmt_stack[-1].append(value_2345)
                            value_2346 = local_t2p_l1327_535037eea0_322
                            value_2347 = _Cell(value_2346)
                            _stmt_stack[-1].append(value_2347)
                            def value_2348(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_448534836553.fn_chunk_react_mjs_t2p_call_12385____3145725cd5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2349 = capture0.get()
                                    value_2350 = _Cell(value_2349)
                                    return value_2348(value_2350)
                                return _Function(unit_448534836553.fn_chunk_react_mjs_t2p_call_12385____3145725cd5, invoke, clone, state._function_code(unit_448534836553.fn_chunk_react_mjs_t2p_call_12385____3145725cd5), (state, capture0,))
                            value_2351 = _roots.keep(value_2348(value_2347))
                            value_2352 = _Cell(value_2351)
                            _stmt_stack[-1].append(value_2352)
                            value_2353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2341, value_2342, value_2343, value_2344, value_2345, value_2352)
                            _stmt_stack[-1].append(value_2353)
                            local_t2p_l1493_3e03d262cd_2353 = value_2353
                            _roots.scopes[-1].append(local_t2p_l1493_3e03d262cd_2353)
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
                            value_2355 = local_t2p_l1491_dd7adf9f24_2336
                            value_2356 = _Cell(value_2355)
                            _stmt_stack[-1].append(value_2356)
                            value_2357 = local_t2p_l1492_348720cefc_2339
                            value_2358 = _Cell(value_2357)
                            _stmt_stack[-1].append(value_2358)
                            value_2359 = local_t2p_l1493_3e03d262cd_2353
                            value_2360 = _Cell(value_2359)
                            _stmt_stack[-1].append(value_2360)
                            value_2361 = _Cell(True)
                            _stmt_stack[-1].append(value_2361)
                            value_2362 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2356, value_2358, value_2360, value_2361)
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
                        value_2363 = local_t2p_l1493_3e03d262cd_2353
                        value_2364 = value_2363
                    value_2365 = _roots.keep(value_2364)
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
                        value_2366 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1494_94e871ed7a_2366 = value_2366
                        _roots.scopes[-1].append(local_t2p_l1494_94e871ed7a_2366)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2368 = "useContext"
                        value_2369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2368,))
                        local_t2p_l1495_4f1b626b35_2369 = value_2369
                        _roots.scopes[-1].append(local_t2p_l1495_4f1b626b35_2369)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2371 = _Cell("")
                            _stmt_stack[-1].append(value_2371)
                            value_2372 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2372)
                            value_2373 = _Cell("function(Context){return ReactSharedInternals.H.useContext(Context)}")
                            _stmt_stack[-1].append(value_2373)
                            value_2374 = _Cell(True)
                            _stmt_stack[-1].append(value_2374)
                            value_2375 = _Cell(True)
                            _stmt_stack[-1].append(value_2375)
                            value_2376 = local_t2p_l1327_535037eea0_322
                            value_2377 = _Cell(value_2376)
                            _stmt_stack[-1].append(value_2377)
                            def value_2378(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_18aded78191e.fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2379 = capture0.get()
                                    value_2380 = _Cell(value_2379)
                                    return value_2378(value_2380)
                                return _Function(unit_18aded78191e.fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8, invoke, clone, state._function_code(unit_18aded78191e.fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8), (state, capture0,))
                            value_2381 = _roots.keep(value_2378(value_2377))
                            value_2382 = _Cell(value_2381)
                            _stmt_stack[-1].append(value_2382)
                            value_2383 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2371, value_2372, value_2373, value_2374, value_2375, value_2382)
                            _stmt_stack[-1].append(value_2383)
                            local_t2p_l1496_8947c97303_2383 = value_2383
                            _roots.scopes[-1].append(local_t2p_l1496_8947c97303_2383)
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
                            value_2385 = local_t2p_l1494_94e871ed7a_2366
                            value_2386 = _Cell(value_2385)
                            _stmt_stack[-1].append(value_2386)
                            value_2387 = local_t2p_l1495_4f1b626b35_2369
                            value_2388 = _Cell(value_2387)
                            _stmt_stack[-1].append(value_2388)
                            value_2389 = local_t2p_l1496_8947c97303_2383
                            value_2390 = _Cell(value_2389)
                            _stmt_stack[-1].append(value_2390)
                            value_2391 = _Cell(True)
                            _stmt_stack[-1].append(value_2391)
                            value_2392 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2386, value_2388, value_2390, value_2391)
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
                        value_2393 = local_t2p_l1496_8947c97303_2383
                        value_2394 = value_2393
                    value_2395 = _roots.keep(value_2394)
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
                        value_2396 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1497_9cb091352b_2396 = value_2396
                        _roots.scopes[-1].append(local_t2p_l1497_9cb091352b_2396)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2398 = "useDebugValue"
                        value_2399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2398,))
                        local_t2p_l1498_b2674d39a4_2399 = value_2399
                        _roots.scopes[-1].append(local_t2p_l1498_b2674d39a4_2399)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2401 = _Cell("")
                            _stmt_stack[-1].append(value_2401)
                            value_2402 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2402)
                            value_2403 = _Cell("function(){}")
                            _stmt_stack[-1].append(value_2403)
                            value_2404 = _Cell(True)
                            _stmt_stack[-1].append(value_2404)
                            value_2405 = _Cell(True)
                            _stmt_stack[-1].append(value_2405)
                            def value_2406():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_12577____ff86766bc3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_2406()
                                return _Function(unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_12577____ff86766bc3, invoke, clone, state._function_code(unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_12577____ff86766bc3), (state, ))
                            value_2407 = _roots.keep(value_2406())
                            value_2408 = _Cell(value_2407)
                            _stmt_stack[-1].append(value_2408)
                            value_2409 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2401, value_2402, value_2403, value_2404, value_2405, value_2408)
                            _stmt_stack[-1].append(value_2409)
                            local_t2p_l1499_42784488eb_2409 = value_2409
                            _roots.scopes[-1].append(local_t2p_l1499_42784488eb_2409)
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
                            value_2411 = local_t2p_l1497_9cb091352b_2396
                            value_2412 = _Cell(value_2411)
                            _stmt_stack[-1].append(value_2412)
                            value_2413 = local_t2p_l1498_b2674d39a4_2399
                            value_2414 = _Cell(value_2413)
                            _stmt_stack[-1].append(value_2414)
                            value_2415 = local_t2p_l1499_42784488eb_2409
                            value_2416 = _Cell(value_2415)
                            _stmt_stack[-1].append(value_2416)
                            value_2417 = _Cell(True)
                            _stmt_stack[-1].append(value_2417)
                            value_2418 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2412, value_2414, value_2416, value_2417)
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
                        value_2419 = local_t2p_l1499_42784488eb_2409
                        value_2420 = value_2419
                    value_2421 = _roots.keep(value_2420)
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
                        value_2422 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1500_256fbf4309_2422 = value_2422
                        _roots.scopes[-1].append(local_t2p_l1500_256fbf4309_2422)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2424 = "useDeferredValue"
                        value_2425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2424,))
                        local_t2p_l1501_29f929da22_2425 = value_2425
                        _roots.scopes[-1].append(local_t2p_l1501_29f929da22_2425)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2427 = _Cell("")
                            _stmt_stack[-1].append(value_2427)
                            value_2428 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2428)
                            value_2429 = _Cell("function(value,initialValue){return ReactSharedInternals.H.useDeferredValue(value,initialValue)}")
                            _stmt_stack[-1].append(value_2429)
                            value_2430 = _Cell(True)
                            _stmt_stack[-1].append(value_2430)
                            value_2431 = _Cell(True)
                            _stmt_stack[-1].append(value_2431)
                            value_2432 = local_t2p_l1327_535037eea0_322
                            value_2433 = _Cell(value_2432)
                            _stmt_stack[-1].append(value_2433)
                            def value_2434(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_12615____e93b1c9d3a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2435 = capture0.get()
                                    value_2436 = _Cell(value_2435)
                                    return value_2434(value_2436)
                                return _Function(unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_12615____e93b1c9d3a, invoke, clone, state._function_code(unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_12615____e93b1c9d3a), (state, capture0,))
                            value_2437 = _roots.keep(value_2434(value_2433))
                            value_2438 = _Cell(value_2437)
                            _stmt_stack[-1].append(value_2438)
                            value_2439 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2427, value_2428, value_2429, value_2430, value_2431, value_2438)
                            _stmt_stack[-1].append(value_2439)
                            local_t2p_l1502_4282b984c5_2439 = value_2439
                            _roots.scopes[-1].append(local_t2p_l1502_4282b984c5_2439)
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
                            value_2441 = local_t2p_l1500_256fbf4309_2422
                            value_2442 = _Cell(value_2441)
                            _stmt_stack[-1].append(value_2442)
                            value_2443 = local_t2p_l1501_29f929da22_2425
                            value_2444 = _Cell(value_2443)
                            _stmt_stack[-1].append(value_2444)
                            value_2445 = local_t2p_l1502_4282b984c5_2439
                            value_2446 = _Cell(value_2445)
                            _stmt_stack[-1].append(value_2446)
                            value_2447 = _Cell(True)
                            _stmt_stack[-1].append(value_2447)
                            value_2448 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2442, value_2444, value_2446, value_2447)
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
                        value_2449 = local_t2p_l1502_4282b984c5_2439
                        value_2450 = value_2449
                    value_2451 = _roots.keep(value_2450)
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
                        value_2452 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1503_c15165fe78_2452 = value_2452
                        _roots.scopes[-1].append(local_t2p_l1503_c15165fe78_2452)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2454 = "useEffect"
                        value_2455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2454,))
                        local_t2p_l1504_5bcf5dec1c_2455 = value_2455
                        _roots.scopes[-1].append(local_t2p_l1504_5bcf5dec1c_2455)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2457 = _Cell("")
                            _stmt_stack[-1].append(value_2457)
                            value_2458 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2458)
                            value_2459 = _Cell("function(create,deps){return ReactSharedInternals.H.useEffect(create,deps)}")
                            _stmt_stack[-1].append(value_2459)
                            value_2460 = _Cell(True)
                            _stmt_stack[-1].append(value_2460)
                            value_2461 = _Cell(True)
                            _stmt_stack[-1].append(value_2461)
                            value_2462 = local_t2p_l1327_535037eea0_322
                            value_2463 = _Cell(value_2462)
                            _stmt_stack[-1].append(value_2463)
                            def value_2464(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_a0352038d6de.fn_chunk_react_mjs_t2p_call_12730____e6549667d9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2465 = capture0.get()
                                    value_2466 = _Cell(value_2465)
                                    return value_2464(value_2466)
                                return _Function(unit_a0352038d6de.fn_chunk_react_mjs_t2p_call_12730____e6549667d9, invoke, clone, state._function_code(unit_a0352038d6de.fn_chunk_react_mjs_t2p_call_12730____e6549667d9), (state, capture0,))
                            value_2467 = _roots.keep(value_2464(value_2463))
                            value_2468 = _Cell(value_2467)
                            _stmt_stack[-1].append(value_2468)
                            value_2469 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2457, value_2458, value_2459, value_2460, value_2461, value_2468)
                            _stmt_stack[-1].append(value_2469)
                            local_t2p_l1505_d5ef840ef8_2469 = value_2469
                            _roots.scopes[-1].append(local_t2p_l1505_d5ef840ef8_2469)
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
                            value_2471 = local_t2p_l1503_c15165fe78_2452
                            value_2472 = _Cell(value_2471)
                            _stmt_stack[-1].append(value_2472)
                            value_2473 = local_t2p_l1504_5bcf5dec1c_2455
                            value_2474 = _Cell(value_2473)
                            _stmt_stack[-1].append(value_2474)
                            value_2475 = local_t2p_l1505_d5ef840ef8_2469
                            value_2476 = _Cell(value_2475)
                            _stmt_stack[-1].append(value_2476)
                            value_2477 = _Cell(True)
                            _stmt_stack[-1].append(value_2477)
                            value_2478 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2472, value_2474, value_2476, value_2477)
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
                        value_2479 = local_t2p_l1505_d5ef840ef8_2469
                        value_2480 = value_2479
                    value_2481 = _roots.keep(value_2480)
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
                        value_2482 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1506_64be332e84_2482 = value_2482
                        _roots.scopes[-1].append(local_t2p_l1506_64be332e84_2482)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2484 = "useEffectEvent"
                        value_2485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2484,))
                        local_t2p_l1507_9728d5a870_2485 = value_2485
                        _roots.scopes[-1].append(local_t2p_l1507_9728d5a870_2485)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2487 = _Cell("")
                            _stmt_stack[-1].append(value_2487)
                            value_2488 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2488)
                            value_2489 = _Cell("function(callback){return ReactSharedInternals.H.useEffectEvent(callback)}")
                            _stmt_stack[-1].append(value_2489)
                            value_2490 = _Cell(True)
                            _stmt_stack[-1].append(value_2490)
                            value_2491 = _Cell(True)
                            _stmt_stack[-1].append(value_2491)
                            value_2492 = local_t2p_l1327_535037eea0_322
                            value_2493 = _Cell(value_2492)
                            _stmt_stack[-1].append(value_2493)
                            def value_2494(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_12829____f9d9ffea6b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2495 = capture0.get()
                                    value_2496 = _Cell(value_2495)
                                    return value_2494(value_2496)
                                return _Function(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_12829____f9d9ffea6b, invoke, clone, state._function_code(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_12829____f9d9ffea6b), (state, capture0,))
                            value_2497 = _roots.keep(value_2494(value_2493))
                            value_2498 = _Cell(value_2497)
                            _stmt_stack[-1].append(value_2498)
                            value_2499 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2487, value_2488, value_2489, value_2490, value_2491, value_2498)
                            _stmt_stack[-1].append(value_2499)
                            local_t2p_l1508_b6b480bde9_2499 = value_2499
                            _roots.scopes[-1].append(local_t2p_l1508_b6b480bde9_2499)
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
                            value_2501 = local_t2p_l1506_64be332e84_2482
                            value_2502 = _Cell(value_2501)
                            _stmt_stack[-1].append(value_2502)
                            value_2503 = local_t2p_l1507_9728d5a870_2485
                            value_2504 = _Cell(value_2503)
                            _stmt_stack[-1].append(value_2504)
                            value_2505 = local_t2p_l1508_b6b480bde9_2499
                            value_2506 = _Cell(value_2505)
                            _stmt_stack[-1].append(value_2506)
                            value_2507 = _Cell(True)
                            _stmt_stack[-1].append(value_2507)
                            value_2508 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2502, value_2504, value_2506, value_2507)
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
                        value_2509 = local_t2p_l1508_b6b480bde9_2499
                        value_2510 = value_2509
                    value_2511 = _roots.keep(value_2510)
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
                        value_2512 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1509_b53483743d_2512 = value_2512
                        _roots.scopes[-1].append(local_t2p_l1509_b53483743d_2512)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2514 = "useId"
                        value_2515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2514,))
                        local_t2p_l1510_6138a3bfe8_2515 = value_2515
                        _roots.scopes[-1].append(local_t2p_l1510_6138a3bfe8_2515)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2517 = _Cell("")
                            _stmt_stack[-1].append(value_2517)
                            value_2518 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2518)
                            value_2519 = _Cell("function(){return ReactSharedInternals.H.useId()}")
                            _stmt_stack[-1].append(value_2519)
                            value_2520 = _Cell(True)
                            _stmt_stack[-1].append(value_2520)
                            value_2521 = _Cell(True)
                            _stmt_stack[-1].append(value_2521)
                            value_2522 = local_t2p_l1327_535037eea0_322
                            value_2523 = _Cell(value_2522)
                            _stmt_stack[-1].append(value_2523)
                            def value_2524(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_12918____bc7add3acc(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2525 = capture0.get()
                                    value_2526 = _Cell(value_2525)
                                    return value_2524(value_2526)
                                return _Function(unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_12918____bc7add3acc, invoke, clone, state._function_code(unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_12918____bc7add3acc), (state, capture0,))
                            value_2527 = _roots.keep(value_2524(value_2523))
                            value_2528 = _Cell(value_2527)
                            _stmt_stack[-1].append(value_2528)
                            value_2529 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2517, value_2518, value_2519, value_2520, value_2521, value_2528)
                            _stmt_stack[-1].append(value_2529)
                            local_t2p_l1511_ccf4a2c3c8_2529 = value_2529
                            _roots.scopes[-1].append(local_t2p_l1511_ccf4a2c3c8_2529)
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
                            value_2531 = local_t2p_l1509_b53483743d_2512
                            value_2532 = _Cell(value_2531)
                            _stmt_stack[-1].append(value_2532)
                            value_2533 = local_t2p_l1510_6138a3bfe8_2515
                            value_2534 = _Cell(value_2533)
                            _stmt_stack[-1].append(value_2534)
                            value_2535 = local_t2p_l1511_ccf4a2c3c8_2529
                            value_2536 = _Cell(value_2535)
                            _stmt_stack[-1].append(value_2536)
                            value_2537 = _Cell(True)
                            _stmt_stack[-1].append(value_2537)
                            value_2538 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2532, value_2534, value_2536, value_2537)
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
                        value_2539 = local_t2p_l1511_ccf4a2c3c8_2529
                        value_2540 = value_2539
                    value_2541 = _roots.keep(value_2540)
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
                        value_2542 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1512_9bdb08a4b7_2542 = value_2542
                        _roots.scopes[-1].append(local_t2p_l1512_9bdb08a4b7_2542)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2544 = "useImperativeHandle"
                        value_2545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2544,))
                        local_t2p_l1513_dfad8940a9_2545 = value_2545
                        _roots.scopes[-1].append(local_t2p_l1513_dfad8940a9_2545)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2547 = _Cell("")
                            _stmt_stack[-1].append(value_2547)
                            value_2548 = _Cell(3.0)
                            _stmt_stack[-1].append(value_2548)
                            value_2549 = _Cell("function(ref,create,deps){return ReactSharedInternals.H.useImperativeHandle(ref,create,deps)}")
                            _stmt_stack[-1].append(value_2549)
                            value_2550 = _Cell(True)
                            _stmt_stack[-1].append(value_2550)
                            value_2551 = _Cell(True)
                            _stmt_stack[-1].append(value_2551)
                            value_2552 = local_t2p_l1327_535037eea0_322
                            value_2553 = _Cell(value_2552)
                            _stmt_stack[-1].append(value_2553)
                            def value_2554(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_12996____df94d268a5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2555 = capture0.get()
                                    value_2556 = _Cell(value_2555)
                                    return value_2554(value_2556)
                                return _Function(unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_12996____df94d268a5, invoke, clone, state._function_code(unit_b52cec155b0d.fn_chunk_react_mjs_t2p_call_12996____df94d268a5), (state, capture0,))
                            value_2557 = _roots.keep(value_2554(value_2553))
                            value_2558 = _Cell(value_2557)
                            _stmt_stack[-1].append(value_2558)
                            value_2559 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2547, value_2548, value_2549, value_2550, value_2551, value_2558)
                            _stmt_stack[-1].append(value_2559)
                            local_t2p_l1514_fb6db232c5_2559 = value_2559
                            _roots.scopes[-1].append(local_t2p_l1514_fb6db232c5_2559)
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
                            value_2561 = local_t2p_l1512_9bdb08a4b7_2542
                            value_2562 = _Cell(value_2561)
                            _stmt_stack[-1].append(value_2562)
                            value_2563 = local_t2p_l1513_dfad8940a9_2545
                            value_2564 = _Cell(value_2563)
                            _stmt_stack[-1].append(value_2564)
                            value_2565 = local_t2p_l1514_fb6db232c5_2559
                            value_2566 = _Cell(value_2565)
                            _stmt_stack[-1].append(value_2566)
                            value_2567 = _Cell(True)
                            _stmt_stack[-1].append(value_2567)
                            value_2568 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2562, value_2564, value_2566, value_2567)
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
                        value_2569 = local_t2p_l1514_fb6db232c5_2559
                        value_2570 = value_2569
                    value_2571 = _roots.keep(value_2570)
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
                        value_2572 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1515_03dadc0f6a_2572 = value_2572
                        _roots.scopes[-1].append(local_t2p_l1515_03dadc0f6a_2572)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2574 = "useInsertionEffect"
                        value_2575 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2574,))
                        local_t2p_l1516_06f61a9aa2_2575 = value_2575
                        _roots.scopes[-1].append(local_t2p_l1516_06f61a9aa2_2575)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2577 = _Cell("")
                            _stmt_stack[-1].append(value_2577)
                            value_2578 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2578)
                            value_2579 = _Cell("function(create,deps){return ReactSharedInternals.H.useInsertionEffect(create,deps)}")
                            _stmt_stack[-1].append(value_2579)
                            value_2580 = _Cell(True)
                            _stmt_stack[-1].append(value_2580)
                            value_2581 = _Cell(True)
                            _stmt_stack[-1].append(value_2581)
                            value_2582 = local_t2p_l1327_535037eea0_322
                            value_2583 = _Cell(value_2582)
                            _stmt_stack[-1].append(value_2583)
                            def value_2584(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_f7fbc2355203.fn_chunk_react_mjs_t2p_call_13117____cfaedeeb1a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2585 = capture0.get()
                                    value_2586 = _Cell(value_2585)
                                    return value_2584(value_2586)
                                return _Function(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_call_13117____cfaedeeb1a, invoke, clone, state._function_code(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_call_13117____cfaedeeb1a), (state, capture0,))
                            value_2587 = _roots.keep(value_2584(value_2583))
                            value_2588 = _Cell(value_2587)
                            _stmt_stack[-1].append(value_2588)
                            value_2589 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2577, value_2578, value_2579, value_2580, value_2581, value_2588)
                            _stmt_stack[-1].append(value_2589)
                            local_t2p_l1517_e1e7112b94_2589 = value_2589
                            _roots.scopes[-1].append(local_t2p_l1517_e1e7112b94_2589)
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
                            value_2591 = local_t2p_l1515_03dadc0f6a_2572
                            value_2592 = _Cell(value_2591)
                            _stmt_stack[-1].append(value_2592)
                            value_2593 = local_t2p_l1516_06f61a9aa2_2575
                            value_2594 = _Cell(value_2593)
                            _stmt_stack[-1].append(value_2594)
                            value_2595 = local_t2p_l1517_e1e7112b94_2589
                            value_2596 = _Cell(value_2595)
                            _stmt_stack[-1].append(value_2596)
                            value_2597 = _Cell(True)
                            _stmt_stack[-1].append(value_2597)
                            value_2598 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2592, value_2594, value_2596, value_2597)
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
                        value_2599 = local_t2p_l1517_e1e7112b94_2589
                        value_2600 = value_2599
                    value_2601 = _roots.keep(value_2600)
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
                        value_2602 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1518_a18278d261_2602 = value_2602
                        _roots.scopes[-1].append(local_t2p_l1518_a18278d261_2602)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2604 = "useLayoutEffect"
                        value_2605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2604,))
                        local_t2p_l1519_3a6d5b8c39_2605 = value_2605
                        _roots.scopes[-1].append(local_t2p_l1519_3a6d5b8c39_2605)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2607 = _Cell("")
                            _stmt_stack[-1].append(value_2607)
                            value_2608 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2608)
                            value_2609 = _Cell("function(create,deps){return ReactSharedInternals.H.useLayoutEffect(create,deps)}")
                            _stmt_stack[-1].append(value_2609)
                            value_2610 = _Cell(True)
                            _stmt_stack[-1].append(value_2610)
                            value_2611 = _Cell(True)
                            _stmt_stack[-1].append(value_2611)
                            value_2612 = local_t2p_l1327_535037eea0_322
                            value_2613 = _Cell(value_2612)
                            _stmt_stack[-1].append(value_2613)
                            def value_2614(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_18aded78191e.fn_chunk_react_mjs_t2p_call_13226____74b524c9c5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2615 = capture0.get()
                                    value_2616 = _Cell(value_2615)
                                    return value_2614(value_2616)
                                return _Function(unit_18aded78191e.fn_chunk_react_mjs_t2p_call_13226____74b524c9c5, invoke, clone, state._function_code(unit_18aded78191e.fn_chunk_react_mjs_t2p_call_13226____74b524c9c5), (state, capture0,))
                            value_2617 = _roots.keep(value_2614(value_2613))
                            value_2618 = _Cell(value_2617)
                            _stmt_stack[-1].append(value_2618)
                            value_2619 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2607, value_2608, value_2609, value_2610, value_2611, value_2618)
                            _stmt_stack[-1].append(value_2619)
                            local_t2p_l1520_c39725d8eb_2619 = value_2619
                            _roots.scopes[-1].append(local_t2p_l1520_c39725d8eb_2619)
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
                            value_2621 = local_t2p_l1518_a18278d261_2602
                            value_2622 = _Cell(value_2621)
                            _stmt_stack[-1].append(value_2622)
                            value_2623 = local_t2p_l1519_3a6d5b8c39_2605
                            value_2624 = _Cell(value_2623)
                            _stmt_stack[-1].append(value_2624)
                            value_2625 = local_t2p_l1520_c39725d8eb_2619
                            value_2626 = _Cell(value_2625)
                            _stmt_stack[-1].append(value_2626)
                            value_2627 = _Cell(True)
                            _stmt_stack[-1].append(value_2627)
                            value_2628 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2622, value_2624, value_2626, value_2627)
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
                        value_2629 = local_t2p_l1520_c39725d8eb_2619
                        value_2630 = value_2629
                    value_2631 = _roots.keep(value_2630)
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
                        value_2632 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1521_01997123cb_2632 = value_2632
                        _roots.scopes[-1].append(local_t2p_l1521_01997123cb_2632)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2634 = "useMemo"
                        value_2635 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2634,))
                        local_t2p_l1522_212f692a1a_2635 = value_2635
                        _roots.scopes[-1].append(local_t2p_l1522_212f692a1a_2635)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2637 = _Cell("")
                            _stmt_stack[-1].append(value_2637)
                            value_2638 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2638)
                            value_2639 = _Cell("function(create,deps){return ReactSharedInternals.H.useMemo(create,deps)}")
                            _stmt_stack[-1].append(value_2639)
                            value_2640 = _Cell(True)
                            _stmt_stack[-1].append(value_2640)
                            value_2641 = _Cell(True)
                            _stmt_stack[-1].append(value_2641)
                            value_2642 = local_t2p_l1327_535037eea0_322
                            value_2643 = _Cell(value_2642)
                            _stmt_stack[-1].append(value_2643)
                            def value_2644(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_448534836553.fn_chunk_react_mjs_t2p_call_13324____6f2d177e33(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2645 = capture0.get()
                                    value_2646 = _Cell(value_2645)
                                    return value_2644(value_2646)
                                return _Function(unit_448534836553.fn_chunk_react_mjs_t2p_call_13324____6f2d177e33, invoke, clone, state._function_code(unit_448534836553.fn_chunk_react_mjs_t2p_call_13324____6f2d177e33), (state, capture0,))
                            value_2647 = _roots.keep(value_2644(value_2643))
                            value_2648 = _Cell(value_2647)
                            _stmt_stack[-1].append(value_2648)
                            value_2649 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2637, value_2638, value_2639, value_2640, value_2641, value_2648)
                            _stmt_stack[-1].append(value_2649)
                            local_t2p_l1523_60ece38d42_2649 = value_2649
                            _roots.scopes[-1].append(local_t2p_l1523_60ece38d42_2649)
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
                            value_2651 = local_t2p_l1521_01997123cb_2632
                            value_2652 = _Cell(value_2651)
                            _stmt_stack[-1].append(value_2652)
                            value_2653 = local_t2p_l1522_212f692a1a_2635
                            value_2654 = _Cell(value_2653)
                            _stmt_stack[-1].append(value_2654)
                            value_2655 = local_t2p_l1523_60ece38d42_2649
                            value_2656 = _Cell(value_2655)
                            _stmt_stack[-1].append(value_2656)
                            value_2657 = _Cell(True)
                            _stmt_stack[-1].append(value_2657)
                            value_2658 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2652, value_2654, value_2656, value_2657)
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
                        value_2659 = local_t2p_l1523_60ece38d42_2649
                        value_2660 = value_2659
                    value_2661 = _roots.keep(value_2660)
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
                        value_2662 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1524_0d5aecad37_2662 = value_2662
                        _roots.scopes[-1].append(local_t2p_l1524_0d5aecad37_2662)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2664 = "useOptimistic"
                        value_2665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2664,))
                        local_t2p_l1525_6ce5f32d6a_2665 = value_2665
                        _roots.scopes[-1].append(local_t2p_l1525_6ce5f32d6a_2665)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2667 = _Cell("")
                            _stmt_stack[-1].append(value_2667)
                            value_2668 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2668)
                            value_2669 = _Cell("function(passthrough,reducer){return ReactSharedInternals.H.useOptimistic(passthrough,reducer)}")
                            _stmt_stack[-1].append(value_2669)
                            value_2670 = _Cell(True)
                            _stmt_stack[-1].append(value_2670)
                            value_2671 = _Cell(True)
                            _stmt_stack[-1].append(value_2671)
                            value_2672 = local_t2p_l1327_535037eea0_322
                            value_2673 = _Cell(value_2672)
                            _stmt_stack[-1].append(value_2673)
                            def value_2674(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_caee31b77d92.fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2675 = capture0.get()
                                    value_2676 = _Cell(value_2675)
                                    return value_2674(value_2676)
                                return _Function(unit_caee31b77d92.fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e, invoke, clone, state._function_code(unit_caee31b77d92.fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e), (state, capture0,))
                            value_2677 = _roots.keep(value_2674(value_2673))
                            value_2678 = _Cell(value_2677)
                            _stmt_stack[-1].append(value_2678)
                            value_2679 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2667, value_2668, value_2669, value_2670, value_2671, value_2678)
                            _stmt_stack[-1].append(value_2679)
                            local_t2p_l1526_ae5860fdbb_2679 = value_2679
                            _roots.scopes[-1].append(local_t2p_l1526_ae5860fdbb_2679)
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
                            value_2681 = local_t2p_l1524_0d5aecad37_2662
                            value_2682 = _Cell(value_2681)
                            _stmt_stack[-1].append(value_2682)
                            value_2683 = local_t2p_l1525_6ce5f32d6a_2665
                            value_2684 = _Cell(value_2683)
                            _stmt_stack[-1].append(value_2684)
                            value_2685 = local_t2p_l1526_ae5860fdbb_2679
                            value_2686 = _Cell(value_2685)
                            _stmt_stack[-1].append(value_2686)
                            value_2687 = _Cell(True)
                            _stmt_stack[-1].append(value_2687)
                            value_2688 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2682, value_2684, value_2686, value_2687)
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
                        value_2689 = local_t2p_l1526_ae5860fdbb_2679
                        value_2690 = value_2689
                    value_2691 = _roots.keep(value_2690)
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
                        value_2692 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1527_b5c3df7bb0_2692 = value_2692
                        _roots.scopes[-1].append(local_t2p_l1527_b5c3df7bb0_2692)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2694 = "useReducer"
                        value_2695 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2694,))
                        local_t2p_l1528_573427bb05_2695 = value_2695
                        _roots.scopes[-1].append(local_t2p_l1528_573427bb05_2695)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2697 = _Cell("")
                            _stmt_stack[-1].append(value_2697)
                            value_2698 = _Cell(3.0)
                            _stmt_stack[-1].append(value_2698)
                            value_2699 = _Cell("function(reducer,initialArg,init){return ReactSharedInternals.H.useReducer(reducer,initialArg,init)}")
                            _stmt_stack[-1].append(value_2699)
                            value_2700 = _Cell(True)
                            _stmt_stack[-1].append(value_2700)
                            value_2701 = _Cell(True)
                            _stmt_stack[-1].append(value_2701)
                            value_2702 = local_t2p_l1327_535037eea0_322
                            value_2703 = _Cell(value_2702)
                            _stmt_stack[-1].append(value_2703)
                            def value_2704(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_13535____1388e32925(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2705 = capture0.get()
                                    value_2706 = _Cell(value_2705)
                                    return value_2704(value_2706)
                                return _Function(unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_13535____1388e32925, invoke, clone, state._function_code(unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_call_13535____1388e32925), (state, capture0,))
                            value_2707 = _roots.keep(value_2704(value_2703))
                            value_2708 = _Cell(value_2707)
                            _stmt_stack[-1].append(value_2708)
                            value_2709 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2697, value_2698, value_2699, value_2700, value_2701, value_2708)
                            _stmt_stack[-1].append(value_2709)
                            local_t2p_l1529_2cdfe32e2a_2709 = value_2709
                            _roots.scopes[-1].append(local_t2p_l1529_2cdfe32e2a_2709)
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
                            value_2711 = local_t2p_l1527_b5c3df7bb0_2692
                            value_2712 = _Cell(value_2711)
                            _stmt_stack[-1].append(value_2712)
                            value_2713 = local_t2p_l1528_573427bb05_2695
                            value_2714 = _Cell(value_2713)
                            _stmt_stack[-1].append(value_2714)
                            value_2715 = local_t2p_l1529_2cdfe32e2a_2709
                            value_2716 = _Cell(value_2715)
                            _stmt_stack[-1].append(value_2716)
                            value_2717 = _Cell(True)
                            _stmt_stack[-1].append(value_2717)
                            value_2718 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2712, value_2714, value_2716, value_2717)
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
                        value_2719 = local_t2p_l1529_2cdfe32e2a_2709
                        value_2720 = value_2719
                    value_2721 = _roots.keep(value_2720)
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
                        value_2722 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1530_bff00b1b89_2722 = value_2722
                        _roots.scopes[-1].append(local_t2p_l1530_bff00b1b89_2722)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2724 = "useRef"
                        value_2725 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2724,))
                        local_t2p_l1531_b5bcb4915c_2725 = value_2725
                        _roots.scopes[-1].append(local_t2p_l1531_b5bcb4915c_2725)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2727 = _Cell("")
                            _stmt_stack[-1].append(value_2727)
                            value_2728 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2728)
                            value_2729 = _Cell("function(initialValue){return ReactSharedInternals.H.useRef(initialValue)}")
                            _stmt_stack[-1].append(value_2729)
                            value_2730 = _Cell(True)
                            _stmt_stack[-1].append(value_2730)
                            value_2731 = _Cell(True)
                            _stmt_stack[-1].append(value_2731)
                            value_2732 = local_t2p_l1327_535037eea0_322
                            value_2733 = _Cell(value_2732)
                            _stmt_stack[-1].append(value_2733)
                            def value_2734(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_a0352038d6de.fn_chunk_react_mjs_t2p_call_13651____36eb1aae6c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2735 = capture0.get()
                                    value_2736 = _Cell(value_2735)
                                    return value_2734(value_2736)
                                return _Function(unit_a0352038d6de.fn_chunk_react_mjs_t2p_call_13651____36eb1aae6c, invoke, clone, state._function_code(unit_a0352038d6de.fn_chunk_react_mjs_t2p_call_13651____36eb1aae6c), (state, capture0,))
                            value_2737 = _roots.keep(value_2734(value_2733))
                            value_2738 = _Cell(value_2737)
                            _stmt_stack[-1].append(value_2738)
                            value_2739 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2727, value_2728, value_2729, value_2730, value_2731, value_2738)
                            _stmt_stack[-1].append(value_2739)
                            local_t2p_l1532_3de3f6f628_2739 = value_2739
                            _roots.scopes[-1].append(local_t2p_l1532_3de3f6f628_2739)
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
                            value_2741 = local_t2p_l1530_bff00b1b89_2722
                            value_2742 = _Cell(value_2741)
                            _stmt_stack[-1].append(value_2742)
                            value_2743 = local_t2p_l1531_b5bcb4915c_2725
                            value_2744 = _Cell(value_2743)
                            _stmt_stack[-1].append(value_2744)
                            value_2745 = local_t2p_l1532_3de3f6f628_2739
                            value_2746 = _Cell(value_2745)
                            _stmt_stack[-1].append(value_2746)
                            value_2747 = _Cell(True)
                            _stmt_stack[-1].append(value_2747)
                            value_2748 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2742, value_2744, value_2746, value_2747)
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
                        value_2749 = local_t2p_l1532_3de3f6f628_2739
                        value_2750 = value_2749
                    value_2751 = _roots.keep(value_2750)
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
                        value_2752 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1533_4e7cc570f9_2752 = value_2752
                        _roots.scopes[-1].append(local_t2p_l1533_4e7cc570f9_2752)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2754 = "useState"
                        value_2755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2754,))
                        local_t2p_l1534_2f0126af09_2755 = value_2755
                        _roots.scopes[-1].append(local_t2p_l1534_2f0126af09_2755)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2757 = _Cell("")
                            _stmt_stack[-1].append(value_2757)
                            value_2758 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2758)
                            value_2759 = _Cell("function(initialState){return ReactSharedInternals.H.useState(initialState)}")
                            _stmt_stack[-1].append(value_2759)
                            value_2760 = _Cell(True)
                            _stmt_stack[-1].append(value_2760)
                            value_2761 = _Cell(True)
                            _stmt_stack[-1].append(value_2761)
                            value_2762 = local_t2p_l1327_535037eea0_322
                            value_2763 = _Cell(value_2762)
                            _stmt_stack[-1].append(value_2763)
                            def value_2764(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_448534836553.fn_chunk_react_mjs_t2p_call_13743____775544ffc2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2765 = capture0.get()
                                    value_2766 = _Cell(value_2765)
                                    return value_2764(value_2766)
                                return _Function(unit_448534836553.fn_chunk_react_mjs_t2p_call_13743____775544ffc2, invoke, clone, state._function_code(unit_448534836553.fn_chunk_react_mjs_t2p_call_13743____775544ffc2), (state, capture0,))
                            value_2767 = _roots.keep(value_2764(value_2763))
                            value_2768 = _Cell(value_2767)
                            _stmt_stack[-1].append(value_2768)
                            value_2769 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2757, value_2758, value_2759, value_2760, value_2761, value_2768)
                            _stmt_stack[-1].append(value_2769)
                            local_t2p_l1535_5856fc5108_2769 = value_2769
                            _roots.scopes[-1].append(local_t2p_l1535_5856fc5108_2769)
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
                            value_2771 = local_t2p_l1533_4e7cc570f9_2752
                            value_2772 = _Cell(value_2771)
                            _stmt_stack[-1].append(value_2772)
                            value_2773 = local_t2p_l1534_2f0126af09_2755
                            value_2774 = _Cell(value_2773)
                            _stmt_stack[-1].append(value_2774)
                            value_2775 = local_t2p_l1535_5856fc5108_2769
                            value_2776 = _Cell(value_2775)
                            _stmt_stack[-1].append(value_2776)
                            value_2777 = _Cell(True)
                            _stmt_stack[-1].append(value_2777)
                            value_2778 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2772, value_2774, value_2776, value_2777)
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
                        value_2779 = local_t2p_l1535_5856fc5108_2769
                        value_2780 = value_2779
                    value_2781 = _roots.keep(value_2780)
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
                        value_2782 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1536_d8bb7059b9_2782 = value_2782
                        _roots.scopes[-1].append(local_t2p_l1536_d8bb7059b9_2782)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2784 = "useSyncExternalStore"
                        value_2785 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2784,))
                        local_t2p_l1537_806582c30e_2785 = value_2785
                        _roots.scopes[-1].append(local_t2p_l1537_806582c30e_2785)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2787 = _Cell("")
                            _stmt_stack[-1].append(value_2787)
                            value_2788 = _Cell(3.0)
                            _stmt_stack[-1].append(value_2788)
                            value_2789 = _Cell("function(subscribe,getSnapshot,getServerSnapshot){return ReactSharedInternals.H.useSyncExternalStore(subscribe,getSnapshot,getServerSnapshot)}")
                            _stmt_stack[-1].append(value_2789)
                            value_2790 = _Cell(True)
                            _stmt_stack[-1].append(value_2790)
                            value_2791 = _Cell(True)
                            _stmt_stack[-1].append(value_2791)
                            value_2792 = local_t2p_l1327_535037eea0_322
                            value_2793 = _Cell(value_2792)
                            _stmt_stack[-1].append(value_2793)
                            def value_2794(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_13849____3136b9cf4d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2795 = capture0.get()
                                    value_2796 = _Cell(value_2795)
                                    return value_2794(value_2796)
                                return _Function(unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_13849____3136b9cf4d, invoke, clone, state._function_code(unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_13849____3136b9cf4d), (state, capture0,))
                            value_2797 = _roots.keep(value_2794(value_2793))
                            value_2798 = _Cell(value_2797)
                            _stmt_stack[-1].append(value_2798)
                            value_2799 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2787, value_2788, value_2789, value_2790, value_2791, value_2798)
                            _stmt_stack[-1].append(value_2799)
                            local_t2p_l1538_ad9b9c5e2f_2799 = value_2799
                            _roots.scopes[-1].append(local_t2p_l1538_ad9b9c5e2f_2799)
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
                            value_2801 = local_t2p_l1536_d8bb7059b9_2782
                            value_2802 = _Cell(value_2801)
                            _stmt_stack[-1].append(value_2802)
                            value_2803 = local_t2p_l1537_806582c30e_2785
                            value_2804 = _Cell(value_2803)
                            _stmt_stack[-1].append(value_2804)
                            value_2805 = local_t2p_l1538_ad9b9c5e2f_2799
                            value_2806 = _Cell(value_2805)
                            _stmt_stack[-1].append(value_2806)
                            value_2807 = _Cell(True)
                            _stmt_stack[-1].append(value_2807)
                            value_2808 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2802, value_2804, value_2806, value_2807)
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
                        value_2809 = local_t2p_l1538_ad9b9c5e2f_2799
                        value_2810 = value_2809
                    value_2811 = _roots.keep(value_2810)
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
                        value_2812 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1539_13f4ece946_2812 = value_2812
                        _roots.scopes[-1].append(local_t2p_l1539_13f4ece946_2812)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2814 = "useTransition"
                        value_2815 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2814,))
                        local_t2p_l1540_6320537a83_2815 = value_2815
                        _roots.scopes[-1].append(local_t2p_l1540_6320537a83_2815)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2817 = _Cell("")
                            _stmt_stack[-1].append(value_2817)
                            value_2818 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2818)
                            value_2819 = _Cell("function(){return ReactSharedInternals.H.useTransition()}")
                            _stmt_stack[-1].append(value_2819)
                            value_2820 = _Cell(True)
                            _stmt_stack[-1].append(value_2820)
                            value_2821 = _Cell(True)
                            _stmt_stack[-1].append(value_2821)
                            value_2822 = local_t2p_l1327_535037eea0_322
                            value_2823 = _Cell(value_2822)
                            _stmt_stack[-1].append(value_2823)
                            def value_2824(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_14014____7dc5fd2383(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2825 = capture0.get()
                                    value_2826 = _Cell(value_2825)
                                    return value_2824(value_2826)
                                return _Function(unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_14014____7dc5fd2383, invoke, clone, state._function_code(unit_89aeb181ab20.fn_chunk_react_mjs_t2p_call_14014____7dc5fd2383), (state, capture0,))
                            value_2827 = _roots.keep(value_2824(value_2823))
                            value_2828 = _Cell(value_2827)
                            _stmt_stack[-1].append(value_2828)
                            value_2829 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_2817, value_2818, value_2819, value_2820, value_2821, value_2828)
                            _stmt_stack[-1].append(value_2829)
                            local_t2p_l1541_ba1e5be0e1_2829 = value_2829
                            _roots.scopes[-1].append(local_t2p_l1541_ba1e5be0e1_2829)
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
                            value_2831 = local_t2p_l1539_13f4ece946_2812
                            value_2832 = _Cell(value_2831)
                            _stmt_stack[-1].append(value_2832)
                            value_2833 = local_t2p_l1540_6320537a83_2815
                            value_2834 = _Cell(value_2833)
                            _stmt_stack[-1].append(value_2834)
                            value_2835 = local_t2p_l1541_ba1e5be0e1_2829
                            value_2836 = _Cell(value_2835)
                            _stmt_stack[-1].append(value_2836)
                            value_2837 = _Cell(True)
                            _stmt_stack[-1].append(value_2837)
                            value_2838 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2832, value_2834, value_2836, value_2837)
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
                        value_2839 = local_t2p_l1541_ba1e5be0e1_2829
                        value_2840 = value_2839
                    value_2841 = _roots.keep(value_2840)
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
                        value_2842 = local_t2p_l1291_6c83bfb5c3_3.get()
                        local_t2p_l1542_f50184dca6_2842 = value_2842
                        _roots.scopes[-1].append(local_t2p_l1542_f50184dca6_2842)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2844 = "version"
                        value_2845 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2844,))
                        local_t2p_l1543_5841177602_2845 = value_2845
                        _roots.scopes[-1].append(local_t2p_l1543_5841177602_2845)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_2847 = "19.3.1"
                            value_2848 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2847,))
                            local_t2p_l1544_fd520a9449_2848 = value_2848
                            _roots.scopes[-1].append(local_t2p_l1544_fd520a9449_2848)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2850 = local_t2p_l1542_f50184dca6_2842
                            value_2851 = _Cell(value_2850)
                            _stmt_stack[-1].append(value_2851)
                            value_2852 = local_t2p_l1543_5841177602_2845
                            value_2853 = _Cell(value_2852)
                            _stmt_stack[-1].append(value_2853)
                            value_2854 = local_t2p_l1544_fd520a9449_2848
                            value_2855 = _Cell(value_2854)
                            _stmt_stack[-1].append(value_2855)
                            value_2856 = _Cell(True)
                            _stmt_stack[-1].append(value_2856)
                            value_2857 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_2851, value_2853, value_2855, value_2856)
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
                        value_2858 = local_t2p_l1544_fd520a9449_2848
                        value_2859 = value_2858
                    value_2860 = _roots.keep(value_2859)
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
                value_2861 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_2861)
                return value_2861
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
