# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_chunk_react_virtual_mjs_t2p_top_35917____7a3084a9ce(state) -> None:
    "Generated function: fn_chunk_react_virtual_mjs_t2p_top_35917____7a3084a9ce"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64 = False
def fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3, local_t2p_l194_cfeac37c04_4, local_t2p_l195_c327a541d6_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64, unit_9e9201baafa1, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64 = True
    with state._heap.frame(state, (local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3, local_t2p_l194_cfeac37c04_4, local_t2p_l195_c327a541d6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l190_f685e4f0ec_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l191_cb775d94fb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l195_c327a541d6_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l192_b4c235048b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l193_447a231ebb_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l195_c327a541d6_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_31410____978e4864aa(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d = False
def fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d(state, local_t2p_l399_3667e9a70a_0, local_t2p_l400_502dc902b0_1, local_t2p_l401_708029a851_2, local_t2p_l402_f15f260e94_3, local_t2p_l403_6b35d8057f_4, local_t2p_l404_5f22ac6c13_5, local_t2p_l405_1e5446f27f_6, local_t2p_l406_d8306e591d_7, local_t2p_l407_abe4c55afc_8, local_t2p_l408_0278637f05_9):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d, unit_010ddc700f9b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d = True
    with state._heap.frame(state, (local_t2p_l399_3667e9a70a_0, local_t2p_l400_502dc902b0_1, local_t2p_l401_708029a851_2, local_t2p_l402_f15f260e94_3, local_t2p_l403_6b35d8057f_4, local_t2p_l404_5f22ac6c13_5, local_t2p_l405_1e5446f27f_6, local_t2p_l406_d8306e591d_7, local_t2p_l407_abe4c55afc_8, local_t2p_l408_0278637f05_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l399_3667e9a70a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l400_502dc902b0_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l401_708029a851_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l402_f15f260e94_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l403_6b35d8057f_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l404_5f22ac6c13_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l408_0278637f05_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l405_1e5446f27f_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l406_d8306e591d_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l408_0278637f05_9.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(0.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l408_0278637f05_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(1.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_33, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff = False
def fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff(state, local_t2p_l568_4d938ee070_0, local_t2p_l569_e4066fede4_1, local_t2p_l570_031a6232cd_2, local_t2p_l571_1d9b267f7c_3, local_t2p_l572_9c6a68fa26_4, local_t2p_l573_faea95a5e7_5, local_t2p_l574_0796ad2be3_6, local_t2p_l575_47f4bb310b_7, local_t2p_l576_40d0b7954d_8):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff, unit_232313f05355, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff = True
    with state._heap.frame(state, (local_t2p_l568_4d938ee070_0, local_t2p_l569_e4066fede4_1, local_t2p_l570_031a6232cd_2, local_t2p_l571_1d9b267f7c_3, local_t2p_l572_9c6a68fa26_4, local_t2p_l573_faea95a5e7_5, local_t2p_l574_0796ad2be3_6, local_t2p_l575_47f4bb310b_7, local_t2p_l576_40d0b7954d_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l571_1d9b267f7c_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l577_ad277bd12b_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l577_ad277bd12b_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l577_ad277bd12b_16
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell("observeElementRect")
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l568_4d938ee070_0.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_19, value_20, value_24)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l577_ad277bd12b_16
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("observeElementOffset")
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l569_e4066fede4_1.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_27, value_28, value_32)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l577_ad277bd12b_16
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("scrollToFn")
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l570_031a6232cd_2.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_35, value_36, value_40)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l577_ad277bd12b_16
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l576_40d0b7954d_8.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_43, value_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = local_t2p_l577_ad277bd12b_16
                            value_48 = value_47
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _roots.keep(_Vector([value_49], 1))
                        local_t2p_l578_3cf192e1e4_50 = _roots.bind(_Cell(value_50))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l578_3cf192e1e4_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("useVirtualizerBase")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_54, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_58)
                return value_58
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f = False
def fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f(state, local_t2p_l579_5663c96628_0, local_t2p_l580_2e3b90f1e5_1, local_t2p_l581_a21ccbd132_2, local_t2p_l582_9d7e92cd4c_3, local_t2p_l583_86a49d153c_4, local_t2p_l584_57f02854f9_5, local_t2p_l585_ac66cdd81c_6, local_t2p_l586_d888c7611e_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f = True
    with state._heap.frame(state, (local_t2p_l579_5663c96628_0, local_t2p_l580_2e3b90f1e5_1, local_t2p_l581_a21ccbd132_2, local_t2p_l582_9d7e92cd4c_3, local_t2p_l583_86a49d153c_4, local_t2p_l584_57f02854f9_5, local_t2p_l585_ac66cdd81c_6, local_t2p_l586_d888c7611e_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l579_5663c96628_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l580_2e3b90f1e5_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l581_a21ccbd132_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l582_9d7e92cd4c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l586_d888c7611e_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l583_86a49d153c_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l584_57f02854f9_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l585_ac66cdd81c_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l586_d888c7611e_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_chunk_react_virtual_mjs_t2p_fn_35369____fff2a4b0ff(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b = False
def fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b(state, local_t2p_l587_ef53ba7415_0, local_t2p_l588_bc059e6636_1, local_t2p_l589_4a5b73129b_2):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_35590____3c0ac8fe9b = True
    with state._heap.frame(state, (local_t2p_l587_ef53ba7415_0, local_t2p_l588_bc059e6636_1, local_t2p_l589_4a5b73129b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("document")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_4, value_5)
                value_7 = value_6
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = "undefined"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_9, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    value_20 = _Cell("window")
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(True)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_20, value_21)
                    _stmt_stack[-1].append(value_22)
                    value_19 = value_22
                else:
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_23)
                    value_19 = value_23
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3 = False
def fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3(state, local_t2p_l620_e3a4465859_0, local_t2p_l621_978a7447ec_1, local_t2p_l622_45ac3b43a3_2, local_t2p_l623_9ee99d117b_3, local_t2p_l624_a8286437f2_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3, unit_232313f05355, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1555____cb3dcab4b3 = True
    with state._heap.frame(state, (local_t2p_l620_e3a4465859_0, local_t2p_l621_978a7447ec_1, local_t2p_l622_45ac3b43a3_2, local_t2p_l623_9ee99d117b_3, local_t2p_l624_a8286437f2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Math")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l625_0c37b66775_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l625_0c37b66775_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l625_0c37b66775_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "abs"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l626_61cc1c48af_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l626_61cc1c48af_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l625_0c37b66775_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l626_61cc1c48af_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l627_ec02110cf1_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l627_ec02110cf1_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l627_ec02110cf1_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l625_0c37b66775_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l626_61cc1c48af_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l623_9ee99d117b_3.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l624_a8286437f2_4.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_30, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_34], 1))
                            local_t2p_l628_7e537a3793_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l628_7e537a3793_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = 1.01
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("Lt")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_42, value_45, value_46)
                value_48 = value_47
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
                _stmt_stack[-1].append(value_49)
                _roots.operands[0].append(value_49)
                return value_49
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061 = False
def fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061(state, local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2, local_t2p_l710_4392852b6a_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061 = True
    with state._heap.frame(state, (local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2, local_t2p_l710_4392852b6a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("mtp")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l711_e6ca9a797e_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l707_808941561b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = 0.0
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_15)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_17)
                value_19 = not (value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l707_808941561b_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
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
                value_27 = _Cell("navigator")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_27, value_28)
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = "undefined"
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_32, value_35)
                value_37 = value_36
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_39)
                if value_40:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_41 = False
                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
                                    local_t2p_l712_bf83713cf2_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l712_bf83713cf2_42)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l707_808941561b_0.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l712_bf83713cf2_42
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_45, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = local_t2p_l712_bf83713cf2_42
                                value_50 = value_49
                            value_51 = _roots.keep(value_50)
                        _roots.operands[0].append(value_51)
                        return value_51
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = _Cell("/iP(hone|od|ad)/")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l713_5ca124dbfe_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l713_5ca124dbfe_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l713_5ca124dbfe_53
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = "test"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l714_8cfc59fefb_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l714_8cfc59fefb_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l713_5ca124dbfe_53
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l714_8cfc59fefb_60
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_63, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l715_cfe8407563_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l715_cfe8407563_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = local_t2p_l715_cfe8407563_66
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l713_5ca124dbfe_53
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l714_8cfc59fefb_60
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_74 = _Cell("navigator")
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(True)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_74, value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell("userAgent")
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _roots.keep(_Vector([value_80], 1))
                            local_t2p_l716_627dc18c6e_81 = _roots.bind(_Cell(value_81))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_83 = _roots.keep(local_t2p_l716_627dc18c6e_81)
                        value_84 = value_83
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_69, value_71, value_73, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = value_86
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_88)
                if value_89:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_90 = True
                                    value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                                    local_t2p_l717_52e2ccf3b4_91 = value_91
                                    _roots.scopes[-1].append(local_t2p_l717_52e2ccf3b4_91)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_93 = local_t2p_l707_808941561b_0.get()
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = local_t2p_l717_52e2ccf3b4_91
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_94, value_96)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_98 = local_t2p_l717_52e2ccf3b4_91
                                value_99 = value_98
                            value_100 = _roots.keep(value_99)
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
                value_101 = local_t2p_l711_e6ca9a797e_7.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell("navigator")
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(True)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_103, value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("maxTouchPoints")
                _stmt_stack[-1].append(value_107)
                value_108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_102, value_109)
            except (_Return, _Thrown) as _stmt_error:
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
                                    value_111 = _Cell("navigator")
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(True)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_111, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell("platform")
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_114, value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = "MacIntel"
                                    value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_117, value_120)
                                    value_122 = value_121
                                    value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_122,))
                                    _stmt_stack[-1].append(value_123)
                                    local_t2p_l718_7619bdef54_123 = _roots.bind(_Cell(value_123))
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_125 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_125:
                                            break
                                        try:
                                            def value_126():
                                                with _roots.heap.statement_context:
                                                    value_127 = local_t2p_l718_7619bdef54_123.get()
                                                    _stmt_stack[-1].append(value_127)
                                                    value_128 = _Cell(value_127)
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_128)
                                                    if value_129:
                                                        with _roots.heap.statement_context:
                                                            value_130 = local_t2p_l711_e6ca9a797e_7.get()
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = _Cell(value_130)
                                                            _stmt_stack[-1].append(value_131)
                                                            value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                                                            _stmt_stack[-1].append(value_132)
                                                            value_133 = _Cell(value_132)
                                                            _stmt_stack[-1].append(value_133)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_134 = 0.0
                                                                    value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_134,))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = value_136
                                                            value_138 = _Cell(value_137)
                                                            _stmt_stack[-1].append(value_138)
                                                            value_139 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_133, value_138)
                                                            value_140 = not (value_139)
                                                            value_141 = value_140
                                                            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_141,))
                                                            _stmt_stack[-1].append(value_142)
                                                            local_t2p_l718_7619bdef54_123.value = value_142
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_143 = local_t2p_l718_7619bdef54_123.get()
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_144)
                                                    if value_145:
                                                        with _roots.heap.statement_context:
                                                            value_146 = local_t2p_l711_e6ca9a797e_7.get()
                                                            _stmt_stack[-1].append(value_146)
                                                            value_147 = _Cell(value_146)
                                                            _stmt_stack[-1].append(value_147)
                                                            value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147)
                                                            _stmt_stack[-1].append(value_148)
                                                            value_149 = _Cell(value_148)
                                                            _stmt_stack[-1].append(value_149)
                                                            value_150 = 0.0
                                                            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_150,))
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = _Cell(value_151)
                                                            _stmt_stack[-1].append(value_152)
                                                            value_153 = _Cell("Gt")
                                                            _stmt_stack[-1].append(value_153)
                                                            value_154 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_149, value_152, value_153)
                                                            value_155 = value_154
                                                            value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_155,))
                                                            _stmt_stack[-1].append(value_156)
                                                            local_t2p_l718_7619bdef54_123.value = value_156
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
                                            value_126()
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
                                value_157 = local_t2p_l718_7619bdef54_123.get()
                                _stmt_stack[-1].append(value_157)
                                value_158 = value_157
                            local_t2p_l719_923b901014_158 = value_158
                            _roots.scopes[-1].append(local_t2p_l719_923b901014_158)
                        _stmt_stack.append([])
                        try:
                            value_160 = local_t2p_l707_808941561b_0.get()
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = local_t2p_l719_923b901014_158
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_161, value_163)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_165 = local_t2p_l719_923b901014_158
                        value_166 = value_165
                    value_167 = _roots.keep(value_166)
                _roots.operands[0].append(value_167)
                return value_167
            try:
                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_168)
                return value_168
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4 = False
def fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4(state, local_t2p_l781_c47e86511d_0, local_t2p_l782_9fb05ece17_1, local_t2p_l783_2669cbf378_2, local_t2p_l784_c1f4f6aa18_3, local_t2p_l785_e1d90031cb_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4, unit_232313f05355, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4 = True
    with state._heap.frame(state, (local_t2p_l781_c47e86511d_0, local_t2p_l782_9fb05ece17_1, local_t2p_l783_2669cbf378_2, local_t2p_l784_c1f4f6aa18_3, local_t2p_l785_e1d90031cb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("width")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l786_6ad99cade3_8 = value_8
                _roots.scopes[-1].append(local_t2p_l786_6ad99cade3_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("height")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l787_046bc2e8f1_12 = value_12
                _roots.scopes[-1].append(local_t2p_l787_046bc2e8f1_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l785_e1d90031cb_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l788_cc7389185a_16 = value_16
                _roots.scopes[-1].append(local_t2p_l788_cc7389185a_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l786_6ad99cade3_8
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l788_cc7389185a_16
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("width")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l787_046bc2e8f1_12
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l788_cc7389185a_16
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("height")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l781_c47e86511d_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l789_b9b5eeef75_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l789_b9b5eeef75_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l789_b9b5eeef75_38
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("width")
                                _stmt_stack[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_43 = _Cell("Math")
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(True)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_43, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        local_t2p_l790_c854a6275b_45 = value_45
                                        _roots.scopes[-1].append(local_t2p_l790_c854a6275b_45)
                                    with _roots.heap.statement_context:
                                        value_47 = local_t2p_l790_c854a6275b_45
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = "round"
                                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_48, value_51)
                                        _stmt_stack[-1].append(value_52)
                                        local_t2p_l791_77a3dcc44d_52 = value_52
                                        _roots.scopes[-1].append(local_t2p_l791_77a3dcc44d_52)
                                    with _roots.heap.statement_context:
                                        value_54 = local_t2p_l790_c854a6275b_45
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l791_77a3dcc44d_52
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_55, value_57)
                                        _stmt_stack[-1].append(value_58)
                                        local_t2p_l792_e80decd9ae_58 = value_58
                                        _roots.scopes[-1].append(local_t2p_l792_e80decd9ae_58)
                                    value_60 = local_t2p_l792_e80decd9ae_58
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l790_c854a6275b_45
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l791_77a3dcc44d_52
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_66 = local_t2p_l786_6ad99cade3_8
                                            value_67 = _Cell(value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _roots.keep(_Vector([value_69], 1))
                                            local_t2p_l793_344a959441_70 = _roots.bind(_Cell(value_70))
                                        value_72 = _roots.keep(local_t2p_l793_344a959441_70)
                                        value_73 = value_72
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_61, value_63, value_65, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = value_75
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_41, value_42, value_77)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_79 = local_t2p_l789_b9b5eeef75_38
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell("height")
                                _stmt_stack[-1].append(value_81)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_82 = _Cell("Math")
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = _Cell(True)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_82, value_83)
                                        _stmt_stack[-1].append(value_84)
                                        local_t2p_l794_27b0d47a26_84 = value_84
                                        _roots.scopes[-1].append(local_t2p_l794_27b0d47a26_84)
                                    with _roots.heap.statement_context:
                                        value_86 = local_t2p_l794_27b0d47a26_84
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = "round"
                                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_87, value_90)
                                        _stmt_stack[-1].append(value_91)
                                        local_t2p_l795_04ea3e215e_91 = value_91
                                        _roots.scopes[-1].append(local_t2p_l795_04ea3e215e_91)
                                    with _roots.heap.statement_context:
                                        value_93 = local_t2p_l794_27b0d47a26_84
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = local_t2p_l795_04ea3e215e_91
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_94, value_96)
                                        _stmt_stack[-1].append(value_97)
                                        local_t2p_l796_5bc983b448_97 = value_97
                                        _roots.scopes[-1].append(local_t2p_l796_5bc983b448_97)
                                    value_99 = local_t2p_l796_5bc983b448_97
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = local_t2p_l794_27b0d47a26_84
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = local_t2p_l795_04ea3e215e_91
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_105 = local_t2p_l787_046bc2e8f1_12
                                            value_106 = _Cell(value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _roots.keep(_Vector([value_108], 1))
                                            local_t2p_l797_4bfa0013d6_109 = _roots.bind(_Cell(value_109))
                                        value_111 = _roots.keep(local_t2p_l797_4bfa0013d6_109)
                                        value_112 = value_111
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_100, value_102, value_104, value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = value_114
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_80, value_81, value_116)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = local_t2p_l789_b9b5eeef75_38
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _roots.keep(_Vector([value_120], 1))
                        local_t2p_l798_4cfe301086_121 = _roots.bind(_Cell(value_121))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_123 = _roots.keep(local_t2p_l798_4cfe301086_121)
                    value_124 = value_123
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell("cb")
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(True)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_35, value_37, value_125, value_126, value_127)
                _stmt_stack[-1].append(value_128)
            except (_Return, _Thrown) as _stmt_error:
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
                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_129)
                return value_129
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708 = False
def fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708(state, local_t2p_l799_63244c57b8_0, local_t2p_l800_01416cdfca_1, local_t2p_l801_04995216b3_2, local_t2p_l802_ff0ab0d4d6_3, local_t2p_l803_d977491218_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708 = True
    with state._heap.frame(state, (local_t2p_l799_63244c57b8_0, local_t2p_l800_01416cdfca_1, local_t2p_l801_04995216b3_2, local_t2p_l802_ff0ab0d4d6_3, local_t2p_l803_d977491218_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l799_63244c57b8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l803_d977491218_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l800_01416cdfca_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l801_04995216b3_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l803_d977491218_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_chunk_react_virtual_mjs_t2p_fn_2774____13164b8bc4(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c = False
def fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c(state, local_t2p_l1065_b6437e2bdf_0, local_t2p_l1066_a9cef2f0ee_1, local_t2p_l1067_c3e4b71e2a_2, local_t2p_l1068_9c6f4a6a20_3, local_t2p_l1069_35e641afb9_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c, unit_c5fed1039dd5, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c = True
    with state._heap.frame(state, (local_t2p_l1065_b6437e2bdf_0, local_t2p_l1066_a9cef2f0ee_1, local_t2p_l1067_c3e4b71e2a_2, local_t2p_l1068_9c6f4a6a20_3, local_t2p_l1069_35e641afb9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1065_b6437e2bdf_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1069_35e641afb9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1066_a9cef2f0ee_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1067_c3e4b71e2a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1069_35e641afb9_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_fn_4763____86d2dbba70(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2 = False
def fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2(state, local_t2p_l1376_1843ceeb01_0, local_t2p_l1377_36a11e78b3_1, local_t2p_l1378_074fdf6454_2, local_t2p_l1379_4a04cc4616_3, local_t2p_l1380_0cf11bbdad_4, local_t2p_l1381_01a430b33d_5, local_t2p_l1382_39d7107cdb_6, local_t2p_l1383_af411e62a2_7, local_t2p_l1384_fdd4fd397e_8, local_t2p_l1385_7ba36f6e3a_9, local_t2p_l1386_3afbee3b07_10, local_t2p_l1387_105cce1737_11, local_t2p_l1388_4c3a0f93fa_12, local_t2p_l1389_9c7da1fcaa_13):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2, unit_4029e073410b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2 = True
    with state._heap.frame(state, (local_t2p_l1376_1843ceeb01_0, local_t2p_l1377_36a11e78b3_1, local_t2p_l1378_074fdf6454_2, local_t2p_l1379_4a04cc4616_3, local_t2p_l1380_0cf11bbdad_4, local_t2p_l1381_01a430b33d_5, local_t2p_l1382_39d7107cdb_6, local_t2p_l1383_af411e62a2_7, local_t2p_l1384_fdd4fd397e_8, local_t2p_l1385_7ba36f6e3a_9, local_t2p_l1386_3afbee3b07_10, local_t2p_l1387_105cce1737_11, local_t2p_l1388_4c3a0f93fa_12, local_t2p_l1389_9c7da1fcaa_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1376_1843ceeb01_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1377_36a11e78b3_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1378_074fdf6454_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1379_4a04cc4616_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1380_0cf11bbdad_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1381_01a430b33d_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1382_39d7107cdb_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1383_af411e62a2_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1384_fdd4fd397e_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1385_7ba36f6e3a_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1386_3afbee3b07_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1387_105cce1737_11.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1388_4c3a0f93fa_12.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40)
                _stmt_stack[-1].append(value_41)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522 = False
def fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522(state, local_t2p_l1582_c8f5bd2fef_0, local_t2p_l1583_a645ce4491_1, local_t2p_l1584_dc044e874b_2, local_t2p_l1585_321631bf4c_3, local_t2p_l1586_768e866e13_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522, unit_010ddc700f9b, unit_3d0c4d3b503e, unit_408a44ecdc23, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_e42c445a551a, unit_e68ed830658d, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_6848____d0736d2522 = True
    with state._heap.frame(state, (local_t2p_l1582_c8f5bd2fef_0, local_t2p_l1583_a645ce4491_1, local_t2p_l1584_dc044e874b_2, local_t2p_l1585_321631bf4c_3, local_t2p_l1586_768e866e13_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("_ro")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1587_003c71ccc2_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1587_003c71ccc2_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("get")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1588_00f54d98b5_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1588_00f54d98b5_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1587_003c71ccc2_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1588_00f54d98b5_12
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("get")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("()=>{if(_ro)return _ro;if(!this.targetWindow||!this.targetWindow.ResizeObserver)return null;return _ro=new this.targetWindow.ResizeObserver(entries=>{entries.forEach(entry=>{const run=()=>{const node=entry.target;const index=this.indexFromElement(node);if(!node.isConnected){this.observer.unobserve(node);for(const[cacheKey,cachedNode]of this.elementsCache)if(cachedNode===node){this.elementsCache.delete(cacheKey);break}return}if(!this.isIndexInRange(index))return;if(this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,entry,this))};this.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()})})}")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1582_c8f5bd2fef_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1583_a645ce4491_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1587_003c71ccc2_8
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                        value_37 = _Cell(value_36)
                        value_38 = capture2.get()
                        value_39 = _Cell(value_38)
                        return value_32(value_34, value_37, value_39)
                    return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063), (state, capture0, capture1, capture2,))
                value_40 = _roots.keep(value_32(value_27, value_29, value_31))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_21, value_22, value_23, value_24, value_25, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l1589_cb5f17c588_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l1589_cb5f17c588_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l1589_cb5f17c588_45
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("disconnect")
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("disconnect")
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(0.0)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("()=>{var _a;(_a=get())==null||_a.disconnect();_ro=null}")
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(False)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(True)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l1582_c8f5bd2fef_0.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l1587_003c71ccc2_8
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l1588_00f54d98b5_12
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        def value_61(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5, argument6):
                                return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_62 = capture0.get()
                                value_63 = _Cell(value_62)
                                value_64 = capture1.get()
                                value_65 = _Cell(value_64)
                                value_66 = capture2.get()
                                value_67 = _Cell(value_66)
                                return value_61(value_63, value_65, value_67)
                            return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd), (state, capture0, capture1, capture2,))
                        value_68 = _roots.keep(value_61(value_56, value_58, value_60))
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_50, value_51, value_52, value_53, value_54, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_48, value_49, value_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l1589_cb5f17c588_45
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("observe")
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("observe")
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(1.0)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("target=>{var _a;return(_a=get())==null?void 0:_a.observe(target,{box:`border-box`})}")
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(False)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(True)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l1582_c8f5bd2fef_0.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l1588_00f54d98b5_12
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        def value_85(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_7621____c321fa75ca(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_86 = capture0.get()
                                value_87 = _Cell(value_86)
                                value_88 = capture1.get()
                                value_89 = _Cell(value_88)
                                return value_85(value_87, value_89)
                            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_7621____c321fa75ca, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_7621____c321fa75ca), (state, capture0, capture1,))
                        value_90 = _roots.keep(value_85(value_82, value_84))
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_76, value_77, value_78, value_79, value_80, value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_74, value_75, value_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l1589_cb5f17c588_45
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell("unobserve")
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell("unobserve")
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(1.0)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell("target=>{var _a;return(_a=get())==null?void 0:_a.unobserve(target)}")
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(False)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(True)
                        _stmt_stack[-1].append(value_102)
                        value_103 = local_t2p_l1582_c8f5bd2fef_0.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = local_t2p_l1588_00f54d98b5_12
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        def value_107(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_108 = capture0.get()
                                value_109 = _Cell(value_108)
                                value_110 = capture1.get()
                                value_111 = _Cell(value_110)
                                return value_107(value_109, value_111)
                            return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b), (state, capture0, capture1,))
                        value_112 = _roots.keep(value_107(value_104, value_106))
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_98, value_99, value_100, value_101, value_102, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_96, value_97, value_115)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = local_t2p_l1589_cb5f17c588_45
                    value_118 = value_117
                _roots.operands[0].append(value_118)
                return value_118
            except (_Return, _Thrown) as _stmt_error:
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
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_119)
                return value_119
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409 = False
def fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409(state, local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1610_c5bb484954_5, local_t2p_l1611_a7bad2e2da_6, local_t2p_l1612_1332455529_7, local_t2p_l1613_74a1aac59d_8):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e4a160effbf3, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409 = True
    with state._heap.frame(state, (local_t2p_l1605_60750d9a57_0, local_t2p_l1606_9baef8b129_1, local_t2p_l1607_c66fa577de_2, local_t2p_l1608_e83a8139ff_3, local_t2p_l1609_1393d963e2_4, local_t2p_l1610_c5bb484954_5, local_t2p_l1611_a7bad2e2da_6, local_t2p_l1612_1332455529_7, local_t2p_l1613_74a1aac59d_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("_a")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1614_dc3e676bc8_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1614_dc3e676bc8_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("_b")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l1615_5019fb7d16_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1615_5019fb7d16_21.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("merged")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l1616_53e1bde191_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("prevOptions")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l1617_f1611a09e7_34 = _roots.bind(_Cell(value_34))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = _Cell("anchor")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l1618_0b7ee226e5_38 = _roots.bind(_Cell(value_38))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = _Cell("followOnAppend")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l1619_815cffc3c1_42 = _roots.bind(_Cell(value_42))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = _Cell("edgeKeysChanged")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l1620_77574b5ffb_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = _Cell("anchorResolved")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l1621_5eca5aa561_50 = _roots.bind(_Cell(value_50))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = _Cell("anchorDelta")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l1622_fa4d1e5576_54 = _roots.bind(_Cell(value_54))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l1616_53e1bde191_30.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_58 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l1623_8aa01d5e3c_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l1623_8aa01d5e3c_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l1623_8aa01d5e3c_58
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("debug")
                        _stmt_stack[-1].append(value_62)
                        value_63 = False
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_61, value_62, value_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l1623_8aa01d5e3c_58
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell("initialOffset")
                        _stmt_stack[-1].append(value_69)
                        value_70 = 0.0
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_68, value_69, value_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l1623_8aa01d5e3c_58
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("overscan")
                        _stmt_stack[-1].append(value_76)
                        value_77 = 1.0
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_77,))
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_75, value_76, value_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l1623_8aa01d5e3c_58
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell("paddingStart")
                        _stmt_stack[-1].append(value_83)
                        value_84 = 0.0
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_82, value_83, value_86)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l1623_8aa01d5e3c_58
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell("paddingEnd")
                        _stmt_stack[-1].append(value_90)
                        value_91 = 0.0
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_91,))
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_89, value_90, value_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l1623_8aa01d5e3c_58
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell("scrollPaddingStart")
                        _stmt_stack[-1].append(value_97)
                        value_98 = 0.0
                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_98,))
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_96, value_97, value_100)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l1623_8aa01d5e3c_58
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("scrollPaddingEnd")
                        _stmt_stack[-1].append(value_104)
                        value_105 = 0.0
                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_105,))
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_103, value_104, value_107)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l1623_8aa01d5e3c_58
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell("horizontal")
                        _stmt_stack[-1].append(value_111)
                        value_112 = False
                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_112,))
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_110, value_111, value_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_116 = local_t2p_l1623_8aa01d5e3c_58
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell("getItemKey")
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l1607_c66fa577de_2.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_117, value_118, value_122)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l1623_8aa01d5e3c_58
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell("rangeExtractor")
                        _stmt_stack[-1].append(value_126)
                        value_127 = local_t2p_l1608_e83a8139ff_3.get()
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_125, value_126, value_130)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l1623_8aa01d5e3c_58
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell("onChange")
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell("onChange")
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(0.0)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell("()=>{}")
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(False)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(True)
                        _stmt_stack[-1].append(value_139)
                        value_140 = local_t2p_l1605_60750d9a57_0.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        def value_142(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_143 = capture0.get()
                                value_144 = _Cell(value_143)
                                return value_142(value_144)
                            return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be), (state, capture0,))
                        value_145 = _roots.keep(value_142(value_141))
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_135, value_136, value_137, value_138, value_139, value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_133, value_134, value_148)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_150 = local_t2p_l1623_8aa01d5e3c_58
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("measureElement")
                        _stmt_stack[-1].append(value_152)
                        value_153 = local_t2p_l1609_1393d963e2_4.get()
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_151, value_152, value_156)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l1623_8aa01d5e3c_58
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell("initialRect")
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_161 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_161)
                                local_t2p_l1624_6b6b94acf3_161 = value_161
                                _roots.scopes[-1].append(local_t2p_l1624_6b6b94acf3_161)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_163 = local_t2p_l1624_6b6b94acf3_161
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell("width")
                                _stmt_stack[-1].append(value_165)
                                value_166 = 0.0
                                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_166,))
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_164, value_165, value_168)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_170 = local_t2p_l1624_6b6b94acf3_161
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell("height")
                                _stmt_stack[-1].append(value_172)
                                value_173 = 0.0
                                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_173,))
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_171, value_172, value_175)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_177 = local_t2p_l1624_6b6b94acf3_161
                            value_178 = value_177
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_159, value_160, value_179)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_181 = local_t2p_l1623_8aa01d5e3c_58
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell("scrollMargin")
                        _stmt_stack[-1].append(value_183)
                        value_184 = 0.0
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_184,))
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_182, value_183, value_186)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_188 = local_t2p_l1623_8aa01d5e3c_58
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell("gap")
                        _stmt_stack[-1].append(value_190)
                        value_191 = 0.0
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_191,))
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_189, value_190, value_193)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_195 = local_t2p_l1623_8aa01d5e3c_58
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("indexAttribute")
                        _stmt_stack[-1].append(value_197)
                        value_198 = "data-index"
                        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_196, value_197, value_200)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_202 = local_t2p_l1623_8aa01d5e3c_58
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell("initialMeasurementsCache")
                        _stmt_stack[-1].append(value_204)
                        with _roots.heap.scope_context:
                            try:
                                value_205 = _Vector([], 0)
                                local_t2p_l1625_475a7b3033_205 = _roots.bind(_Cell(value_205))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_207 = _roots.keep(local_t2p_l1625_475a7b3033_205)
                            value_208 = value_207
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_203, value_204, value_211)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l1623_8aa01d5e3c_58
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell("lanes")
                        _stmt_stack[-1].append(value_215)
                        value_216 = 1.0
                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_216,))
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_214, value_215, value_218)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_220 = local_t2p_l1623_8aa01d5e3c_58
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell("anchorTo")
                        _stmt_stack[-1].append(value_222)
                        value_223 = "start"
                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_221, value_222, value_225)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_227 = local_t2p_l1623_8aa01d5e3c_58
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell("followOnAppend")
                        _stmt_stack[-1].append(value_229)
                        value_230 = False
                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_230,))
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_228, value_229, value_232)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_234 = local_t2p_l1623_8aa01d5e3c_58
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell("scrollEndThreshold")
                        _stmt_stack[-1].append(value_236)
                        value_237 = 1.0
                        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_237,))
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_235, value_236, value_239)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_241 = local_t2p_l1623_8aa01d5e3c_58
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell("isScrollingResetDelay")
                        _stmt_stack[-1].append(value_243)
                        value_244 = 150.0
                        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_244,))
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_242, value_243, value_246)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_248 = local_t2p_l1623_8aa01d5e3c_58
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell("enabled")
                        _stmt_stack[-1].append(value_250)
                        value_251 = True
                        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_251,))
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_249, value_250, value_253)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_255 = local_t2p_l1623_8aa01d5e3c_58
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = _Cell("isRtl")
                        _stmt_stack[-1].append(value_257)
                        value_258 = False
                        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_258,))
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_256, value_257, value_260)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_262 = local_t2p_l1623_8aa01d5e3c_58
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell("useScrollendEvent")
                        _stmt_stack[-1].append(value_264)
                        value_265 = False
                        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_265,))
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_263, value_264, value_267)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_269 = local_t2p_l1623_8aa01d5e3c_58
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell("useAnimationFrameWithResizeObserver")
                        _stmt_stack[-1].append(value_271)
                        value_272 = False
                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_272,))
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_270, value_271, value_274)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_276 = local_t2p_l1623_8aa01d5e3c_58
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell("laneAssignmentMode")
                        _stmt_stack[-1].append(value_278)
                        value_279 = "estimate"
                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_277, value_278, value_281)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_283 = local_t2p_l1623_8aa01d5e3c_58
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell("useCachedMeasurements")
                        _stmt_stack[-1].append(value_285)
                        value_286 = False
                        value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_286,))
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_284, value_285, value_288)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_290 = local_t2p_l1623_8aa01d5e3c_58
                    value_291 = value_290
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_292)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_294 = _Cell("key")
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell(False)
                        _stmt_stack[-1].append(value_295)
                        value_296 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_294, value_295)
                        _stmt_stack[-1].append(value_296)
                        local_t2p_l1626_4b7331ba58_296 = value_296
                        _roots.scopes[-1].append(local_t2p_l1626_4b7331ba58_296)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_298 = local_t2p_l1613_74a1aac59d_8.get()
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_299)
                        _stmt_stack[-1].append(value_300)
                        local_t2p_l1627_840b758a66_300 = value_300
                        _roots.scopes[-1].append(local_t2p_l1627_840b758a66_300)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_302 = local_t2p_l1627_840b758a66_300
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                value_304 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_303)
                                value_305 = value_304
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_305:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_306 = _Cell("key")
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = _Cell(False)
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_306, value_307)
                                        _stmt_stack[-1].append(value_308)
                                        local_t2p_l1628_92e2eb1007_308 = _roots.bind(_Cell(value_308))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_310 = local_t2p_l1628_92e2eb1007_308.get()
                                        _stmt_stack[-1].append(value_310)
                                        value_311 = _Cell(value_310)
                                        _stmt_stack[-1].append(value_311)
                                        value_312 = local_t2p_l1627_840b758a66_300
                                        value_313 = _Cell(value_312)
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_313)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = _Cell(value_314)
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_311, value_315)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_317 = _Cell("v")
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = _Cell(False)
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_317, value_318)
                                        _stmt_stack[-1].append(value_319)
                                        local_t2p_l1629_225115dc4e_319 = _roots.bind(_Cell(value_319))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_321 = local_t2p_l1629_225115dc4e_319.get()
                                        _stmt_stack[-1].append(value_321)
                                        value_322 = _Cell(value_321)
                                        _stmt_stack[-1].append(value_322)
                                        value_323 = local_t2p_l1613_74a1aac59d_8.get()
                                        _stmt_stack[-1].append(value_323)
                                        value_324 = _Cell(value_323)
                                        _stmt_stack[-1].append(value_324)
                                        value_325 = local_t2p_l1628_92e2eb1007_308.get()
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = _Cell(value_325)
                                        _stmt_stack[-1].append(value_326)
                                        value_327 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_326)
                                        _stmt_stack[-1].append(value_327)
                                        value_328 = _Cell(value_327)
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_324, value_328)
                                        _stmt_stack[-1].append(value_329)
                                        value_330 = _Cell(value_329)
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_322, value_330)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_332 = local_t2p_l1629_225115dc4e_319.get()
                                        _stmt_stack[-1].append(value_332)
                                        value_333 = _Cell(value_332)
                                        _stmt_stack[-1].append(value_333)
                                        value_334 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_333)
                                        _stmt_stack[-1].append(value_334)
                                        value_335 = _Cell(value_334)
                                        _stmt_stack[-1].append(value_335)
                                        def value_336():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_337 = 0.0
                                                    value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_337,))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_339)
                                                value_340 = value_339
                                            return value_340
                                        value_341 = _roots.keep(value_336())
                                        value_342 = _Cell(value_341)
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_335, value_342)
                                        value_344 = not (value_343)
                                        value_345 = value_344
                                        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_345,))
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = _Cell(value_346)
                                        _stmt_stack[-1].append(value_347)
                                        value_348 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_347)
                                        if value_348:
                                            def value_349():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_350 = local_t2p_l1616_53e1bde191_30.get()
                                                            _stmt_stack[-1].append(value_350)
                                                            value_351 = _Cell(value_350)
                                                            _stmt_stack[-1].append(value_351)
                                                            value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_351)
                                                            _stmt_stack[-1].append(value_352)
                                                            local_t2p_l1630_53c0918757_352 = value_352
                                                            _roots.scopes[-1].append(local_t2p_l1630_53c0918757_352)
                                                        with _roots.heap.statement_context:
                                                            value_354 = local_t2p_l1628_92e2eb1007_308.get()
                                                            _stmt_stack[-1].append(value_354)
                                                            value_355 = _Cell(value_354)
                                                            _stmt_stack[-1].append(value_355)
                                                            value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_355)
                                                            _stmt_stack[-1].append(value_356)
                                                            local_t2p_l1631_2c12d76c13_356 = value_356
                                                            _roots.scopes[-1].append(local_t2p_l1631_2c12d76c13_356)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_358 = local_t2p_l1629_225115dc4e_319.get()
                                                                _stmt_stack[-1].append(value_358)
                                                                value_359 = _Cell(value_358)
                                                                _stmt_stack[-1].append(value_359)
                                                                value_360 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_359)
                                                                _stmt_stack[-1].append(value_360)
                                                                local_t2p_l1632_02766829db_360 = value_360
                                                                _roots.scopes[-1].append(local_t2p_l1632_02766829db_360)
                                                            with _roots.heap.statement_context:
                                                                value_362 = local_t2p_l1630_53c0918757_352
                                                                value_363 = _Cell(value_362)
                                                                _stmt_stack[-1].append(value_363)
                                                                value_364 = local_t2p_l1631_2c12d76c13_356
                                                                value_365 = _Cell(value_364)
                                                                _stmt_stack[-1].append(value_365)
                                                                value_366 = local_t2p_l1632_02766829db_360
                                                                value_367 = _Cell(value_366)
                                                                _stmt_stack[-1].append(value_367)
                                                                value_368 = _Cell(True)
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_363, value_365, value_367, value_368)
                                                            value_370 = local_t2p_l1632_02766829db_360
                                                            value_371 = value_370
                                                        value_372 = _roots.keep(value_371)
                                            value_349()
                                        else:
                                            pass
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
            _stmt_stack.append([])
            try:
                value_373 = local_t2p_l1617_f1611a09e7_34.get()
                _stmt_stack[-1].append(value_373)
                value_374 = _Cell(value_373)
                _stmt_stack[-1].append(value_374)
                value_375 = local_t2p_l1606_9baef8b129_1.get()
                _stmt_stack[-1].append(value_375)
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = _Cell("options")
                _stmt_stack[-1].append(value_377)
                value_378 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_376, value_377)
                _stmt_stack[-1].append(value_378)
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                value_380 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_374, value_379)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_381 = local_t2p_l1618_0b7ee226e5_38.get()
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_383)
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_382, value_384)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_386 = local_t2p_l1619_815cffc3c1_42.get()
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell(value_386)
                _stmt_stack[-1].append(value_387)
                value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_388)
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_387, value_389)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_391 = local_t2p_l1620_77574b5ffb_46.get()
                _stmt_stack[-1].append(value_391)
                value_392 = _Cell(value_391)
                _stmt_stack[-1].append(value_392)
                value_393 = False
                value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_393,))
                _stmt_stack[-1].append(value_394)
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_392, value_395)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_397 = local_t2p_l1617_f1611a09e7_34.get()
                        _stmt_stack[-1].append(value_397)
                        value_398 = _Cell(value_397)
                        _stmt_stack[-1].append(value_398)
                        value_399 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        with _roots.heap.scope_context:
                            try:
                                value_401 = 0.0
                                value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_401,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_403)
                            value_404 = value_403
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        value_406 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_400, value_405)
                        value_407 = not (value_406)
                        value_408 = value_407
                        value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_408,))
                        _stmt_stack[-1].append(value_409)
                        local_t2p_l1633_6d1d37446e_409 = _roots.bind(_Cell(value_409))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_411 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_411:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_412 = local_t2p_l1633_6d1d37446e_409.get()
                                    _stmt_stack[-1].append(value_412)
                                    value_413 = _Cell(value_412)
                                    _stmt_stack[-1].append(value_413)
                                    value_414 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_413)
                                    if value_414:
                                        def value_415():
                                            _stmt_stack.append([])
                                            try:
                                                value_416 = local_t2p_l1617_f1611a09e7_34.get()
                                                _stmt_stack[-1].append(value_416)
                                                value_417 = _Cell(value_416)
                                                _stmt_stack[-1].append(value_417)
                                                value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_417)
                                                _stmt_stack[-1].append(value_418)
                                                value_419 = _Cell(value_418)
                                                _stmt_stack[-1].append(value_419)
                                                value_420 = _Cell("enabled")
                                                _stmt_stack[-1].append(value_420)
                                                value_421 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_419, value_420)
                                                _stmt_stack[-1].append(value_421)
                                                local_t2p_l1633_6d1d37446e_409.value = value_421
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_415()
                                    else:
                                        def value_422():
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
                                        value_422()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_423 = local_t2p_l1633_6d1d37446e_409.get()
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = _Cell(value_423)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_424)
                                    if value_425:
                                        def value_426():
                                            _stmt_stack.append([])
                                            try:
                                                value_427 = local_t2p_l1616_53e1bde191_30.get()
                                                _stmt_stack[-1].append(value_427)
                                                value_428 = _Cell(value_427)
                                                _stmt_stack[-1].append(value_428)
                                                value_429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_428)
                                                _stmt_stack[-1].append(value_429)
                                                value_430 = _Cell(value_429)
                                                _stmt_stack[-1].append(value_430)
                                                value_431 = _Cell("enabled")
                                                _stmt_stack[-1].append(value_431)
                                                value_432 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_430, value_431)
                                                _stmt_stack[-1].append(value_432)
                                                local_t2p_l1633_6d1d37446e_409.value = value_432
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_426()
                                    else:
                                        def value_433():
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
                                        value_433()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_434 = local_t2p_l1633_6d1d37446e_409.get()
                                    _stmt_stack[-1].append(value_434)
                                    value_435 = _Cell(value_434)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_435)
                                    if value_436:
                                        def value_437():
                                            _stmt_stack.append([])
                                            try:
                                                value_438 = local_t2p_l1616_53e1bde191_30.get()
                                                _stmt_stack[-1].append(value_438)
                                                value_439 = _Cell(value_438)
                                                _stmt_stack[-1].append(value_439)
                                                value_440 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_439)
                                                _stmt_stack[-1].append(value_440)
                                                value_441 = _Cell(value_440)
                                                _stmt_stack[-1].append(value_441)
                                                value_442 = _Cell("anchorTo")
                                                _stmt_stack[-1].append(value_442)
                                                value_443 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_441, value_442)
                                                _stmt_stack[-1].append(value_443)
                                                value_444 = _Cell(value_443)
                                                _stmt_stack[-1].append(value_444)
                                                value_445 = "end"
                                                value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_445,))
                                                _stmt_stack[-1].append(value_446)
                                                value_447 = _Cell(value_446)
                                                _stmt_stack[-1].append(value_447)
                                                value_448 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_444, value_447)
                                                value_449 = value_448
                                                value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_449,))
                                                _stmt_stack[-1].append(value_450)
                                                local_t2p_l1633_6d1d37446e_409.value = value_450
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_437()
                                    else:
                                        def value_451():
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
                                        value_451()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_452 = local_t2p_l1633_6d1d37446e_409.get()
                                    _stmt_stack[-1].append(value_452)
                                    value_453 = _Cell(value_452)
                                    _stmt_stack[-1].append(value_453)
                                    value_454 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_453)
                                    if value_454:
                                        def value_455():
                                            _stmt_stack.append([])
                                            try:
                                                value_456 = local_t2p_l1606_9baef8b129_1.get()
                                                _stmt_stack[-1].append(value_456)
                                                value_457 = _Cell(value_456)
                                                _stmt_stack[-1].append(value_457)
                                                value_458 = _Cell("scrollElement")
                                                _stmt_stack[-1].append(value_458)
                                                value_459 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_457, value_458)
                                                _stmt_stack[-1].append(value_459)
                                                value_460 = _Cell(value_459)
                                                _stmt_stack[-1].append(value_460)
                                                value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_461)
                                                value_462 = _Cell(value_461)
                                                _stmt_stack[-1].append(value_462)
                                                value_463 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_460, value_462)
                                                value_464 = not (value_463)
                                                value_465 = value_464
                                                value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_465,))
                                                _stmt_stack[-1].append(value_466)
                                                local_t2p_l1633_6d1d37446e_409.value = value_466
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_455()
                                    else:
                                        def value_467():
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
                                        value_467()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_468 = local_t2p_l1633_6d1d37446e_409.get()
                    _stmt_stack[-1].append(value_468)
                    value_469 = value_468
                value_470 = _Cell(value_469)
                _stmt_stack[-1].append(value_470)
                value_471 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_470)
                if value_471:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_472 = _Cell("prevCount")
                            _stmt_stack[-1].append(value_472)
                            value_473 = _Cell(False)
                            _stmt_stack[-1].append(value_473)
                            value_474 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_472, value_473)
                            _stmt_stack[-1].append(value_474)
                            local_t2p_l1634_7cf79ce4ca_474 = _roots.bind(_Cell(value_474))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_476 = _Cell("nextCount")
                            _stmt_stack[-1].append(value_476)
                            value_477 = _Cell(False)
                            _stmt_stack[-1].append(value_477)
                            value_478 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_476, value_477)
                            _stmt_stack[-1].append(value_478)
                            local_t2p_l1635_2082b84d04_478 = _roots.bind(_Cell(value_478))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_480 = _Cell("measurements")
                            _stmt_stack[-1].append(value_480)
                            value_481 = _Cell(False)
                            _stmt_stack[-1].append(value_481)
                            value_482 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_480, value_481)
                            _stmt_stack[-1].append(value_482)
                            local_t2p_l1636_4c9d6a5726_482 = _roots.bind(_Cell(value_482))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_484 = _Cell("prevFirstKey")
                            _stmt_stack[-1].append(value_484)
                            value_485 = _Cell(False)
                            _stmt_stack[-1].append(value_485)
                            value_486 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_484, value_485)
                            _stmt_stack[-1].append(value_486)
                            local_t2p_l1637_e0c92e45a2_486 = _roots.bind(_Cell(value_486))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_488 = _Cell("prevLastKey")
                            _stmt_stack[-1].append(value_488)
                            value_489 = _Cell(False)
                            _stmt_stack[-1].append(value_489)
                            value_490 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_488, value_489)
                            _stmt_stack[-1].append(value_490)
                            local_t2p_l1638_d4f7f28a68_490 = _roots.bind(_Cell(value_490))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_492 = local_t2p_l1634_7cf79ce4ca_474.get()
                            _stmt_stack[-1].append(value_492)
                            value_493 = _Cell(value_492)
                            _stmt_stack[-1].append(value_493)
                            value_494 = local_t2p_l1617_f1611a09e7_34.get()
                            _stmt_stack[-1].append(value_494)
                            value_495 = _Cell(value_494)
                            _stmt_stack[-1].append(value_495)
                            value_496 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_495)
                            _stmt_stack[-1].append(value_496)
                            value_497 = _Cell(value_496)
                            _stmt_stack[-1].append(value_497)
                            value_498 = _Cell("count")
                            _stmt_stack[-1].append(value_498)
                            value_499 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_497, value_498)
                            _stmt_stack[-1].append(value_499)
                            value_500 = _Cell(value_499)
                            _stmt_stack[-1].append(value_500)
                            value_501 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_493, value_500)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_502 = local_t2p_l1635_2082b84d04_478.get()
                            _stmt_stack[-1].append(value_502)
                            value_503 = _Cell(value_502)
                            _stmt_stack[-1].append(value_503)
                            value_504 = local_t2p_l1616_53e1bde191_30.get()
                            _stmt_stack[-1].append(value_504)
                            value_505 = _Cell(value_504)
                            _stmt_stack[-1].append(value_505)
                            value_506 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_505)
                            _stmt_stack[-1].append(value_506)
                            value_507 = _Cell(value_506)
                            _stmt_stack[-1].append(value_507)
                            value_508 = _Cell("count")
                            _stmt_stack[-1].append(value_508)
                            value_509 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_507, value_508)
                            _stmt_stack[-1].append(value_509)
                            value_510 = _Cell(value_509)
                            _stmt_stack[-1].append(value_510)
                            value_511 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_503, value_510)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_512 = local_t2p_l1636_4c9d6a5726_482.get()
                            _stmt_stack[-1].append(value_512)
                            value_513 = _Cell(value_512)
                            _stmt_stack[-1].append(value_513)
                            with _roots.heap.scope_context:
                                try:
                                    value_514 = local_t2p_l1606_9baef8b129_1.get()
                                    local_t2p_l1639_87f990c5d2_514 = value_514
                                    _roots.scopes[-1].append(local_t2p_l1639_87f990c5d2_514)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_516 = local_t2p_l1639_87f990c5d2_514
                                    value_517 = _Cell(value_516)
                                    _stmt_stack[-1].append(value_517)
                                    value_518 = "getMeasurements"
                                    value_519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_518,))
                                    _stmt_stack[-1].append(value_519)
                                    value_520 = _Cell(value_519)
                                    _stmt_stack[-1].append(value_520)
                                    value_521 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_517, value_520)
                                    _stmt_stack[-1].append(value_521)
                                    local_t2p_l1640_8725a5edfe_521 = value_521
                                    _roots.scopes[-1].append(local_t2p_l1640_8725a5edfe_521)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_523 = local_t2p_l1639_87f990c5d2_514
                                    value_524 = _Cell(value_523)
                                    _stmt_stack[-1].append(value_524)
                                    value_525 = local_t2p_l1640_8725a5edfe_521
                                    value_526 = _Cell(value_525)
                                    _stmt_stack[-1].append(value_526)
                                    value_527 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_524, value_526)
                                    _stmt_stack[-1].append(value_527)
                                    local_t2p_l1641_809b853bb8_527 = value_527
                                    _roots.scopes[-1].append(local_t2p_l1641_809b853bb8_527)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_529 = local_t2p_l1641_809b853bb8_527
                                value_530 = _Cell(value_529)
                                _stmt_stack[-1].append(value_530)
                                value_531 = local_t2p_l1639_87f990c5d2_514
                                value_532 = _Cell(value_531)
                                _stmt_stack[-1].append(value_532)
                                value_533 = local_t2p_l1640_8725a5edfe_521
                                value_534 = _Cell(value_533)
                                _stmt_stack[-1].append(value_534)
                                with _roots.heap.scope_context:
                                    try:
                                        value_535 = _Vector([], 0)
                                        local_t2p_l1642_fac0e2f49c_535 = _roots.bind(_Cell(value_535))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_537 = _roots.keep(local_t2p_l1642_fac0e2f49c_535)
                                    value_538 = value_537
                                value_539 = _Cell(value_538)
                                _stmt_stack[-1].append(value_539)
                                value_540 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_530, value_532, value_534, value_539)
                                _stmt_stack[-1].append(value_540)
                                value_541 = value_540
                            value_542 = _Cell(value_541)
                            _stmt_stack[-1].append(value_542)
                            value_543 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_513, value_542)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_544 = local_t2p_l1637_e0c92e45a2_486.get()
                            _stmt_stack[-1].append(value_544)
                            value_545 = _Cell(value_544)
                            _stmt_stack[-1].append(value_545)
                            value_546 = local_t2p_l1634_7cf79ce4ca_474.get()
                            _stmt_stack[-1].append(value_546)
                            value_547 = _Cell(value_546)
                            _stmt_stack[-1].append(value_547)
                            value_548 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_547)
                            _stmt_stack[-1].append(value_548)
                            value_549 = _Cell(value_548)
                            _stmt_stack[-1].append(value_549)
                            value_550 = 0.0
                            value_551 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_550,))
                            _stmt_stack[-1].append(value_551)
                            value_552 = _Cell(value_551)
                            _stmt_stack[-1].append(value_552)
                            value_553 = _Cell("Gt")
                            _stmt_stack[-1].append(value_553)
                            value_554 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_549, value_552, value_553)
                            value_555 = value_554
                            value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_555,))
                            _stmt_stack[-1].append(value_556)
                            value_557 = _Cell(value_556)
                            _stmt_stack[-1].append(value_557)
                            value_558 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_557)
                            if value_558:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_560():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_561 = local_t2p_l1636_4c9d6a5726_482.get()
                                                        _stmt_stack[-1].append(value_561)
                                                        value_562 = _Cell(value_561)
                                                        _stmt_stack[-1].append(value_562)
                                                        value_563 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_562)
                                                        _stmt_stack[-1].append(value_563)
                                                        value_564 = _Cell(value_563)
                                                        _stmt_stack[-1].append(value_564)
                                                        value_565 = 0.0
                                                        value_566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_565,))
                                                        _stmt_stack[-1].append(value_566)
                                                        value_567 = _Cell(value_566)
                                                        _stmt_stack[-1].append(value_567)
                                                        value_568 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_564, value_567)
                                                        _stmt_stack[-1].append(value_568)
                                                        local_t2p_l1643_d4ad2a95d2_568 = value_568
                                                        _roots.scopes[-1].append(local_t2p_l1643_d4ad2a95d2_568)
                                                    with _roots.heap.statement_context:
                                                        value_570 = local_t2p_l1614_dc3e676bc8_12.get()
                                                        _stmt_stack[-1].append(value_570)
                                                        value_571 = _Cell(value_570)
                                                        _stmt_stack[-1].append(value_571)
                                                        value_572 = local_t2p_l1643_d4ad2a95d2_568
                                                        value_573 = _Cell(value_572)
                                                        _stmt_stack[-1].append(value_573)
                                                        value_574 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_571, value_573)
                                                    value_575 = local_t2p_l1643_d4ad2a95d2_568
                                                    value_576 = value_575
                                                value_577 = _roots.keep(value_576)
                                            return value_577
                                        value_578 = _roots.keep(value_560())
                                        value_579 = _Cell(value_578)
                                        _stmt_stack[-1].append(value_579)
                                        value_580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        _stmt_stack[-1].append(value_580)
                                        value_581 = _Cell(value_580)
                                        _stmt_stack[-1].append(value_581)
                                        value_582 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_579, value_581)
                                        value_583 = value_582
                                        value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_583,))
                                        _stmt_stack[-1].append(value_584)
                                        value_585 = _Cell(value_584)
                                        _stmt_stack[-1].append(value_585)
                                        value_586 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_585)
                                        if value_586:
                                            def value_588():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_589 = 0.0
                                                        value_590 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_589,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_591)
                                                    value_592 = value_591
                                                return value_592
                                            value_593 = _roots.keep(value_588())
                                            value_587 = value_593
                                        else:
                                            value_594 = local_t2p_l1614_dc3e676bc8_12.get()
                                            _stmt_stack[-1].append(value_594)
                                            value_595 = _Cell(value_594)
                                            _stmt_stack[-1].append(value_595)
                                            value_596 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_595)
                                            _stmt_stack[-1].append(value_596)
                                            value_597 = _Cell(value_596)
                                            _stmt_stack[-1].append(value_597)
                                            value_598 = _Cell("key")
                                            _stmt_stack[-1].append(value_598)
                                            value_599 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_597, value_598)
                                            _stmt_stack[-1].append(value_599)
                                            value_587 = value_599
                                        local_t2p_l1644_911c238d9f_599 = value_587
                                        _roots.scopes[-1].append(local_t2p_l1644_911c238d9f_599)
                                    value_601 = local_t2p_l1644_911c238d9f_599
                                    value_602 = value_601.tag
                                    value_603 = value_602 == 0
                                    value_604 = value_603
                                    if not value_603:
                                        value_605 = local_t2p_l1644_911c238d9f_599
                                        value_606 = value_605.tag
                                        value_607 = value_606 == 1
                                        value_604 = value_607
                                    if value_604:
                                        def value_609():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_610 = local_t2p_l1617_f1611a09e7_34.get()
                                                    _stmt_stack[-1].append(value_610)
                                                    value_611 = _Cell(value_610)
                                                    _stmt_stack[-1].append(value_611)
                                                    value_612 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_611)
                                                    _stmt_stack[-1].append(value_612)
                                                    local_t2p_l1645_351ce8d156_612 = value_612
                                                    _roots.scopes[-1].append(local_t2p_l1645_351ce8d156_612)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_614 = local_t2p_l1645_351ce8d156_612
                                                    value_615 = _Cell(value_614)
                                                    _stmt_stack[-1].append(value_615)
                                                    value_616 = "getItemKey"
                                                    value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_616,))
                                                    _stmt_stack[-1].append(value_617)
                                                    value_618 = _Cell(value_617)
                                                    _stmt_stack[-1].append(value_618)
                                                    value_619 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_615, value_618)
                                                    _stmt_stack[-1].append(value_619)
                                                    local_t2p_l1646_078e8ba391_619 = value_619
                                                    _roots.scopes[-1].append(local_t2p_l1646_078e8ba391_619)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_621 = local_t2p_l1645_351ce8d156_612
                                                    value_622 = _Cell(value_621)
                                                    _stmt_stack[-1].append(value_622)
                                                    value_623 = local_t2p_l1646_078e8ba391_619
                                                    value_624 = _Cell(value_623)
                                                    _stmt_stack[-1].append(value_624)
                                                    value_625 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_622, value_624)
                                                    _stmt_stack[-1].append(value_625)
                                                    local_t2p_l1647_caa9f391ae_625 = value_625
                                                    _roots.scopes[-1].append(local_t2p_l1647_caa9f391ae_625)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_627 = local_t2p_l1647_caa9f391ae_625
                                                value_628 = _Cell(value_627)
                                                _stmt_stack[-1].append(value_628)
                                                value_629 = local_t2p_l1645_351ce8d156_612
                                                value_630 = _Cell(value_629)
                                                _stmt_stack[-1].append(value_630)
                                                value_631 = local_t2p_l1646_078e8ba391_619
                                                value_632 = _Cell(value_631)
                                                _stmt_stack[-1].append(value_632)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_633 = 0.0
                                                        value_634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_633,))
                                                        value_635 = _Cell(value_634)
                                                        value_636 = _Vector([value_635], 1)
                                                        local_t2p_l1648_8c5590b543_636 = _roots.bind(_Cell(value_636))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_638 = _roots.keep(local_t2p_l1648_8c5590b543_636)
                                                    value_639 = value_638
                                                value_640 = _Cell(value_639)
                                                _stmt_stack[-1].append(value_640)
                                                value_641 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_628, value_630, value_632, value_640)
                                                _stmt_stack[-1].append(value_641)
                                                value_642 = value_641
                                            return value_642
                                        value_643 = _roots.keep(value_609())
                                        value_608 = value_643
                                    else:
                                        value_644 = local_t2p_l1644_911c238d9f_599
                                        value_608 = value_644
                                    value_645 = _roots.keep(value_608)
                                value_559 = value_645
                            else:
                                value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                _stmt_stack[-1].append(value_646)
                                value_559 = value_646
                            value_647 = _Cell(value_559)
                            _stmt_stack[-1].append(value_647)
                            value_648 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_545, value_647)
                        with _roots.heap.statement_context:
                            value_649 = local_t2p_l1638_d4f7f28a68_490.get()
                            _stmt_stack[-1].append(value_649)
                            value_650 = _Cell(value_649)
                            _stmt_stack[-1].append(value_650)
                            value_651 = local_t2p_l1634_7cf79ce4ca_474.get()
                            _stmt_stack[-1].append(value_651)
                            value_652 = _Cell(value_651)
                            _stmt_stack[-1].append(value_652)
                            value_653 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_652)
                            _stmt_stack[-1].append(value_653)
                            value_654 = _Cell(value_653)
                            _stmt_stack[-1].append(value_654)
                            value_655 = 0.0
                            value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_655,))
                            _stmt_stack[-1].append(value_656)
                            value_657 = _Cell(value_656)
                            _stmt_stack[-1].append(value_657)
                            value_658 = _Cell("Gt")
                            _stmt_stack[-1].append(value_658)
                            value_659 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_654, value_657, value_658)
                            value_660 = value_659
                            value_661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_660,))
                            _stmt_stack[-1].append(value_661)
                            value_662 = _Cell(value_661)
                            _stmt_stack[-1].append(value_662)
                            value_663 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_662)
                            if value_663:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_665():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_666 = local_t2p_l1636_4c9d6a5726_482.get()
                                                        _stmt_stack[-1].append(value_666)
                                                        value_667 = _Cell(value_666)
                                                        _stmt_stack[-1].append(value_667)
                                                        value_668 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_667)
                                                        _stmt_stack[-1].append(value_668)
                                                        value_669 = _Cell(value_668)
                                                        _stmt_stack[-1].append(value_669)
                                                        value_670 = local_t2p_l1634_7cf79ce4ca_474.get()
                                                        _stmt_stack[-1].append(value_670)
                                                        value_671 = _Cell(value_670)
                                                        _stmt_stack[-1].append(value_671)
                                                        value_672 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_671)
                                                        _stmt_stack[-1].append(value_672)
                                                        value_673 = _Cell(value_672)
                                                        _stmt_stack[-1].append(value_673)
                                                        value_674 = 1.0
                                                        value_675 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_674,))
                                                        _stmt_stack[-1].append(value_675)
                                                        value_676 = _Cell(value_675)
                                                        _stmt_stack[-1].append(value_676)
                                                        value_677 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_673, value_676)
                                                        _stmt_stack[-1].append(value_677)
                                                        value_678 = _Cell(value_677)
                                                        _stmt_stack[-1].append(value_678)
                                                        value_679 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_669, value_678)
                                                        _stmt_stack[-1].append(value_679)
                                                        local_t2p_l1649_35b3f8847f_679 = value_679
                                                        _roots.scopes[-1].append(local_t2p_l1649_35b3f8847f_679)
                                                    with _roots.heap.statement_context:
                                                        value_681 = local_t2p_l1615_5019fb7d16_21.get()
                                                        _stmt_stack[-1].append(value_681)
                                                        value_682 = _Cell(value_681)
                                                        _stmt_stack[-1].append(value_682)
                                                        value_683 = local_t2p_l1649_35b3f8847f_679
                                                        value_684 = _Cell(value_683)
                                                        _stmt_stack[-1].append(value_684)
                                                        value_685 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_682, value_684)
                                                    value_686 = local_t2p_l1649_35b3f8847f_679
                                                    value_687 = value_686
                                                value_688 = _roots.keep(value_687)
                                            return value_688
                                        value_689 = _roots.keep(value_665())
                                        value_690 = _Cell(value_689)
                                        _stmt_stack[-1].append(value_690)
                                        value_691 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        _stmt_stack[-1].append(value_691)
                                        value_692 = _Cell(value_691)
                                        _stmt_stack[-1].append(value_692)
                                        value_693 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_690, value_692)
                                        value_694 = value_693
                                        value_695 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_694,))
                                        _stmt_stack[-1].append(value_695)
                                        value_696 = _Cell(value_695)
                                        _stmt_stack[-1].append(value_696)
                                        value_697 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_696)
                                        if value_697:
                                            def value_699():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_700 = 0.0
                                                        value_701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_700,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_702 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_702)
                                                    value_703 = value_702
                                                return value_703
                                            value_704 = _roots.keep(value_699())
                                            value_698 = value_704
                                        else:
                                            value_705 = local_t2p_l1615_5019fb7d16_21.get()
                                            _stmt_stack[-1].append(value_705)
                                            value_706 = _Cell(value_705)
                                            _stmt_stack[-1].append(value_706)
                                            value_707 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_706)
                                            _stmt_stack[-1].append(value_707)
                                            value_708 = _Cell(value_707)
                                            _stmt_stack[-1].append(value_708)
                                            value_709 = _Cell("key")
                                            _stmt_stack[-1].append(value_709)
                                            value_710 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_708, value_709)
                                            _stmt_stack[-1].append(value_710)
                                            value_698 = value_710
                                        local_t2p_l1650_2056037574_710 = value_698
                                        _roots.scopes[-1].append(local_t2p_l1650_2056037574_710)
                                    value_712 = local_t2p_l1650_2056037574_710
                                    value_713 = value_712.tag
                                    value_714 = value_713 == 0
                                    value_715 = value_714
                                    if not value_714:
                                        value_716 = local_t2p_l1650_2056037574_710
                                        value_717 = value_716.tag
                                        value_718 = value_717 == 1
                                        value_715 = value_718
                                    if value_715:
                                        def value_720():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_721 = local_t2p_l1617_f1611a09e7_34.get()
                                                    _stmt_stack[-1].append(value_721)
                                                    value_722 = _Cell(value_721)
                                                    _stmt_stack[-1].append(value_722)
                                                    value_723 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_722)
                                                    _stmt_stack[-1].append(value_723)
                                                    local_t2p_l1651_c6cff4643a_723 = value_723
                                                    _roots.scopes[-1].append(local_t2p_l1651_c6cff4643a_723)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_725 = local_t2p_l1651_c6cff4643a_723
                                                    value_726 = _Cell(value_725)
                                                    _stmt_stack[-1].append(value_726)
                                                    value_727 = "getItemKey"
                                                    value_728 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_727,))
                                                    _stmt_stack[-1].append(value_728)
                                                    value_729 = _Cell(value_728)
                                                    _stmt_stack[-1].append(value_729)
                                                    value_730 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_726, value_729)
                                                    _stmt_stack[-1].append(value_730)
                                                    local_t2p_l1652_9702237bc9_730 = value_730
                                                    _roots.scopes[-1].append(local_t2p_l1652_9702237bc9_730)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_732 = local_t2p_l1651_c6cff4643a_723
                                                    value_733 = _Cell(value_732)
                                                    _stmt_stack[-1].append(value_733)
                                                    value_734 = local_t2p_l1652_9702237bc9_730
                                                    value_735 = _Cell(value_734)
                                                    _stmt_stack[-1].append(value_735)
                                                    value_736 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_733, value_735)
                                                    _stmt_stack[-1].append(value_736)
                                                    local_t2p_l1653_8a65f493a7_736 = value_736
                                                    _roots.scopes[-1].append(local_t2p_l1653_8a65f493a7_736)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_738 = local_t2p_l1653_8a65f493a7_736
                                                value_739 = _Cell(value_738)
                                                _stmt_stack[-1].append(value_739)
                                                value_740 = local_t2p_l1651_c6cff4643a_723
                                                value_741 = _Cell(value_740)
                                                _stmt_stack[-1].append(value_741)
                                                value_742 = local_t2p_l1652_9702237bc9_730
                                                value_743 = _Cell(value_742)
                                                _stmt_stack[-1].append(value_743)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_744 = local_t2p_l1634_7cf79ce4ca_474.get()
                                                        _stmt_stack[-1].append(value_744)
                                                        value_745 = _Cell(value_744)
                                                        _stmt_stack[-1].append(value_745)
                                                        value_746 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_745)
                                                        _stmt_stack[-1].append(value_746)
                                                        value_747 = _Cell(value_746)
                                                        _stmt_stack[-1].append(value_747)
                                                        value_748 = 1.0
                                                        value_749 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_748,))
                                                        _stmt_stack[-1].append(value_749)
                                                        value_750 = _Cell(value_749)
                                                        _stmt_stack[-1].append(value_750)
                                                        value_751 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_747, value_750)
                                                        _stmt_stack[-1].append(value_751)
                                                        value_752 = _Cell(value_751)
                                                        _stmt_stack[-1].append(value_752)
                                                        value_753 = _roots.keep(_Vector([value_752], 1))
                                                        local_t2p_l1654_2f434f69d8_753 = _roots.bind(_Cell(value_753))
                                                    value_755 = _roots.keep(local_t2p_l1654_2f434f69d8_753)
                                                    value_756 = value_755
                                                value_757 = _Cell(value_756)
                                                _stmt_stack[-1].append(value_757)
                                                value_758 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_739, value_741, value_743, value_757)
                                                _stmt_stack[-1].append(value_758)
                                                value_759 = value_758
                                            return value_759
                                        value_760 = _roots.keep(value_720())
                                        value_719 = value_760
                                    else:
                                        value_761 = local_t2p_l1650_2056037574_710
                                        value_719 = value_761
                                    value_762 = _roots.keep(value_719)
                                value_664 = value_762
                            else:
                                value_763 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                _stmt_stack[-1].append(value_763)
                                value_664 = value_763
                            value_764 = _Cell(value_664)
                            _stmt_stack[-1].append(value_764)
                            value_765 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_650, value_764)
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_766 = local_t2p_l1635_2082b84d04_478.get()
                                    _stmt_stack[-1].append(value_766)
                                    value_767 = _Cell(value_766)
                                    _stmt_stack[-1].append(value_767)
                                    value_768 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_767)
                                    _stmt_stack[-1].append(value_768)
                                    value_769 = _Cell(value_768)
                                    _stmt_stack[-1].append(value_769)
                                    value_770 = local_t2p_l1634_7cf79ce4ca_474.get()
                                    _stmt_stack[-1].append(value_770)
                                    value_771 = _Cell(value_770)
                                    _stmt_stack[-1].append(value_771)
                                    value_772 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_771)
                                    _stmt_stack[-1].append(value_772)
                                    value_773 = _Cell(value_772)
                                    _stmt_stack[-1].append(value_773)
                                    value_774 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_769, value_773)
                                    value_775 = not (value_774)
                                    value_776 = value_775
                                    value_777 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_776,))
                                    _stmt_stack[-1].append(value_777)
                                    local_t2p_l1655_2e621b3027_777 = value_777
                                    _roots.scopes[-1].append(local_t2p_l1655_2e621b3027_777)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_779 = local_t2p_l1655_2e621b3027_777
                                value_780 = _Cell(value_779)
                                _stmt_stack[-1].append(value_780)
                                value_781 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_780)
                                if value_781:
                                    value_783 = local_t2p_l1655_2e621b3027_777
                                    value_782 = value_783
                                else:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_784 = local_t2p_l1634_7cf79ce4ca_474.get()
                                            _stmt_stack[-1].append(value_784)
                                            value_785 = _Cell(value_784)
                                            _stmt_stack[-1].append(value_785)
                                            value_786 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_785)
                                            _stmt_stack[-1].append(value_786)
                                            value_787 = _Cell(value_786)
                                            _stmt_stack[-1].append(value_787)
                                            value_788 = 0.0
                                            value_789 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_788,))
                                            _stmt_stack[-1].append(value_789)
                                            value_790 = _Cell(value_789)
                                            _stmt_stack[-1].append(value_790)
                                            value_791 = _Cell("Gt")
                                            _stmt_stack[-1].append(value_791)
                                            value_792 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_787, value_790, value_791)
                                            value_793 = value_792
                                            value_794 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_793,))
                                            _stmt_stack[-1].append(value_794)
                                            local_t2p_l1656_22616d5f26_794 = _roots.bind(_Cell(value_794))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                                    value_796 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_796:
                                                    break
                                                try:
                                                    def value_797():
                                                        with _roots.heap.statement_context:
                                                            value_798 = local_t2p_l1656_22616d5f26_794.get()
                                                            _stmt_stack[-1].append(value_798)
                                                            value_799 = _Cell(value_798)
                                                            _stmt_stack[-1].append(value_799)
                                                            value_800 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_799)
                                                            if value_800:
                                                                with _roots.heap.statement_context:
                                                                    value_801 = local_t2p_l1635_2082b84d04_478.get()
                                                                    _stmt_stack[-1].append(value_801)
                                                                    value_802 = _Cell(value_801)
                                                                    _stmt_stack[-1].append(value_802)
                                                                    value_803 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_802)
                                                                    _stmt_stack[-1].append(value_803)
                                                                    value_804 = _Cell(value_803)
                                                                    _stmt_stack[-1].append(value_804)
                                                                    value_805 = 0.0
                                                                    value_806 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_805,))
                                                                    _stmt_stack[-1].append(value_806)
                                                                    value_807 = _Cell(value_806)
                                                                    _stmt_stack[-1].append(value_807)
                                                                    value_808 = _Cell("Gt")
                                                                    _stmt_stack[-1].append(value_808)
                                                                    value_809 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_804, value_807, value_808)
                                                                    value_810 = value_809
                                                                    value_811 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_810,))
                                                                    _stmt_stack[-1].append(value_811)
                                                                    local_t2p_l1656_22616d5f26_794.value = value_811
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                        with _roots.heap.statement_context:
                                                            value_812 = local_t2p_l1656_22616d5f26_794.get()
                                                            _stmt_stack[-1].append(value_812)
                                                            value_813 = _Cell(value_812)
                                                            _stmt_stack[-1].append(value_813)
                                                            value_814 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_813)
                                                            if value_814:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_815 = local_t2p_l1616_53e1bde191_30.get()
                                                                                    _stmt_stack[-1].append(value_815)
                                                                                    value_816 = _Cell(value_815)
                                                                                    _stmt_stack[-1].append(value_816)
                                                                                    value_817 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_816)
                                                                                    _stmt_stack[-1].append(value_817)
                                                                                    local_t2p_l1657_176301b59b_817 = value_817
                                                                                    _roots.scopes[-1].append(local_t2p_l1657_176301b59b_817)
                                                                                with _roots.heap.statement_context:
                                                                                    value_819 = local_t2p_l1657_176301b59b_817
                                                                                    value_820 = _Cell(value_819)
                                                                                    _stmt_stack[-1].append(value_820)
                                                                                    value_821 = "getItemKey"
                                                                                    value_822 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_821,))
                                                                                    _stmt_stack[-1].append(value_822)
                                                                                    value_823 = _Cell(value_822)
                                                                                    _stmt_stack[-1].append(value_823)
                                                                                    value_824 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_820, value_823)
                                                                                    _stmt_stack[-1].append(value_824)
                                                                                    local_t2p_l1658_8720df9d88_824 = value_824
                                                                                    _roots.scopes[-1].append(local_t2p_l1658_8720df9d88_824)
                                                                                with _roots.heap.statement_context:
                                                                                    value_826 = local_t2p_l1657_176301b59b_817
                                                                                    value_827 = _Cell(value_826)
                                                                                    _stmt_stack[-1].append(value_827)
                                                                                    value_828 = local_t2p_l1658_8720df9d88_824
                                                                                    value_829 = _Cell(value_828)
                                                                                    _stmt_stack[-1].append(value_829)
                                                                                    value_830 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_827, value_829)
                                                                                    _stmt_stack[-1].append(value_830)
                                                                                    local_t2p_l1659_bbf23fe095_830 = value_830
                                                                                    _roots.scopes[-1].append(local_t2p_l1659_bbf23fe095_830)
                                                                                value_832 = local_t2p_l1659_bbf23fe095_830
                                                                                value_833 = _Cell(value_832)
                                                                                _stmt_stack[-1].append(value_833)
                                                                                value_834 = local_t2p_l1657_176301b59b_817
                                                                                value_835 = _Cell(value_834)
                                                                                _stmt_stack[-1].append(value_835)
                                                                                value_836 = local_t2p_l1658_8720df9d88_824
                                                                                value_837 = _Cell(value_836)
                                                                                _stmt_stack[-1].append(value_837)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_838 = 0.0
                                                                                        value_839 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_838,))
                                                                                        value_840 = _Cell(value_839)
                                                                                        value_841 = _Vector([value_840], 1)
                                                                                        local_t2p_l1660_fd26f1426b_841 = _roots.bind(_Cell(value_841))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_843 = _roots.keep(local_t2p_l1660_fd26f1426b_841)
                                                                                    value_844 = value_843
                                                                                value_845 = _Cell(value_844)
                                                                                _stmt_stack[-1].append(value_845)
                                                                                value_846 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_833, value_835, value_837, value_845)
                                                                                _stmt_stack[-1].append(value_846)
                                                                                value_847 = value_846
                                                                            value_848 = _Cell(value_847)
                                                                            _stmt_stack[-1].append(value_848)
                                                                            value_849 = local_t2p_l1637_e0c92e45a2_486.get()
                                                                            _stmt_stack[-1].append(value_849)
                                                                            value_850 = _Cell(value_849)
                                                                            _stmt_stack[-1].append(value_850)
                                                                            value_851 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_850)
                                                                            _stmt_stack[-1].append(value_851)
                                                                            value_852 = _Cell(value_851)
                                                                            _stmt_stack[-1].append(value_852)
                                                                            value_853 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_848, value_852)
                                                                            value_854 = not (value_853)
                                                                            value_855 = value_854
                                                                            value_856 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_855,))
                                                                            _stmt_stack[-1].append(value_856)
                                                                            local_t2p_l1661_52dbb4c987_856 = value_856
                                                                            _roots.scopes[-1].append(local_t2p_l1661_52dbb4c987_856)
                                                                        value_858 = local_t2p_l1661_52dbb4c987_856
                                                                        value_859 = _Cell(value_858)
                                                                        _stmt_stack[-1].append(value_859)
                                                                        value_860 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_859)
                                                                        if value_860:
                                                                            value_862 = local_t2p_l1661_52dbb4c987_856
                                                                            value_861 = value_862
                                                                        else:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_863 = local_t2p_l1616_53e1bde191_30.get()
                                                                                    _stmt_stack[-1].append(value_863)
                                                                                    value_864 = _Cell(value_863)
                                                                                    _stmt_stack[-1].append(value_864)
                                                                                    value_865 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_864)
                                                                                    _stmt_stack[-1].append(value_865)
                                                                                    local_t2p_l1662_2eeae88397_865 = value_865
                                                                                    _roots.scopes[-1].append(local_t2p_l1662_2eeae88397_865)
                                                                                with _roots.heap.statement_context:
                                                                                    value_867 = local_t2p_l1662_2eeae88397_865
                                                                                    value_868 = _Cell(value_867)
                                                                                    _stmt_stack[-1].append(value_868)
                                                                                    value_869 = "getItemKey"
                                                                                    value_870 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_869,))
                                                                                    _stmt_stack[-1].append(value_870)
                                                                                    value_871 = _Cell(value_870)
                                                                                    _stmt_stack[-1].append(value_871)
                                                                                    value_872 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_868, value_871)
                                                                                    _stmt_stack[-1].append(value_872)
                                                                                    local_t2p_l1663_6fcafa651f_872 = value_872
                                                                                    _roots.scopes[-1].append(local_t2p_l1663_6fcafa651f_872)
                                                                                with _roots.heap.statement_context:
                                                                                    value_874 = local_t2p_l1662_2eeae88397_865
                                                                                    value_875 = _Cell(value_874)
                                                                                    _stmt_stack[-1].append(value_875)
                                                                                    value_876 = local_t2p_l1663_6fcafa651f_872
                                                                                    value_877 = _Cell(value_876)
                                                                                    _stmt_stack[-1].append(value_877)
                                                                                    value_878 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_875, value_877)
                                                                                    _stmt_stack[-1].append(value_878)
                                                                                    local_t2p_l1664_c9faccc141_878 = value_878
                                                                                    _roots.scopes[-1].append(local_t2p_l1664_c9faccc141_878)
                                                                                value_880 = local_t2p_l1664_c9faccc141_878
                                                                                value_881 = _Cell(value_880)
                                                                                _stmt_stack[-1].append(value_881)
                                                                                value_882 = local_t2p_l1662_2eeae88397_865
                                                                                value_883 = _Cell(value_882)
                                                                                _stmt_stack[-1].append(value_883)
                                                                                value_884 = local_t2p_l1663_6fcafa651f_872
                                                                                value_885 = _Cell(value_884)
                                                                                _stmt_stack[-1].append(value_885)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_886 = local_t2p_l1635_2082b84d04_478.get()
                                                                                        _stmt_stack[-1].append(value_886)
                                                                                        value_887 = _Cell(value_886)
                                                                                        _stmt_stack[-1].append(value_887)
                                                                                        value_888 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_887)
                                                                                        _stmt_stack[-1].append(value_888)
                                                                                        value_889 = _Cell(value_888)
                                                                                        _stmt_stack[-1].append(value_889)
                                                                                        value_890 = 1.0
                                                                                        value_891 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_890,))
                                                                                        _stmt_stack[-1].append(value_891)
                                                                                        value_892 = _Cell(value_891)
                                                                                        _stmt_stack[-1].append(value_892)
                                                                                        value_893 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_889, value_892)
                                                                                        _stmt_stack[-1].append(value_893)
                                                                                        value_894 = _Cell(value_893)
                                                                                        _stmt_stack[-1].append(value_894)
                                                                                        value_895 = _roots.keep(_Vector([value_894], 1))
                                                                                        local_t2p_l1665_b144d6a97b_895 = _roots.bind(_Cell(value_895))
                                                                                    value_897 = _roots.keep(local_t2p_l1665_b144d6a97b_895)
                                                                                    value_898 = value_897
                                                                                value_899 = _Cell(value_898)
                                                                                _stmt_stack[-1].append(value_899)
                                                                                value_900 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_881, value_883, value_885, value_899)
                                                                                _stmt_stack[-1].append(value_900)
                                                                                value_901 = value_900
                                                                            value_902 = _Cell(value_901)
                                                                            _stmt_stack[-1].append(value_902)
                                                                            value_903 = local_t2p_l1638_d4f7f28a68_490.get()
                                                                            _stmt_stack[-1].append(value_903)
                                                                            value_904 = _Cell(value_903)
                                                                            _stmt_stack[-1].append(value_904)
                                                                            value_905 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_904)
                                                                            _stmt_stack[-1].append(value_905)
                                                                            value_906 = _Cell(value_905)
                                                                            _stmt_stack[-1].append(value_906)
                                                                            value_907 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_902, value_906)
                                                                            value_908 = not (value_907)
                                                                            value_909 = value_908
                                                                            value_910 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_909,))
                                                                            _stmt_stack[-1].append(value_910)
                                                                            value_861 = value_910
                                                                        value_911 = _roots.keep(value_861)
                                                                    local_t2p_l1656_22616d5f26_794.value = value_911
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    value_797()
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
                                        value_912 = local_t2p_l1656_22616d5f26_794.get()
                                        _stmt_stack[-1].append(value_912)
                                        value_913 = value_912
                                    value_782 = value_913
                                value_914 = _roots.keep(value_782)
                            value_915 = _Cell(value_914)
                            _stmt_stack[-1].append(value_915)
                            value_916 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_915)
                            if value_916:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_917 = _Cell("item")
                                        _stmt_stack[-1].append(value_917)
                                        value_918 = _Cell(False)
                                        _stmt_stack[-1].append(value_918)
                                        value_919 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_917, value_918)
                                        _stmt_stack[-1].append(value_919)
                                        local_t2p_l1666_30135c028e_919 = _roots.bind(_Cell(value_919))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_921 = _Cell("behavior")
                                        _stmt_stack[-1].append(value_921)
                                        value_922 = _Cell(False)
                                        _stmt_stack[-1].append(value_922)
                                        value_923 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_921, value_922)
                                        _stmt_stack[-1].append(value_923)
                                        local_t2p_l1667_c06ade3d60_923 = _roots.bind(_Cell(value_923))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_925():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_926 = True
                                                        value_927 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_926,))
                                                        local_t2p_l1668_37c393edcf_927 = value_927
                                                        _roots.scopes[-1].append(local_t2p_l1668_37c393edcf_927)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_929 = local_t2p_l1620_77574b5ffb_46.get()
                                                        _stmt_stack[-1].append(value_929)
                                                        value_930 = _Cell(value_929)
                                                        _stmt_stack[-1].append(value_930)
                                                        value_931 = local_t2p_l1668_37c393edcf_927
                                                        value_932 = _Cell(value_931)
                                                        _stmt_stack[-1].append(value_932)
                                                        value_933 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_930, value_932)
                                                    value_934 = local_t2p_l1668_37c393edcf_927
                                                    value_935 = value_934
                                                value_936 = _roots.keep(value_935)
                                            return value_936
                                        value_937 = _roots.keep(value_925())
                                    with _roots.heap.statement_context:
                                        value_938 = local_t2p_l1666_30135c028e_919.get()
                                        _stmt_stack[-1].append(value_938)
                                        value_939 = _Cell(value_938)
                                        _stmt_stack[-1].append(value_939)
                                        value_940 = local_t2p_l1634_7cf79ce4ca_474.get()
                                        _stmt_stack[-1].append(value_940)
                                        value_941 = _Cell(value_940)
                                        _stmt_stack[-1].append(value_941)
                                        value_942 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_941)
                                        _stmt_stack[-1].append(value_942)
                                        value_943 = _Cell(value_942)
                                        _stmt_stack[-1].append(value_943)
                                        value_944 = 0.0
                                        value_945 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_944,))
                                        _stmt_stack[-1].append(value_945)
                                        value_946 = _Cell(value_945)
                                        _stmt_stack[-1].append(value_946)
                                        value_947 = _Cell("Gt")
                                        _stmt_stack[-1].append(value_947)
                                        value_948 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_943, value_946, value_947)
                                        value_949 = value_948
                                        value_950 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_949,))
                                        _stmt_stack[-1].append(value_950)
                                        value_951 = _Cell(value_950)
                                        _stmt_stack[-1].append(value_951)
                                        value_952 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_951)
                                        if value_952:
                                            def value_954():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_955 = local_t2p_l1606_9baef8b129_1.get()
                                                                local_t2p_l1669_9d7e7266e5_955 = value_955
                                                                _roots.scopes[-1].append(local_t2p_l1669_9d7e7266e5_955)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_957 = local_t2p_l1669_9d7e7266e5_955
                                                                value_958 = _Cell(value_957)
                                                                _stmt_stack[-1].append(value_958)
                                                                value_959 = "getVirtualItemForOffset"
                                                                value_960 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_959,))
                                                                _stmt_stack[-1].append(value_960)
                                                                value_961 = _Cell(value_960)
                                                                _stmt_stack[-1].append(value_961)
                                                                value_962 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_958, value_961)
                                                                _stmt_stack[-1].append(value_962)
                                                                local_t2p_l1670_d1f716a6cc_962 = value_962
                                                                _roots.scopes[-1].append(local_t2p_l1670_d1f716a6cc_962)
                                                            with _roots.heap.statement_context:
                                                                value_964 = local_t2p_l1669_9d7e7266e5_955
                                                                value_965 = _Cell(value_964)
                                                                _stmt_stack[-1].append(value_965)
                                                                value_966 = local_t2p_l1670_d1f716a6cc_962
                                                                value_967 = _Cell(value_966)
                                                                _stmt_stack[-1].append(value_967)
                                                                value_968 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_965, value_967)
                                                                _stmt_stack[-1].append(value_968)
                                                                local_t2p_l1671_6371ac42f6_968 = value_968
                                                                _roots.scopes[-1].append(local_t2p_l1671_6371ac42f6_968)
                                                            value_970 = local_t2p_l1671_6371ac42f6_968
                                                            value_971 = _Cell(value_970)
                                                            _stmt_stack[-1].append(value_971)
                                                            value_972 = local_t2p_l1669_9d7e7266e5_955
                                                            value_973 = _Cell(value_972)
                                                            _stmt_stack[-1].append(value_973)
                                                            value_974 = local_t2p_l1670_d1f716a6cc_962
                                                            value_975 = _Cell(value_974)
                                                            _stmt_stack[-1].append(value_975)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_976 = local_t2p_l1606_9baef8b129_1.get()
                                                                            local_t2p_l1672_81284dc594_976 = value_976
                                                                            _roots.scopes[-1].append(local_t2p_l1672_81284dc594_976)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_978 = local_t2p_l1672_81284dc594_976
                                                                            value_979 = _Cell(value_978)
                                                                            _stmt_stack[-1].append(value_979)
                                                                            value_980 = "getScrollOffset"
                                                                            value_981 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_980,))
                                                                            _stmt_stack[-1].append(value_981)
                                                                            value_982 = _Cell(value_981)
                                                                            _stmt_stack[-1].append(value_982)
                                                                            value_983 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_979, value_982)
                                                                            _stmt_stack[-1].append(value_983)
                                                                            local_t2p_l1673_422f307572_983 = value_983
                                                                            _roots.scopes[-1].append(local_t2p_l1673_422f307572_983)
                                                                        with _roots.heap.statement_context:
                                                                            value_985 = local_t2p_l1672_81284dc594_976
                                                                            value_986 = _Cell(value_985)
                                                                            _stmt_stack[-1].append(value_986)
                                                                            value_987 = local_t2p_l1673_422f307572_983
                                                                            value_988 = _Cell(value_987)
                                                                            _stmt_stack[-1].append(value_988)
                                                                            value_989 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_986, value_988)
                                                                            _stmt_stack[-1].append(value_989)
                                                                            local_t2p_l1674_9f13339adc_989 = value_989
                                                                            _roots.scopes[-1].append(local_t2p_l1674_9f13339adc_989)
                                                                        value_991 = local_t2p_l1674_9f13339adc_989
                                                                        value_992 = _Cell(value_991)
                                                                        _stmt_stack[-1].append(value_992)
                                                                        value_993 = local_t2p_l1672_81284dc594_976
                                                                        value_994 = _Cell(value_993)
                                                                        _stmt_stack[-1].append(value_994)
                                                                        value_995 = local_t2p_l1673_422f307572_983
                                                                        value_996 = _Cell(value_995)
                                                                        _stmt_stack[-1].append(value_996)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_997 = _Vector([], 0)
                                                                                local_t2p_l1675_fb8b5f4f14_997 = _roots.bind(_Cell(value_997))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_999 = _roots.keep(local_t2p_l1675_fb8b5f4f14_997)
                                                                            value_1000 = value_999
                                                                        value_1001 = _Cell(value_1000)
                                                                        _stmt_stack[-1].append(value_1001)
                                                                        value_1002 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_992, value_994, value_996, value_1001)
                                                                        _stmt_stack[-1].append(value_1002)
                                                                        value_1003 = value_1002
                                                                    value_1004 = _Cell(value_1003)
                                                                    _stmt_stack[-1].append(value_1004)
                                                                    value_1005 = _roots.keep(_Vector([value_1004], 1))
                                                                    local_t2p_l1676_cd24b91367_1005 = _roots.bind(_Cell(value_1005))
                                                                value_1007 = _roots.keep(local_t2p_l1676_cd24b91367_1005)
                                                                value_1008 = value_1007
                                                            value_1009 = _Cell(value_1008)
                                                            _stmt_stack[-1].append(value_1009)
                                                            value_1010 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_971, value_973, value_975, value_1009)
                                                            _stmt_stack[-1].append(value_1010)
                                                            value_1011 = value_1010
                                                        local_t2p_l1677_ab66f141b7_1011 = value_1011
                                                        _roots.scopes[-1].append(local_t2p_l1677_ab66f141b7_1011)
                                                    value_1013 = local_t2p_l1677_ab66f141b7_1011
                                                    value_1014 = value_1013.tag
                                                    value_1015 = value_1014 == 0
                                                    value_1016 = value_1015
                                                    if not value_1015:
                                                        value_1017 = local_t2p_l1677_ab66f141b7_1011
                                                        value_1018 = value_1017.tag
                                                        value_1019 = value_1018 == 1
                                                        value_1016 = value_1019
                                                    if value_1016:
                                                        value_1021 = local_t2p_l1636_4c9d6a5726_482.get()
                                                        _stmt_stack[-1].append(value_1021)
                                                        value_1022 = _Cell(value_1021)
                                                        _stmt_stack[-1].append(value_1022)
                                                        value_1023 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1022)
                                                        _stmt_stack[-1].append(value_1023)
                                                        value_1024 = _Cell(value_1023)
                                                        _stmt_stack[-1].append(value_1024)
                                                        value_1025 = 0.0
                                                        value_1026 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1025,))
                                                        _stmt_stack[-1].append(value_1026)
                                                        value_1027 = _Cell(value_1026)
                                                        _stmt_stack[-1].append(value_1027)
                                                        value_1028 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1024, value_1027)
                                                        _stmt_stack[-1].append(value_1028)
                                                        value_1020 = value_1028
                                                    else:
                                                        value_1029 = local_t2p_l1677_ab66f141b7_1011
                                                        value_1020 = value_1029
                                                    value_1030 = _roots.keep(value_1020)
                                                return value_1030
                                            value_1031 = _roots.keep(value_954())
                                            value_953 = value_1031
                                        else:
                                            value_1032 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            _stmt_stack[-1].append(value_1032)
                                            value_953 = value_1032
                                        value_1033 = _Cell(value_953)
                                        _stmt_stack[-1].append(value_1033)
                                        value_1034 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_939, value_1033)
                                    with _roots.heap.statement_context:
                                        value_1035 = local_t2p_l1666_30135c028e_919.get()
                                        _stmt_stack[-1].append(value_1035)
                                        value_1036 = _Cell(value_1035)
                                        _stmt_stack[-1].append(value_1036)
                                        value_1037 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1036)
                                        _stmt_stack[-1].append(value_1037)
                                        value_1038 = _Cell(value_1037)
                                        _stmt_stack[-1].append(value_1038)
                                        value_1039 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1038)
                                        if value_1039:
                                            def value_1040():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1041 = local_t2p_l1666_30135c028e_919.get()
                                                                        _stmt_stack[-1].append(value_1041)
                                                                        value_1042 = _Cell(value_1041)
                                                                        _stmt_stack[-1].append(value_1042)
                                                                        value_1043 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1042)
                                                                        _stmt_stack[-1].append(value_1043)
                                                                        value_1044 = _Cell(value_1043)
                                                                        _stmt_stack[-1].append(value_1044)
                                                                        value_1045 = _Cell("key")
                                                                        _stmt_stack[-1].append(value_1045)
                                                                        value_1046 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1044, value_1045)
                                                                        _stmt_stack[-1].append(value_1046)
                                                                        value_1047 = _Cell(value_1046)
                                                                        _stmt_stack[-1].append(value_1047)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_1048 = local_t2p_l1606_9baef8b129_1.get()
                                                                                local_t2p_l1678_c6eacc41ab_1048 = value_1048
                                                                                _roots.scopes[-1].append(local_t2p_l1678_c6eacc41ab_1048)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_1050 = local_t2p_l1678_c6eacc41ab_1048
                                                                                value_1051 = _Cell(value_1050)
                                                                                _stmt_stack[-1].append(value_1051)
                                                                                value_1052 = "getScrollOffset"
                                                                                value_1053 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1052,))
                                                                                _stmt_stack[-1].append(value_1053)
                                                                                value_1054 = _Cell(value_1053)
                                                                                _stmt_stack[-1].append(value_1054)
                                                                                value_1055 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1051, value_1054)
                                                                                _stmt_stack[-1].append(value_1055)
                                                                                local_t2p_l1679_46fe852cfd_1055 = value_1055
                                                                                _roots.scopes[-1].append(local_t2p_l1679_46fe852cfd_1055)
                                                                            with _roots.heap.statement_context:
                                                                                value_1057 = local_t2p_l1678_c6eacc41ab_1048
                                                                                value_1058 = _Cell(value_1057)
                                                                                _stmt_stack[-1].append(value_1058)
                                                                                value_1059 = local_t2p_l1679_46fe852cfd_1055
                                                                                value_1060 = _Cell(value_1059)
                                                                                _stmt_stack[-1].append(value_1060)
                                                                                value_1061 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1058, value_1060)
                                                                                _stmt_stack[-1].append(value_1061)
                                                                                local_t2p_l1680_abe991f14e_1061 = value_1061
                                                                                _roots.scopes[-1].append(local_t2p_l1680_abe991f14e_1061)
                                                                            value_1063 = local_t2p_l1680_abe991f14e_1061
                                                                            value_1064 = _Cell(value_1063)
                                                                            _stmt_stack[-1].append(value_1064)
                                                                            value_1065 = local_t2p_l1678_c6eacc41ab_1048
                                                                            value_1066 = _Cell(value_1065)
                                                                            _stmt_stack[-1].append(value_1066)
                                                                            value_1067 = local_t2p_l1679_46fe852cfd_1055
                                                                            value_1068 = _Cell(value_1067)
                                                                            _stmt_stack[-1].append(value_1068)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_1069 = _Vector([], 0)
                                                                                    local_t2p_l1681_d4ba3146b3_1069 = _roots.bind(_Cell(value_1069))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_1071 = _roots.keep(local_t2p_l1681_d4ba3146b3_1069)
                                                                                value_1072 = value_1071
                                                                            value_1073 = _Cell(value_1072)
                                                                            _stmt_stack[-1].append(value_1073)
                                                                            value_1074 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1064, value_1066, value_1068, value_1073)
                                                                            _stmt_stack[-1].append(value_1074)
                                                                            value_1075 = value_1074
                                                                        value_1076 = _Cell(value_1075)
                                                                        _stmt_stack[-1].append(value_1076)
                                                                        value_1077 = local_t2p_l1666_30135c028e_919.get()
                                                                        _stmt_stack[-1].append(value_1077)
                                                                        value_1078 = _Cell(value_1077)
                                                                        _stmt_stack[-1].append(value_1078)
                                                                        value_1079 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1078)
                                                                        _stmt_stack[-1].append(value_1079)
                                                                        value_1080 = _Cell(value_1079)
                                                                        _stmt_stack[-1].append(value_1080)
                                                                        value_1081 = _Cell("start")
                                                                        _stmt_stack[-1].append(value_1081)
                                                                        value_1082 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1080, value_1081)
                                                                        _stmt_stack[-1].append(value_1082)
                                                                        value_1083 = _Cell(value_1082)
                                                                        _stmt_stack[-1].append(value_1083)
                                                                        value_1084 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_1076, value_1083)
                                                                        _stmt_stack[-1].append(value_1084)
                                                                        value_1085 = _Cell(value_1084)
                                                                        _stmt_stack[-1].append(value_1085)
                                                                        value_1086 = _roots.keep(_Vector([value_1047, value_1085], 2))
                                                                        local_t2p_l1682_9317f877b3_1086 = _roots.bind(_Cell(value_1086))
                                                                    value_1088 = _roots.keep(local_t2p_l1682_9317f877b3_1086)
                                                                    value_1089 = value_1088
                                                                value_1090 = _Cell(value_1089)
                                                                _stmt_stack[-1].append(value_1090)
                                                                value_1091 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_1090)
                                                                _stmt_stack[-1].append(value_1091)
                                                                local_t2p_l1683_417405a233_1091 = value_1091
                                                                _roots.scopes[-1].append(local_t2p_l1683_417405a233_1091)
                                                            with _roots.heap.statement_context:
                                                                value_1093 = local_t2p_l1618_0b7ee226e5_38.get()
                                                                _stmt_stack[-1].append(value_1093)
                                                                value_1094 = _Cell(value_1093)
                                                                _stmt_stack[-1].append(value_1094)
                                                                value_1095 = local_t2p_l1683_417405a233_1091
                                                                value_1096 = _Cell(value_1095)
                                                                _stmt_stack[-1].append(value_1096)
                                                                value_1097 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1094, value_1096)
                                                            value_1098 = local_t2p_l1683_417405a233_1091
                                                            value_1099 = value_1098
                                                        value_1100 = _roots.keep(value_1099)
                                            value_1040()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_1101 = local_t2p_l1667_c06ade3d60_923.get()
                                        _stmt_stack[-1].append(value_1101)
                                        value_1102 = _Cell(value_1101)
                                        _stmt_stack[-1].append(value_1102)
                                        value_1103 = local_t2p_l1616_53e1bde191_30.get()
                                        _stmt_stack[-1].append(value_1103)
                                        value_1104 = _Cell(value_1103)
                                        _stmt_stack[-1].append(value_1104)
                                        value_1105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1104)
                                        _stmt_stack[-1].append(value_1105)
                                        value_1106 = _Cell(value_1105)
                                        _stmt_stack[-1].append(value_1106)
                                        value_1107 = _Cell("followOnAppend")
                                        _stmt_stack[-1].append(value_1107)
                                        value_1108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1106, value_1107)
                                        _stmt_stack[-1].append(value_1108)
                                        value_1109 = _Cell(value_1108)
                                        _stmt_stack[-1].append(value_1109)
                                        value_1110 = True
                                        value_1111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1110,))
                                        _stmt_stack[-1].append(value_1111)
                                        value_1112 = _Cell(value_1111)
                                        _stmt_stack[-1].append(value_1112)
                                        value_1113 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1109, value_1112)
                                        value_1114 = value_1113
                                        value_1115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1114,))
                                        _stmt_stack[-1].append(value_1115)
                                        value_1116 = _Cell(value_1115)
                                        _stmt_stack[-1].append(value_1116)
                                        value_1117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1116)
                                        if value_1117:
                                            value_1119 = "auto"
                                            value_1120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1119,))
                                            _stmt_stack[-1].append(value_1120)
                                            value_1118 = value_1120
                                        else:
                                            def value_1121():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1122 = local_t2p_l1616_53e1bde191_30.get()
                                                        _stmt_stack[-1].append(value_1122)
                                                        value_1123 = _Cell(value_1122)
                                                        _stmt_stack[-1].append(value_1123)
                                                        value_1124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1123)
                                                        _stmt_stack[-1].append(value_1124)
                                                        value_1125 = _Cell(value_1124)
                                                        _stmt_stack[-1].append(value_1125)
                                                        value_1126 = _Cell("followOnAppend")
                                                        _stmt_stack[-1].append(value_1126)
                                                        value_1127 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1125, value_1126)
                                                        _stmt_stack[-1].append(value_1127)
                                                        local_t2p_l1684_164d789558_1127 = value_1127
                                                        _roots.scopes[-1].append(local_t2p_l1684_164d789558_1127)
                                                    value_1129 = local_t2p_l1684_164d789558_1127
                                                    value_1130 = _Cell(value_1129)
                                                    _stmt_stack[-1].append(value_1130)
                                                    value_1131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1130)
                                                    if value_1131:
                                                        value_1133 = local_t2p_l1684_164d789558_1127
                                                        value_1132 = value_1133
                                                    else:
                                                        value_1134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        _stmt_stack[-1].append(value_1134)
                                                        value_1132 = value_1134
                                                    value_1135 = _roots.keep(value_1132)
                                                return value_1135
                                            value_1136 = _roots.keep(value_1121())
                                            value_1118 = value_1136
                                        value_1137 = _Cell(value_1118)
                                        _stmt_stack[-1].append(value_1137)
                                        value_1138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1102, value_1137)
                                    with _roots.heap.statement_context:
                                        def value_1139():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1140 = local_t2p_l1667_c06ade3d60_923.get()
                                                    _stmt_stack[-1].append(value_1140)
                                                    value_1141 = _Cell(value_1140)
                                                    _stmt_stack[-1].append(value_1141)
                                                    value_1142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1141)
                                                    _stmt_stack[-1].append(value_1142)
                                                    local_t2p_l1685_791d5f4095_1142 = _roots.bind(_Cell(value_1142))
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_1144 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_1144:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_1145 = local_t2p_l1685_791d5f4095_1142.get()
                                                                _stmt_stack[-1].append(value_1145)
                                                                value_1146 = _Cell(value_1145)
                                                                _stmt_stack[-1].append(value_1146)
                                                                value_1147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1146)
                                                                if value_1147:
                                                                    with _roots.heap.statement_context:
                                                                        value_1148 = local_t2p_l1635_2082b84d04_478.get()
                                                                        _stmt_stack[-1].append(value_1148)
                                                                        value_1149 = _Cell(value_1148)
                                                                        _stmt_stack[-1].append(value_1149)
                                                                        value_1150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1149)
                                                                        _stmt_stack[-1].append(value_1150)
                                                                        value_1151 = _Cell(value_1150)
                                                                        _stmt_stack[-1].append(value_1151)
                                                                        value_1152 = local_t2p_l1634_7cf79ce4ca_474.get()
                                                                        _stmt_stack[-1].append(value_1152)
                                                                        value_1153 = _Cell(value_1152)
                                                                        _stmt_stack[-1].append(value_1153)
                                                                        value_1154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1153)
                                                                        _stmt_stack[-1].append(value_1154)
                                                                        value_1155 = _Cell(value_1154)
                                                                        _stmt_stack[-1].append(value_1155)
                                                                        value_1156 = _Cell("Gt")
                                                                        _stmt_stack[-1].append(value_1156)
                                                                        value_1157 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1151, value_1155, value_1156)
                                                                        value_1158 = value_1157
                                                                        value_1159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1158,))
                                                                        _stmt_stack[-1].append(value_1159)
                                                                        local_t2p_l1685_791d5f4095_1142.value = value_1159
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                value_1160 = local_t2p_l1685_791d5f4095_1142.get()
                                                                _stmt_stack[-1].append(value_1160)
                                                                value_1161 = _Cell(value_1160)
                                                                _stmt_stack[-1].append(value_1161)
                                                                value_1162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1161)
                                                                if value_1162:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_1163 = local_t2p_l1606_9baef8b129_1.get()
                                                                                local_t2p_l1686_fc54688f4c_1163 = value_1163
                                                                                _roots.scopes[-1].append(local_t2p_l1686_fc54688f4c_1163)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_1165 = local_t2p_l1686_fc54688f4c_1163
                                                                                value_1166 = _Cell(value_1165)
                                                                                _stmt_stack[-1].append(value_1166)
                                                                                value_1167 = "isAtEnd"
                                                                                value_1168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1167,))
                                                                                _stmt_stack[-1].append(value_1168)
                                                                                value_1169 = _Cell(value_1168)
                                                                                _stmt_stack[-1].append(value_1169)
                                                                                value_1170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1166, value_1169)
                                                                                _stmt_stack[-1].append(value_1170)
                                                                                local_t2p_l1687_333aa36c35_1170 = value_1170
                                                                                _roots.scopes[-1].append(local_t2p_l1687_333aa36c35_1170)
                                                                            with _roots.heap.statement_context:
                                                                                value_1172 = local_t2p_l1686_fc54688f4c_1163
                                                                                value_1173 = _Cell(value_1172)
                                                                                _stmt_stack[-1].append(value_1173)
                                                                                value_1174 = local_t2p_l1687_333aa36c35_1170
                                                                                value_1175 = _Cell(value_1174)
                                                                                _stmt_stack[-1].append(value_1175)
                                                                                value_1176 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1173, value_1175)
                                                                                _stmt_stack[-1].append(value_1176)
                                                                                local_t2p_l1688_0a5879c86c_1176 = value_1176
                                                                                _roots.scopes[-1].append(local_t2p_l1688_0a5879c86c_1176)
                                                                            value_1178 = local_t2p_l1688_0a5879c86c_1176
                                                                            value_1179 = _Cell(value_1178)
                                                                            _stmt_stack[-1].append(value_1179)
                                                                            value_1180 = local_t2p_l1686_fc54688f4c_1163
                                                                            value_1181 = _Cell(value_1180)
                                                                            _stmt_stack[-1].append(value_1181)
                                                                            value_1182 = local_t2p_l1687_333aa36c35_1170
                                                                            value_1183 = _Cell(value_1182)
                                                                            _stmt_stack[-1].append(value_1183)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1184 = local_t2p_l1617_f1611a09e7_34.get()
                                                                                    _stmt_stack[-1].append(value_1184)
                                                                                    value_1185 = _Cell(value_1184)
                                                                                    _stmt_stack[-1].append(value_1185)
                                                                                    value_1186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1185)
                                                                                    _stmt_stack[-1].append(value_1186)
                                                                                    value_1187 = _Cell(value_1186)
                                                                                    _stmt_stack[-1].append(value_1187)
                                                                                    value_1188 = _Cell("scrollEndThreshold")
                                                                                    _stmt_stack[-1].append(value_1188)
                                                                                    value_1189 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1187, value_1188)
                                                                                    _stmt_stack[-1].append(value_1189)
                                                                                    value_1190 = _Cell(value_1189)
                                                                                    _stmt_stack[-1].append(value_1190)
                                                                                    value_1191 = _roots.keep(_Vector([value_1190], 1))
                                                                                    local_t2p_l1689_c3f853fbdd_1191 = _roots.bind(_Cell(value_1191))
                                                                                value_1193 = _roots.keep(local_t2p_l1689_c3f853fbdd_1191)
                                                                                value_1194 = value_1193
                                                                            value_1195 = _Cell(value_1194)
                                                                            _stmt_stack[-1].append(value_1195)
                                                                            value_1196 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1179, value_1181, value_1183, value_1195)
                                                                            _stmt_stack[-1].append(value_1196)
                                                                            value_1197 = value_1196
                                                                        local_t2p_l1685_791d5f4095_1142.value = value_1197
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                value_1198 = local_t2p_l1685_791d5f4095_1142.get()
                                                                _stmt_stack[-1].append(value_1198)
                                                                value_1199 = _Cell(value_1198)
                                                                _stmt_stack[-1].append(value_1199)
                                                                value_1200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1199)
                                                                if value_1200:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1201 = local_t2p_l1634_7cf79ce4ca_474.get()
                                                                                _stmt_stack[-1].append(value_1201)
                                                                                value_1202 = _Cell(value_1201)
                                                                                _stmt_stack[-1].append(value_1202)
                                                                                value_1203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1202)
                                                                                _stmt_stack[-1].append(value_1203)
                                                                                value_1204 = _Cell(value_1203)
                                                                                _stmt_stack[-1].append(value_1204)
                                                                                value_1205 = 0.0
                                                                                value_1206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1205,))
                                                                                _stmt_stack[-1].append(value_1206)
                                                                                value_1207 = _Cell(value_1206)
                                                                                _stmt_stack[-1].append(value_1207)
                                                                                value_1208 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1204, value_1207)
                                                                                value_1209 = value_1208
                                                                                value_1210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1209,))
                                                                                _stmt_stack[-1].append(value_1210)
                                                                                local_t2p_l1690_235914cbbd_1210 = value_1210
                                                                                _roots.scopes[-1].append(local_t2p_l1690_235914cbbd_1210)
                                                                            value_1212 = local_t2p_l1690_235914cbbd_1210
                                                                            value_1213 = _Cell(value_1212)
                                                                            _stmt_stack[-1].append(value_1213)
                                                                            value_1214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1213)
                                                                            if value_1214:
                                                                                value_1216 = local_t2p_l1690_235914cbbd_1210
                                                                                value_1215 = value_1216
                                                                            else:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1217 = local_t2p_l1616_53e1bde191_30.get()
                                                                                        _stmt_stack[-1].append(value_1217)
                                                                                        value_1218 = _Cell(value_1217)
                                                                                        _stmt_stack[-1].append(value_1218)
                                                                                        value_1219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1218)
                                                                                        _stmt_stack[-1].append(value_1219)
                                                                                        local_t2p_l1691_5103abea50_1219 = value_1219
                                                                                        _roots.scopes[-1].append(local_t2p_l1691_5103abea50_1219)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1221 = local_t2p_l1691_5103abea50_1219
                                                                                        value_1222 = _Cell(value_1221)
                                                                                        _stmt_stack[-1].append(value_1222)
                                                                                        value_1223 = "getItemKey"
                                                                                        value_1224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1223,))
                                                                                        _stmt_stack[-1].append(value_1224)
                                                                                        value_1225 = _Cell(value_1224)
                                                                                        _stmt_stack[-1].append(value_1225)
                                                                                        value_1226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1222, value_1225)
                                                                                        _stmt_stack[-1].append(value_1226)
                                                                                        local_t2p_l1692_eda90cdc6e_1226 = value_1226
                                                                                        _roots.scopes[-1].append(local_t2p_l1692_eda90cdc6e_1226)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1228 = local_t2p_l1691_5103abea50_1219
                                                                                        value_1229 = _Cell(value_1228)
                                                                                        _stmt_stack[-1].append(value_1229)
                                                                                        value_1230 = local_t2p_l1692_eda90cdc6e_1226
                                                                                        value_1231 = _Cell(value_1230)
                                                                                        _stmt_stack[-1].append(value_1231)
                                                                                        value_1232 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1229, value_1231)
                                                                                        _stmt_stack[-1].append(value_1232)
                                                                                        local_t2p_l1693_155f42afa1_1232 = value_1232
                                                                                        _roots.scopes[-1].append(local_t2p_l1693_155f42afa1_1232)
                                                                                    value_1234 = local_t2p_l1693_155f42afa1_1232
                                                                                    value_1235 = _Cell(value_1234)
                                                                                    _stmt_stack[-1].append(value_1235)
                                                                                    value_1236 = local_t2p_l1691_5103abea50_1219
                                                                                    value_1237 = _Cell(value_1236)
                                                                                    _stmt_stack[-1].append(value_1237)
                                                                                    value_1238 = local_t2p_l1692_eda90cdc6e_1226
                                                                                    value_1239 = _Cell(value_1238)
                                                                                    _stmt_stack[-1].append(value_1239)
                                                                                    def value_1240():
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1241 = local_t2p_l1635_2082b84d04_478.get()
                                                                                                _stmt_stack[-1].append(value_1241)
                                                                                                value_1242 = _Cell(value_1241)
                                                                                                _stmt_stack[-1].append(value_1242)
                                                                                                value_1243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1242)
                                                                                                _stmt_stack[-1].append(value_1243)
                                                                                                value_1244 = _Cell(value_1243)
                                                                                                _stmt_stack[-1].append(value_1244)
                                                                                                value_1245 = 1.0
                                                                                                value_1246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1245,))
                                                                                                _stmt_stack[-1].append(value_1246)
                                                                                                value_1247 = _Cell(value_1246)
                                                                                                _stmt_stack[-1].append(value_1247)
                                                                                                value_1248 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_1244, value_1247)
                                                                                                _stmt_stack[-1].append(value_1248)
                                                                                                value_1249 = _Cell(value_1248)
                                                                                                _stmt_stack[-1].append(value_1249)
                                                                                                value_1250 = _roots.keep(_Vector([value_1249], 1))
                                                                                                local_t2p_l1694_652d4f0a7a_1250 = _roots.bind(_Cell(value_1250))
                                                                                            value_1252 = _roots.keep(local_t2p_l1694_652d4f0a7a_1250)
                                                                                            value_1253 = value_1252
                                                                                        return value_1253
                                                                                    value_1254 = _roots.keep(value_1240())
                                                                                    value_1255 = _Cell(value_1254)
                                                                                    _stmt_stack[-1].append(value_1255)
                                                                                    value_1256 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1235, value_1237, value_1239, value_1255)
                                                                                    _stmt_stack[-1].append(value_1256)
                                                                                    value_1257 = value_1256
                                                                                value_1258 = _Cell(value_1257)
                                                                                _stmt_stack[-1].append(value_1258)
                                                                                value_1259 = local_t2p_l1638_d4f7f28a68_490.get()
                                                                                _stmt_stack[-1].append(value_1259)
                                                                                value_1260 = _Cell(value_1259)
                                                                                _stmt_stack[-1].append(value_1260)
                                                                                value_1261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1260)
                                                                                _stmt_stack[-1].append(value_1261)
                                                                                value_1262 = _Cell(value_1261)
                                                                                _stmt_stack[-1].append(value_1262)
                                                                                value_1263 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1258, value_1262)
                                                                                value_1264 = not (value_1263)
                                                                                value_1265 = value_1264
                                                                                value_1266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1265,))
                                                                                _stmt_stack[-1].append(value_1266)
                                                                                value_1215 = value_1266
                                                                            value_1267 = _roots.keep(value_1215)
                                                                        local_t2p_l1685_791d5f4095_1142.value = value_1267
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
                                                value_1268 = local_t2p_l1685_791d5f4095_1142.get()
                                                _stmt_stack[-1].append(value_1268)
                                                value_1269 = value_1268
                                            return value_1269
                                        value_1270 = _roots.keep(value_1139())
                                        value_1271 = _Cell(value_1270)
                                        _stmt_stack[-1].append(value_1271)
                                        value_1272 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1271)
                                        if value_1272:
                                            def value_1273():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1274 = local_t2p_l1667_c06ade3d60_923.get()
                                                                _stmt_stack[-1].append(value_1274)
                                                                value_1275 = _Cell(value_1274)
                                                                _stmt_stack[-1].append(value_1275)
                                                                value_1276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1275)
                                                                _stmt_stack[-1].append(value_1276)
                                                                local_t2p_l1695_0aae7a2891_1276 = value_1276
                                                                _roots.scopes[-1].append(local_t2p_l1695_0aae7a2891_1276)
                                                            with _roots.heap.statement_context:
                                                                value_1278 = local_t2p_l1619_815cffc3c1_42.get()
                                                                _stmt_stack[-1].append(value_1278)
                                                                value_1279 = _Cell(value_1278)
                                                                _stmt_stack[-1].append(value_1279)
                                                                value_1280 = local_t2p_l1695_0aae7a2891_1276
                                                                value_1281 = _Cell(value_1280)
                                                                _stmt_stack[-1].append(value_1281)
                                                                value_1282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1279, value_1281)
                                                            value_1283 = local_t2p_l1695_0aae7a2891_1276
                                                            value_1284 = value_1283
                                                        value_1285 = _roots.keep(value_1284)
                                            value_1273()
                                        else:
                                            pass
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1286 = local_t2p_l1606_9baef8b129_1.get()
                        local_t2p_l1696_7c082f9cd6_1286 = value_1286
                        _roots.scopes[-1].append(local_t2p_l1696_7c082f9cd6_1286)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1288 = "options"
                        value_1289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1288,))
                        local_t2p_l1697_c311290fba_1289 = value_1289
                        _roots.scopes[-1].append(local_t2p_l1697_c311290fba_1289)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1291 = local_t2p_l1616_53e1bde191_30.get()
                            _stmt_stack[-1].append(value_1291)
                            value_1292 = _Cell(value_1291)
                            _stmt_stack[-1].append(value_1292)
                            value_1293 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1292)
                            _stmt_stack[-1].append(value_1293)
                            local_t2p_l1698_874b103f2b_1293 = value_1293
                            _roots.scopes[-1].append(local_t2p_l1698_874b103f2b_1293)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1295 = local_t2p_l1696_7c082f9cd6_1286
                            value_1296 = _Cell(value_1295)
                            _stmt_stack[-1].append(value_1296)
                            value_1297 = local_t2p_l1697_c311290fba_1289
                            value_1298 = _Cell(value_1297)
                            _stmt_stack[-1].append(value_1298)
                            value_1299 = local_t2p_l1698_874b103f2b_1293
                            value_1300 = _Cell(value_1299)
                            _stmt_stack[-1].append(value_1300)
                            value_1301 = _Cell(True)
                            _stmt_stack[-1].append(value_1301)
                            value_1302 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1296, value_1298, value_1300, value_1301)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1303 = local_t2p_l1698_874b103f2b_1293
                        value_1304 = value_1303
                    value_1305 = _roots.keep(value_1304)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1306 = local_t2p_l1620_77574b5ffb_46.get()
                _stmt_stack[-1].append(value_1306)
                value_1307 = _Cell(value_1306)
                _stmt_stack[-1].append(value_1307)
                value_1308 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1307)
                _stmt_stack[-1].append(value_1308)
                value_1309 = _Cell(value_1308)
                _stmt_stack[-1].append(value_1309)
                value_1310 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1309)
                if value_1310:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_1311 = local_t2p_l1606_9baef8b129_1.get()
                                local_t2p_l1699_9ba02651eb_1311 = value_1311
                                _roots.scopes[-1].append(local_t2p_l1699_9ba02651eb_1311)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_1313 = "pendingMin"
                                value_1314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1313,))
                                local_t2p_l1700_2c73da1af7_1314 = value_1314
                                _roots.scopes[-1].append(local_t2p_l1700_2c73da1af7_1314)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_1316 = 0.0
                                    value_1317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1316,))
                                    local_t2p_l1701_d334225e2d_1317 = value_1317
                                    _roots.scopes[-1].append(local_t2p_l1701_d334225e2d_1317)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1319 = local_t2p_l1699_9ba02651eb_1311
                                    value_1320 = _Cell(value_1319)
                                    _stmt_stack[-1].append(value_1320)
                                    value_1321 = local_t2p_l1700_2c73da1af7_1314
                                    value_1322 = _Cell(value_1321)
                                    _stmt_stack[-1].append(value_1322)
                                    value_1323 = local_t2p_l1701_d334225e2d_1317
                                    value_1324 = _Cell(value_1323)
                                    _stmt_stack[-1].append(value_1324)
                                    value_1325 = _Cell(True)
                                    _stmt_stack[-1].append(value_1325)
                                    value_1326 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1320, value_1322, value_1324, value_1325)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1327 = local_t2p_l1701_d334225e2d_1317
                                value_1328 = value_1327
                            value_1329 = _roots.keep(value_1328)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_1330 = local_t2p_l1606_9baef8b129_1.get()
                                local_t2p_l1702_81478edeba_1330 = value_1330
                                _roots.scopes[-1].append(local_t2p_l1702_81478edeba_1330)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_1332 = "itemSizeCacheVersion"
                                value_1333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1332,))
                                local_t2p_l1703_c1481a5fc4_1333 = value_1333
                                _roots.scopes[-1].append(local_t2p_l1703_c1481a5fc4_1333)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1335 = local_t2p_l1702_81478edeba_1330
                                value_1336 = _Cell(value_1335)
                                _stmt_stack[-1].append(value_1336)
                                value_1337 = local_t2p_l1703_c1481a5fc4_1333
                                value_1338 = _Cell(value_1337)
                                _stmt_stack[-1].append(value_1338)
                                value_1339 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1336, value_1338)
                                _stmt_stack[-1].append(value_1339)
                                value_1340 = _Cell(value_1339)
                                _stmt_stack[-1].append(value_1340)
                                value_1341 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_1340)
                                _stmt_stack[-1].append(value_1341)
                                local_t2p_l1704_1b585e45bc_1341 = value_1341
                                _roots.scopes[-1].append(local_t2p_l1704_1b585e45bc_1341)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1343 = local_t2p_l1704_1b585e45bc_1341
                                value_1344 = _Cell(value_1343)
                                _stmt_stack[-1].append(value_1344)
                                value_1345 = _Cell(1.0)
                                _stmt_stack[-1].append(value_1345)
                                value_1346 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_1344, value_1345)
                                _stmt_stack[-1].append(value_1346)
                                local_t2p_l1705_ce9486d568_1346 = value_1346
                                _roots.scopes[-1].append(local_t2p_l1705_ce9486d568_1346)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1348 = local_t2p_l1702_81478edeba_1330
                                value_1349 = _Cell(value_1348)
                                _stmt_stack[-1].append(value_1349)
                                value_1350 = local_t2p_l1703_c1481a5fc4_1333
                                value_1351 = _Cell(value_1350)
                                _stmt_stack[-1].append(value_1351)
                                value_1352 = local_t2p_l1705_ce9486d568_1346
                                value_1353 = _Cell(value_1352)
                                _stmt_stack[-1].append(value_1353)
                                value_1354 = _Cell(True)
                                _stmt_stack[-1].append(value_1354)
                                value_1355 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1349, value_1351, value_1353, value_1354)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1356 = local_t2p_l1704_1b585e45bc_1341
                            value_1357 = value_1356
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1358 = local_t2p_l1621_5eca5aa561_50.get()
                _stmt_stack[-1].append(value_1358)
                value_1359 = _Cell(value_1358)
                _stmt_stack[-1].append(value_1359)
                value_1360 = False
                value_1361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1360,))
                _stmt_stack[-1].append(value_1361)
                value_1362 = _Cell(value_1361)
                _stmt_stack[-1].append(value_1362)
                value_1363 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1359, value_1362)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1364 = local_t2p_l1622_fa4d1e5576_54.get()
                _stmt_stack[-1].append(value_1364)
                value_1365 = _Cell(value_1364)
                _stmt_stack[-1].append(value_1365)
                value_1366 = 0.0
                value_1367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1366,))
                _stmt_stack[-1].append(value_1367)
                value_1368 = _Cell(value_1367)
                _stmt_stack[-1].append(value_1368)
                value_1369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1365, value_1368)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1370 = local_t2p_l1618_0b7ee226e5_38.get()
                        _stmt_stack[-1].append(value_1370)
                        value_1371 = _Cell(value_1370)
                        _stmt_stack[-1].append(value_1371)
                        value_1372 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1371)
                        _stmt_stack[-1].append(value_1372)
                        local_t2p_l1706_072e590982_1372 = value_1372
                        _roots.scopes[-1].append(local_t2p_l1706_072e590982_1372)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1374 = local_t2p_l1706_072e590982_1372
                    value_1375 = _Cell(value_1374)
                    _stmt_stack[-1].append(value_1375)
                    value_1376 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1375)
                    if value_1376:
                        value_1378 = local_t2p_l1606_9baef8b129_1.get()
                        _stmt_stack[-1].append(value_1378)
                        value_1379 = _Cell(value_1378)
                        _stmt_stack[-1].append(value_1379)
                        value_1380 = _Cell("scrollOffset")
                        _stmt_stack[-1].append(value_1380)
                        value_1381 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1379, value_1380)
                        _stmt_stack[-1].append(value_1381)
                        value_1382 = _Cell(value_1381)
                        _stmt_stack[-1].append(value_1382)
                        value_1383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1383)
                        value_1384 = _Cell(value_1383)
                        _stmt_stack[-1].append(value_1384)
                        value_1385 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1382, value_1384)
                        value_1386 = not (value_1385)
                        value_1387 = value_1386
                        value_1388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1387,))
                        _stmt_stack[-1].append(value_1388)
                        value_1377 = value_1388
                    else:
                        value_1389 = local_t2p_l1706_072e590982_1372
                        value_1377 = value_1389
                    value_1390 = _roots.keep(value_1377)
                value_1391 = _Cell(value_1390)
                _stmt_stack[-1].append(value_1391)
                value_1392 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1391)
                if value_1392:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1393 = _Cell("anchorKey")
                            _stmt_stack[-1].append(value_1393)
                            value_1394 = _Cell(False)
                            _stmt_stack[-1].append(value_1394)
                            value_1395 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1393, value_1394)
                            _stmt_stack[-1].append(value_1395)
                            local_t2p_l1707_3c87365ab9_1395 = value_1395
                            _roots.scopes[-1].append(local_t2p_l1707_3c87365ab9_1395)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1397 = _Cell("anchorOffset")
                            _stmt_stack[-1].append(value_1397)
                            value_1398 = _Cell(False)
                            _stmt_stack[-1].append(value_1398)
                            value_1399 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1397, value_1398)
                            _stmt_stack[-1].append(value_1399)
                            local_t2p_l1708_1a9188ee38_1399 = _roots.bind(_Cell(value_1399))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1401 = _Cell("newMeasurements")
                            _stmt_stack[-1].append(value_1401)
                            value_1402 = _Cell(False)
                            _stmt_stack[-1].append(value_1402)
                            value_1403 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1401, value_1402)
                            _stmt_stack[-1].append(value_1403)
                            local_t2p_l1709_3be538cd91_1403 = value_1403
                            _roots.scopes[-1].append(local_t2p_l1709_3be538cd91_1403)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1405 = _Cell("count")
                            _stmt_stack[-1].append(value_1405)
                            value_1406 = _Cell(False)
                            _stmt_stack[-1].append(value_1406)
                            value_1407 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1405, value_1406)
                            _stmt_stack[-1].append(value_1407)
                            local_t2p_l1710_9db5d9f9de_1407 = value_1407
                            _roots.scopes[-1].append(local_t2p_l1710_9db5d9f9de_1407)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1409 = _Cell("getItemKey")
                            _stmt_stack[-1].append(value_1409)
                            value_1410 = _Cell(False)
                            _stmt_stack[-1].append(value_1410)
                            value_1411 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1409, value_1410)
                            _stmt_stack[-1].append(value_1411)
                            local_t2p_l1711_eff5b67206_1411 = value_1411
                            _roots.scopes[-1].append(local_t2p_l1711_eff5b67206_1411)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1413 = _Cell("idx")
                            _stmt_stack[-1].append(value_1413)
                            value_1414 = _Cell(True)
                            _stmt_stack[-1].append(value_1414)
                            value_1415 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1413, value_1414)
                            _stmt_stack[-1].append(value_1415)
                            local_t2p_l1712_3c4a552f24_1415 = _roots.bind(_Cell(value_1415))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1417 = local_t2p_l1618_0b7ee226e5_38.get()
                            _stmt_stack[-1].append(value_1417)
                            value_1418 = _Cell(value_1417)
                            _stmt_stack[-1].append(value_1418)
                            value_1419 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1418)
                            _stmt_stack[-1].append(value_1419)
                            value_1420 = _Cell(value_1419)
                            _stmt_stack[-1].append(value_1420)
                            value_1421 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_1420)
                            _stmt_stack[-1].append(value_1421)
                            local_t2p_l1713_0e73cc2573_1421 = _roots.bind(_Cell(value_1421))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1423 = local_t2p_l1707_3c87365ab9_1395
                            value_1424 = _Cell(value_1423)
                            _stmt_stack[-1].append(value_1424)
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l1714_0656b8ade9_1424 = _roots.bind(_Cell(None, False))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_1426 = None
                                    try:
                                        try:
                                            def value_1428():
                                                _stmt_stack.append([])
                                                try:
                                                    value_1429 = local_t2p_l1713_0e73cc2573_1421.get()
                                                    _stmt_stack[-1].append(value_1429)
                                                    value_1430 = _Cell(value_1429)
                                                    _stmt_stack[-1].append(value_1430)
                                                    value_1431 = _Cell(0.0)
                                                    _stmt_stack[-1].append(value_1431)
                                                    value_1432 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_1430, value_1431)
                                                    _stmt_stack[-1].append(value_1432)
                                                    local_t2p_l1714_0656b8ade9_1424.value = value_1432
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1428()
                                        except _Thrown as value_1427:
                                            if value_1427.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l1715_87f095d5a5_1432 = _roots.bind(_Cell(value_1427.value))
                                                    with _roots.heap.statement_context:
                                                        value_1434 = None
                                                        try:
                                                            try:
                                                                def value_1436():
                                                                    with _roots.heap.statement_context:
                                                                        value_1437 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1439 = local_t2p_l1713_0e73cc2573_1421.get()
                                                                                    _stmt_stack[-1].append(value_1439)
                                                                                    value_1440 = _Cell(value_1439)
                                                                                    _stmt_stack[-1].append(value_1440)
                                                                                    value_1441 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_1440)
                                                                            except _Thrown as value_1438:
                                                                                if value_1438.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l1716_01c8f5e0f8_1441 = _roots.bind(_Cell(value_1438.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_1438:
                                                                            value_1437 = value_1438
                                                                        if not isinstance(value_1437, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_1437):
                                                                                    pass
                                                                            except BaseException as value_1438:
                                                                                value_1437 = value_1438
                                                                        if value_1437 is not None:
                                                                            raise value_1437
                                                                value_1436()
                                                            except _Thrown as value_1435:
                                                                if value_1435.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1717_aa343da678_1442 = _roots.bind(_Cell(value_1435.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_1435:
                                                            value_1434 = value_1435
                                                        if not isinstance(value_1434, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_1434):
                                                                    pass
                                                            except BaseException as value_1435:
                                                                value_1434 = value_1435
                                                        if value_1434 is not None:
                                                            raise value_1434
                                                    with _roots.heap.statement_context:
                                                        value_1444 = local_t2p_l1715_87f095d5a5_1432.get()
                                                        _stmt_stack[-1].append(value_1444)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_1444, True)
                                            else:
                                                raise
                                    except BaseException as value_1427:
                                        value_1426 = value_1427
                                    if not isinstance(value_1426, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_1426):
                                                pass
                                        except BaseException as value_1427:
                                            value_1426 = value_1427
                                    if value_1426 is not None:
                                        raise value_1426
                                value_1445 = local_t2p_l1714_0656b8ade9_1424.get()
                                _stmt_stack[-1].append(value_1445)
                                value_1446 = value_1445
                            value_1447 = _Cell(value_1446)
                            _stmt_stack[-1].append(value_1447)
                            value_1448 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1424, value_1447)
                        with _roots.heap.statement_context:
                            value_1449 = local_t2p_l1708_1a9188ee38_1399.get()
                            _stmt_stack[-1].append(value_1449)
                            value_1450 = _Cell(value_1449)
                            _stmt_stack[-1].append(value_1450)
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l1718_b778939fb9_1450 = _roots.bind(_Cell(None, False))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_1452 = None
                                    try:
                                        try:
                                            def value_1454():
                                                _stmt_stack.append([])
                                                try:
                                                    value_1455 = local_t2p_l1713_0e73cc2573_1421.get()
                                                    _stmt_stack[-1].append(value_1455)
                                                    value_1456 = _Cell(value_1455)
                                                    _stmt_stack[-1].append(value_1456)
                                                    value_1457 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_1457)
                                                    value_1458 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_1456, value_1457)
                                                    _stmt_stack[-1].append(value_1458)
                                                    local_t2p_l1718_b778939fb9_1450.value = value_1458
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1454()
                                        except _Thrown as value_1453:
                                            if value_1453.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l1719_f3dbdfe22f_1458 = _roots.bind(_Cell(value_1453.value))
                                                    with _roots.heap.statement_context:
                                                        value_1460 = None
                                                        try:
                                                            try:
                                                                def value_1462():
                                                                    with _roots.heap.statement_context:
                                                                        value_1463 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1465 = local_t2p_l1713_0e73cc2573_1421.get()
                                                                                    _stmt_stack[-1].append(value_1465)
                                                                                    value_1466 = _Cell(value_1465)
                                                                                    _stmt_stack[-1].append(value_1466)
                                                                                    value_1467 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_1466)
                                                                            except _Thrown as value_1464:
                                                                                if value_1464.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l1720_a205effc23_1467 = _roots.bind(_Cell(value_1464.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_1464:
                                                                            value_1463 = value_1464
                                                                        if not isinstance(value_1463, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_1463):
                                                                                    pass
                                                                            except BaseException as value_1464:
                                                                                value_1463 = value_1464
                                                                        if value_1463 is not None:
                                                                            raise value_1463
                                                                value_1462()
                                                            except _Thrown as value_1461:
                                                                if value_1461.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1721_2091e83c55_1468 = _roots.bind(_Cell(value_1461.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_1461:
                                                            value_1460 = value_1461
                                                        if not isinstance(value_1460, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_1460):
                                                                    pass
                                                            except BaseException as value_1461:
                                                                value_1460 = value_1461
                                                        if value_1460 is not None:
                                                            raise value_1460
                                                    with _roots.heap.statement_context:
                                                        value_1470 = local_t2p_l1719_f3dbdfe22f_1458.get()
                                                        _stmt_stack[-1].append(value_1470)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_1470, True)
                                            else:
                                                raise
                                    except BaseException as value_1453:
                                        value_1452 = value_1453
                                    if not isinstance(value_1452, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_1452):
                                                pass
                                        except BaseException as value_1453:
                                            value_1452 = value_1453
                                    if value_1452 is not None:
                                        raise value_1452
                                value_1471 = local_t2p_l1718_b778939fb9_1450.get()
                                _stmt_stack[-1].append(value_1471)
                                value_1472 = value_1471
                            value_1473 = _Cell(value_1472)
                            _stmt_stack[-1].append(value_1473)
                            value_1474 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1450, value_1473)
                        _stmt_stack.append([])
                        try:
                            value_1475 = local_t2p_l1713_0e73cc2573_1421.get()
                            _stmt_stack[-1].append(value_1475)
                            value_1476 = _Cell(value_1475)
                            _stmt_stack[-1].append(value_1476)
                            value_1477 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1477)
                            value_1478 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_1476, value_1477)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1479 = local_t2p_l1709_3be538cd91_1403
                            value_1480 = _Cell(value_1479)
                            _stmt_stack[-1].append(value_1480)
                            with _roots.heap.scope_context:
                                try:
                                    value_1481 = local_t2p_l1606_9baef8b129_1.get()
                                    local_t2p_l1722_6f7e1af8a8_1481 = value_1481
                                    _roots.scopes[-1].append(local_t2p_l1722_6f7e1af8a8_1481)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1483 = local_t2p_l1722_6f7e1af8a8_1481
                                    value_1484 = _Cell(value_1483)
                                    _stmt_stack[-1].append(value_1484)
                                    value_1485 = "getMeasurements"
                                    value_1486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1485,))
                                    _stmt_stack[-1].append(value_1486)
                                    value_1487 = _Cell(value_1486)
                                    _stmt_stack[-1].append(value_1487)
                                    value_1488 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1484, value_1487)
                                    _stmt_stack[-1].append(value_1488)
                                    local_t2p_l1723_8c3b309948_1488 = value_1488
                                    _roots.scopes[-1].append(local_t2p_l1723_8c3b309948_1488)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1490 = local_t2p_l1722_6f7e1af8a8_1481
                                    value_1491 = _Cell(value_1490)
                                    _stmt_stack[-1].append(value_1491)
                                    value_1492 = local_t2p_l1723_8c3b309948_1488
                                    value_1493 = _Cell(value_1492)
                                    _stmt_stack[-1].append(value_1493)
                                    value_1494 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1491, value_1493)
                                    _stmt_stack[-1].append(value_1494)
                                    local_t2p_l1724_6f8d172757_1494 = value_1494
                                    _roots.scopes[-1].append(local_t2p_l1724_6f8d172757_1494)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1496 = local_t2p_l1724_6f8d172757_1494
                                value_1497 = _Cell(value_1496)
                                _stmt_stack[-1].append(value_1497)
                                value_1498 = local_t2p_l1722_6f7e1af8a8_1481
                                value_1499 = _Cell(value_1498)
                                _stmt_stack[-1].append(value_1499)
                                value_1500 = local_t2p_l1723_8c3b309948_1488
                                value_1501 = _Cell(value_1500)
                                _stmt_stack[-1].append(value_1501)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1502 = _Vector([], 0)
                                        local_t2p_l1725_8f6917fb6b_1502 = _roots.bind(_Cell(value_1502))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1504 = _roots.keep(local_t2p_l1725_8f6917fb6b_1502)
                                    value_1505 = value_1504
                                value_1506 = _Cell(value_1505)
                                _stmt_stack[-1].append(value_1506)
                                value_1507 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1497, value_1499, value_1501, value_1506)
                                _stmt_stack[-1].append(value_1507)
                                value_1508 = value_1507
                            value_1509 = _Cell(value_1508)
                            _stmt_stack[-1].append(value_1509)
                            value_1510 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1480, value_1509)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1511 = local_t2p_l1606_9baef8b129_1.get()
                            _stmt_stack[-1].append(value_1511)
                            value_1512 = _Cell(value_1511)
                            _stmt_stack[-1].append(value_1512)
                            value_1513 = _Cell("options")
                            _stmt_stack[-1].append(value_1513)
                            value_1514 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1512, value_1513)
                            _stmt_stack[-1].append(value_1514)
                            value_1515 = _Cell(value_1514)
                            _stmt_stack[-1].append(value_1515)
                            value_1516 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_1515)
                            _stmt_stack[-1].append(value_1516)
                            local_t2p_l1726_00abcf0e1f_1516 = value_1516
                            _roots.scopes[-1].append(local_t2p_l1726_00abcf0e1f_1516)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1518 = local_t2p_l1710_9db5d9f9de_1407
                            value_1519 = _Cell(value_1518)
                            _stmt_stack[-1].append(value_1519)
                            value_1520 = local_t2p_l1726_00abcf0e1f_1516
                            value_1521 = _Cell(value_1520)
                            _stmt_stack[-1].append(value_1521)
                            value_1522 = _Cell("count")
                            _stmt_stack[-1].append(value_1522)
                            value_1523 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1521, value_1522)
                            _stmt_stack[-1].append(value_1523)
                            value_1524 = _Cell(value_1523)
                            _stmt_stack[-1].append(value_1524)
                            value_1525 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1519, value_1524)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1526 = local_t2p_l1711_eff5b67206_1411
                            value_1527 = _Cell(value_1526)
                            _stmt_stack[-1].append(value_1527)
                            value_1528 = local_t2p_l1726_00abcf0e1f_1516
                            value_1529 = _Cell(value_1528)
                            _stmt_stack[-1].append(value_1529)
                            value_1530 = _Cell("getItemKey")
                            _stmt_stack[-1].append(value_1530)
                            value_1531 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1529, value_1530)
                            _stmt_stack[-1].append(value_1531)
                            value_1532 = _Cell(value_1531)
                            _stmt_stack[-1].append(value_1532)
                            value_1533 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1527, value_1532)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1534 = local_t2p_l1712_3c4a552f24_1415.get()
                            _stmt_stack[-1].append(value_1534)
                            value_1535 = _Cell(value_1534)
                            _stmt_stack[-1].append(value_1535)
                            value_1536 = 0.0
                            value_1537 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1536,))
                            _stmt_stack[-1].append(value_1537)
                            value_1538 = _Cell(value_1537)
                            _stmt_stack[-1].append(value_1538)
                            value_1539 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1535, value_1538)
                        except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_1540 = local_t2p_l1712_3c4a552f24_1415.get()
                                            _stmt_stack[-1].append(value_1540)
                                            value_1541 = _Cell(value_1540)
                                            _stmt_stack[-1].append(value_1541)
                                            value_1542 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1541)
                                            _stmt_stack[-1].append(value_1542)
                                            value_1543 = _Cell(value_1542)
                                            _stmt_stack[-1].append(value_1543)
                                            value_1544 = local_t2p_l1710_9db5d9f9de_1407
                                            value_1545 = _Cell(value_1544)
                                            _stmt_stack[-1].append(value_1545)
                                            value_1546 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1545)
                                            _stmt_stack[-1].append(value_1546)
                                            value_1547 = _Cell(value_1546)
                                            _stmt_stack[-1].append(value_1547)
                                            value_1548 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_1548)
                                            value_1549 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1543, value_1547, value_1548)
                                            value_1550 = value_1549
                                            value_1551 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1550,))
                                            _stmt_stack[-1].append(value_1551)
                                            local_t2p_l1727_5c9ab8bba3_1551 = value_1551
                                            _roots.scopes[-1].append(local_t2p_l1727_5c9ab8bba3_1551)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1553 = local_t2p_l1727_5c9ab8bba3_1551
                                        value_1554 = _Cell(value_1553)
                                        _stmt_stack[-1].append(value_1554)
                                        value_1555 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1554)
                                        if value_1555:
                                            value_1557 = local_t2p_l1711_eff5b67206_1411
                                            value_1558 = _Cell(value_1557)
                                            _stmt_stack[-1].append(value_1558)
                                            value_1559 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1558)
                                            _stmt_stack[-1].append(value_1559)
                                            value_1560 = _Cell(value_1559)
                                            _stmt_stack[-1].append(value_1560)
                                            value_1561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_1561)
                                            value_1562 = _Cell(value_1561)
                                            _stmt_stack[-1].append(value_1562)
                                            def value_1563():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1564 = local_t2p_l1712_3c4a552f24_1415.get()
                                                        _stmt_stack[-1].append(value_1564)
                                                        value_1565 = _Cell(value_1564)
                                                        _stmt_stack[-1].append(value_1565)
                                                        value_1566 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1565)
                                                        _stmt_stack[-1].append(value_1566)
                                                        value_1567 = _Cell(value_1566)
                                                        _stmt_stack[-1].append(value_1567)
                                                        value_1568 = _roots.keep(_Vector([value_1567], 1))
                                                        local_t2p_l1728_bc9a76fea5_1568 = _roots.bind(_Cell(value_1568))
                                                    value_1570 = _roots.keep(local_t2p_l1728_bc9a76fea5_1568)
                                                    value_1571 = value_1570
                                                return value_1571
                                            value_1572 = _roots.keep(value_1563())
                                            value_1573 = _Cell(value_1572)
                                            _stmt_stack[-1].append(value_1573)
                                            value_1574 = _Cell("getItemKey")
                                            _stmt_stack[-1].append(value_1574)
                                            value_1575 = _Cell(True)
                                            _stmt_stack[-1].append(value_1575)
                                            value_1576 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1560, value_1562, value_1573, value_1574, value_1575)
                                            _stmt_stack[-1].append(value_1576)
                                            value_1577 = _Cell(value_1576)
                                            _stmt_stack[-1].append(value_1577)
                                            value_1578 = local_t2p_l1707_3c87365ab9_1395
                                            value_1579 = _Cell(value_1578)
                                            _stmt_stack[-1].append(value_1579)
                                            value_1580 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1579)
                                            _stmt_stack[-1].append(value_1580)
                                            value_1581 = _Cell(value_1580)
                                            _stmt_stack[-1].append(value_1581)
                                            value_1582 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1577, value_1581)
                                            value_1583 = not (value_1582)
                                            value_1584 = value_1583
                                            value_1585 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1584,))
                                            _stmt_stack[-1].append(value_1585)
                                            value_1556 = value_1585
                                        else:
                                            value_1586 = local_t2p_l1727_5c9ab8bba3_1551
                                            value_1556 = value_1586
                                        value_1587 = _roots.keep(value_1556)
                                    value_1588 = _Cell(value_1587)
                                    _stmt_stack[-1].append(value_1588)
                                    value_1589 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1588)
                                    value_1590 = value_1589
                                if not value_1590:
                                    break
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        def value_1591():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1592 = local_t2p_l1712_3c4a552f24_1415.get()
                                                    _stmt_stack[-1].append(value_1592)
                                                    value_1593 = _Cell(value_1592)
                                                    _stmt_stack[-1].append(value_1593)
                                                    value_1594 = _Cell("idx")
                                                    _stmt_stack[-1].append(value_1594)
                                                    value_1595 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1593, value_1594)
                                                    _stmt_stack[-1].append(value_1595)
                                                    value_1596 = _Cell(value_1595)
                                                    _stmt_stack[-1].append(value_1596)
                                                    value_1597 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_1596)
                                                    _stmt_stack[-1].append(value_1597)
                                                    local_t2p_l1729_d5fb8267a7_1597 = value_1597
                                                    _roots.scopes[-1].append(local_t2p_l1729_d5fb8267a7_1597)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_1599 = local_t2p_l1729_d5fb8267a7_1597
                                                    value_1600 = _Cell(value_1599)
                                                    _stmt_stack[-1].append(value_1600)
                                                    value_1601 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_1601)
                                                    value_1602 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_1600, value_1601)
                                                    _stmt_stack[-1].append(value_1602)
                                                    local_t2p_l1730_05bb28ad5a_1602 = value_1602
                                                    _roots.scopes[-1].append(local_t2p_l1730_05bb28ad5a_1602)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_1604 = local_t2p_l1712_3c4a552f24_1415.get()
                                                    _stmt_stack[-1].append(value_1604)
                                                    value_1605 = _Cell(value_1604)
                                                    _stmt_stack[-1].append(value_1605)
                                                    value_1606 = local_t2p_l1730_05bb28ad5a_1602
                                                    value_1607 = _Cell(value_1606)
                                                    _stmt_stack[-1].append(value_1607)
                                                    value_1608 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1605, value_1607)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_1609 = local_t2p_l1729_d5fb8267a7_1597
                                                value_1610 = value_1609
                                            return value_1610
                                        value_1611 = _roots.keep(value_1591())
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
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
                        with _roots.heap.statement_context:
                            value_1612 = local_t2p_l1712_3c4a552f24_1415.get()
                            _stmt_stack[-1].append(value_1612)
                            value_1613 = _Cell(value_1612)
                            _stmt_stack[-1].append(value_1613)
                            value_1614 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1613)
                            _stmt_stack[-1].append(value_1614)
                            value_1615 = _Cell(value_1614)
                            _stmt_stack[-1].append(value_1615)
                            value_1616 = local_t2p_l1710_9db5d9f9de_1407
                            value_1617 = _Cell(value_1616)
                            _stmt_stack[-1].append(value_1617)
                            value_1618 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1617)
                            _stmt_stack[-1].append(value_1618)
                            value_1619 = _Cell(value_1618)
                            _stmt_stack[-1].append(value_1619)
                            value_1620 = _Cell("Lt")
                            _stmt_stack[-1].append(value_1620)
                            value_1621 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1615, value_1619, value_1620)
                            value_1622 = value_1621
                            value_1623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1622,))
                            _stmt_stack[-1].append(value_1623)
                            value_1624 = _Cell(value_1623)
                            _stmt_stack[-1].append(value_1624)
                            value_1625 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1624)
                            if value_1625:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1626 = _Cell("anchorItem")
                                        _stmt_stack[-1].append(value_1626)
                                        value_1627 = _Cell(False)
                                        _stmt_stack[-1].append(value_1627)
                                        value_1628 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1626, value_1627)
                                        _stmt_stack[-1].append(value_1628)
                                        local_t2p_l1731_c24e0893ea_1628 = _roots.bind(_Cell(value_1628))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1630 = local_t2p_l1731_c24e0893ea_1628.get()
                                        _stmt_stack[-1].append(value_1630)
                                        value_1631 = _Cell(value_1630)
                                        _stmt_stack[-1].append(value_1631)
                                        value_1632 = local_t2p_l1709_3be538cd91_1403
                                        value_1633 = _Cell(value_1632)
                                        _stmt_stack[-1].append(value_1633)
                                        value_1634 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1633)
                                        _stmt_stack[-1].append(value_1634)
                                        value_1635 = _Cell(value_1634)
                                        _stmt_stack[-1].append(value_1635)
                                        value_1636 = local_t2p_l1712_3c4a552f24_1415.get()
                                        _stmt_stack[-1].append(value_1636)
                                        value_1637 = _Cell(value_1636)
                                        _stmt_stack[-1].append(value_1637)
                                        value_1638 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1637)
                                        _stmt_stack[-1].append(value_1638)
                                        value_1639 = _Cell(value_1638)
                                        _stmt_stack[-1].append(value_1639)
                                        value_1640 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1635, value_1639)
                                        _stmt_stack[-1].append(value_1640)
                                        value_1641 = _Cell(value_1640)
                                        _stmt_stack[-1].append(value_1641)
                                        value_1642 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1631, value_1641)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_1643 = local_t2p_l1731_c24e0893ea_1628.get()
                                        _stmt_stack[-1].append(value_1643)
                                        value_1644 = _Cell(value_1643)
                                        _stmt_stack[-1].append(value_1644)
                                        value_1645 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1644)
                                        _stmt_stack[-1].append(value_1645)
                                        value_1646 = _Cell(value_1645)
                                        _stmt_stack[-1].append(value_1646)
                                        value_1647 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1646)
                                        if value_1647:
                                            def value_1648():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1649 = _Cell("newOffset")
                                                        _stmt_stack[-1].append(value_1649)
                                                        value_1650 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1650)
                                                        value_1651 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1649, value_1650)
                                                        _stmt_stack[-1].append(value_1651)
                                                        local_t2p_l1732_87c7f8248c_1651 = value_1651
                                                        _roots.scopes[-1].append(local_t2p_l1732_87c7f8248c_1651)
                                                    with _roots.heap.statement_context:
                                                        value_1653 = local_t2p_l1732_87c7f8248c_1651
                                                        value_1654 = _Cell(value_1653)
                                                        _stmt_stack[-1].append(value_1654)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1655 = _Cell("Math")
                                                                _stmt_stack[-1].append(value_1655)
                                                                value_1656 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1656)
                                                                value_1657 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1655, value_1656)
                                                                _stmt_stack[-1].append(value_1657)
                                                                local_t2p_l1733_9f592727ef_1657 = value_1657
                                                                _roots.scopes[-1].append(local_t2p_l1733_9f592727ef_1657)
                                                            with _roots.heap.statement_context:
                                                                value_1659 = local_t2p_l1733_9f592727ef_1657
                                                                value_1660 = _Cell(value_1659)
                                                                _stmt_stack[-1].append(value_1660)
                                                                value_1661 = "max"
                                                                value_1662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1661,))
                                                                _stmt_stack[-1].append(value_1662)
                                                                value_1663 = _Cell(value_1662)
                                                                _stmt_stack[-1].append(value_1663)
                                                                value_1664 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1660, value_1663)
                                                                _stmt_stack[-1].append(value_1664)
                                                                local_t2p_l1734_7752b93034_1664 = value_1664
                                                                _roots.scopes[-1].append(local_t2p_l1734_7752b93034_1664)
                                                            with _roots.heap.statement_context:
                                                                value_1666 = local_t2p_l1733_9f592727ef_1657
                                                                value_1667 = _Cell(value_1666)
                                                                _stmt_stack[-1].append(value_1667)
                                                                value_1668 = local_t2p_l1734_7752b93034_1664
                                                                value_1669 = _Cell(value_1668)
                                                                _stmt_stack[-1].append(value_1669)
                                                                value_1670 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1667, value_1669)
                                                                _stmt_stack[-1].append(value_1670)
                                                                local_t2p_l1735_548abfbf50_1670 = value_1670
                                                                _roots.scopes[-1].append(local_t2p_l1735_548abfbf50_1670)
                                                            value_1672 = local_t2p_l1735_548abfbf50_1670
                                                            value_1673 = _Cell(value_1672)
                                                            _stmt_stack[-1].append(value_1673)
                                                            value_1674 = local_t2p_l1733_9f592727ef_1657
                                                            value_1675 = _Cell(value_1674)
                                                            _stmt_stack[-1].append(value_1675)
                                                            value_1676 = local_t2p_l1734_7752b93034_1664
                                                            value_1677 = _Cell(value_1676)
                                                            _stmt_stack[-1].append(value_1677)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1678 = 0.0
                                                                    value_1679 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1678,))
                                                                    _stmt_stack[-1].append(value_1679)
                                                                    value_1680 = _Cell(value_1679)
                                                                    _stmt_stack[-1].append(value_1680)
                                                                    value_1681 = local_t2p_l1731_c24e0893ea_1628.get()
                                                                    _stmt_stack[-1].append(value_1681)
                                                                    value_1682 = _Cell(value_1681)
                                                                    _stmt_stack[-1].append(value_1682)
                                                                    value_1683 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1682)
                                                                    _stmt_stack[-1].append(value_1683)
                                                                    value_1684 = _Cell(value_1683)
                                                                    _stmt_stack[-1].append(value_1684)
                                                                    value_1685 = _Cell("start")
                                                                    _stmt_stack[-1].append(value_1685)
                                                                    value_1686 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1684, value_1685)
                                                                    _stmt_stack[-1].append(value_1686)
                                                                    value_1687 = _Cell(value_1686)
                                                                    _stmt_stack[-1].append(value_1687)
                                                                    value_1688 = local_t2p_l1708_1a9188ee38_1399.get()
                                                                    _stmt_stack[-1].append(value_1688)
                                                                    value_1689 = _Cell(value_1688)
                                                                    _stmt_stack[-1].append(value_1689)
                                                                    value_1690 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1689)
                                                                    _stmt_stack[-1].append(value_1690)
                                                                    value_1691 = _Cell(value_1690)
                                                                    _stmt_stack[-1].append(value_1691)
                                                                    value_1692 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1687, value_1691)
                                                                    _stmt_stack[-1].append(value_1692)
                                                                    value_1693 = _Cell(value_1692)
                                                                    _stmt_stack[-1].append(value_1693)
                                                                    value_1694 = _roots.keep(_Vector([value_1680, value_1693], 2))
                                                                    local_t2p_l1736_d5257b47c1_1694 = _roots.bind(_Cell(value_1694))
                                                                value_1696 = _roots.keep(local_t2p_l1736_d5257b47c1_1694)
                                                                value_1697 = value_1696
                                                            value_1698 = _Cell(value_1697)
                                                            _stmt_stack[-1].append(value_1698)
                                                            value_1699 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1673, value_1675, value_1677, value_1698)
                                                            _stmt_stack[-1].append(value_1699)
                                                            value_1700 = value_1699
                                                        value_1701 = _Cell(value_1700)
                                                        _stmt_stack[-1].append(value_1701)
                                                        value_1702 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1654, value_1701)
                                                    with _roots.heap.statement_context:
                                                        value_1703 = local_t2p_l1732_87c7f8248c_1651
                                                        value_1704 = _Cell(value_1703)
                                                        _stmt_stack[-1].append(value_1704)
                                                        value_1705 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1704)
                                                        _stmt_stack[-1].append(value_1705)
                                                        value_1706 = _Cell(value_1705)
                                                        _stmt_stack[-1].append(value_1706)
                                                        value_1707 = local_t2p_l1606_9baef8b129_1.get()
                                                        _stmt_stack[-1].append(value_1707)
                                                        value_1708 = _Cell(value_1707)
                                                        _stmt_stack[-1].append(value_1708)
                                                        value_1709 = _Cell("scrollOffset")
                                                        _stmt_stack[-1].append(value_1709)
                                                        value_1710 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1708, value_1709)
                                                        _stmt_stack[-1].append(value_1710)
                                                        value_1711 = _Cell(value_1710)
                                                        _stmt_stack[-1].append(value_1711)
                                                        value_1712 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1706, value_1711)
                                                        value_1713 = not (value_1712)
                                                        value_1714 = value_1713
                                                        value_1715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1714,))
                                                        _stmt_stack[-1].append(value_1715)
                                                        value_1716 = _Cell(value_1715)
                                                        _stmt_stack[-1].append(value_1716)
                                                        value_1717 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1716)
                                                        if value_1717:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1718 = local_t2p_l1732_87c7f8248c_1651
                                                                            value_1719 = _Cell(value_1718)
                                                                            _stmt_stack[-1].append(value_1719)
                                                                            value_1720 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1719)
                                                                            _stmt_stack[-1].append(value_1720)
                                                                            value_1721 = _Cell(value_1720)
                                                                            _stmt_stack[-1].append(value_1721)
                                                                            value_1722 = local_t2p_l1606_9baef8b129_1.get()
                                                                            _stmt_stack[-1].append(value_1722)
                                                                            value_1723 = _Cell(value_1722)
                                                                            _stmt_stack[-1].append(value_1723)
                                                                            value_1724 = _Cell("scrollOffset")
                                                                            _stmt_stack[-1].append(value_1724)
                                                                            value_1725 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1723, value_1724)
                                                                            _stmt_stack[-1].append(value_1725)
                                                                            value_1726 = _Cell(value_1725)
                                                                            _stmt_stack[-1].append(value_1726)
                                                                            value_1727 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_1721, value_1726)
                                                                            _stmt_stack[-1].append(value_1727)
                                                                            local_t2p_l1737_c8d83a8490_1727 = value_1727
                                                                            _roots.scopes[-1].append(local_t2p_l1737_c8d83a8490_1727)
                                                                        with _roots.heap.statement_context:
                                                                            value_1729 = local_t2p_l1622_fa4d1e5576_54.get()
                                                                            _stmt_stack[-1].append(value_1729)
                                                                            value_1730 = _Cell(value_1729)
                                                                            _stmt_stack[-1].append(value_1730)
                                                                            value_1731 = local_t2p_l1737_c8d83a8490_1727
                                                                            value_1732 = _Cell(value_1731)
                                                                            _stmt_stack[-1].append(value_1732)
                                                                            value_1733 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1730, value_1732)
                                                                        value_1734 = local_t2p_l1737_c8d83a8490_1727
                                                                        value_1735 = value_1734
                                                                    value_1736 = _roots.keep(value_1735)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_1737 = local_t2p_l1606_9baef8b129_1.get()
                                                                        local_t2p_l1738_b927b68822_1737 = value_1737
                                                                        _roots.scopes[-1].append(local_t2p_l1738_b927b68822_1737)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    try:
                                                                        value_1739 = "scrollOffset"
                                                                        value_1740 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1739,))
                                                                        local_t2p_l1739_18e2cbe73b_1740 = value_1740
                                                                        _roots.scopes[-1].append(local_t2p_l1739_18e2cbe73b_1740)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1742 = local_t2p_l1732_87c7f8248c_1651
                                                                            value_1743 = _Cell(value_1742)
                                                                            _stmt_stack[-1].append(value_1743)
                                                                            value_1744 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1743)
                                                                            _stmt_stack[-1].append(value_1744)
                                                                            local_t2p_l1740_c799d710c8_1744 = value_1744
                                                                            _roots.scopes[-1].append(local_t2p_l1740_c799d710c8_1744)
                                                                        with _roots.heap.statement_context:
                                                                            value_1746 = local_t2p_l1738_b927b68822_1737
                                                                            value_1747 = _Cell(value_1746)
                                                                            _stmt_stack[-1].append(value_1747)
                                                                            value_1748 = local_t2p_l1739_18e2cbe73b_1740
                                                                            value_1749 = _Cell(value_1748)
                                                                            _stmt_stack[-1].append(value_1749)
                                                                            value_1750 = local_t2p_l1740_c799d710c8_1744
                                                                            value_1751 = _Cell(value_1750)
                                                                            _stmt_stack[-1].append(value_1751)
                                                                            value_1752 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_1752)
                                                                            value_1753 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1747, value_1749, value_1751, value_1752)
                                                                        value_1754 = local_t2p_l1740_c799d710c8_1744
                                                                        value_1755 = value_1754
                                                                    value_1756 = _roots.keep(value_1755)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_1757 = True
                                                                            value_1758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1757,))
                                                                            local_t2p_l1741_52cb2ec999_1758 = value_1758
                                                                            _roots.scopes[-1].append(local_t2p_l1741_52cb2ec999_1758)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_1760 = local_t2p_l1621_5eca5aa561_50.get()
                                                                            _stmt_stack[-1].append(value_1760)
                                                                            value_1761 = _Cell(value_1760)
                                                                            _stmt_stack[-1].append(value_1761)
                                                                            value_1762 = local_t2p_l1741_52cb2ec999_1758
                                                                            value_1763 = _Cell(value_1762)
                                                                            _stmt_stack[-1].append(value_1763)
                                                                            value_1764 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1761, value_1763)
                                                                        value_1765 = local_t2p_l1741_52cb2ec999_1758
                                                                        value_1766 = value_1765
                                                                    value_1767 = _roots.keep(value_1766)
                                                        else:
                                                            pass
                                            value_1648()
                                        else:
                                            pass
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1768 = local_t2p_l1621_5eca5aa561_50.get()
                        _stmt_stack[-1].append(value_1768)
                        value_1769 = _Cell(value_1768)
                        _stmt_stack[-1].append(value_1769)
                        value_1770 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1769)
                        _stmt_stack[-1].append(value_1770)
                        local_t2p_l1742_86d2310fff_1770 = value_1770
                        _roots.scopes[-1].append(local_t2p_l1742_86d2310fff_1770)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1772 = local_t2p_l1742_86d2310fff_1770
                    value_1773 = _Cell(value_1772)
                    _stmt_stack[-1].append(value_1773)
                    value_1774 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1773)
                    if value_1774:
                        value_1776 = local_t2p_l1742_86d2310fff_1770
                        value_1775 = value_1776
                    else:
                        value_1777 = local_t2p_l1619_815cffc3c1_42.get()
                        _stmt_stack[-1].append(value_1777)
                        value_1778 = _Cell(value_1777)
                        _stmt_stack[-1].append(value_1778)
                        value_1779 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1778)
                        _stmt_stack[-1].append(value_1779)
                        value_1775 = value_1779
                    value_1780 = _roots.keep(value_1775)
                value_1781 = _Cell(value_1780)
                _stmt_stack[-1].append(value_1781)
                value_1782 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1781)
                if value_1782:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_1783 = local_t2p_l1606_9baef8b129_1.get()
                                local_t2p_l1743_be3afb5a83_1783 = value_1783
                                _roots.scopes[-1].append(local_t2p_l1743_be3afb5a83_1783)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_1785 = "pendingScrollAnchor"
                                value_1786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1785,))
                                local_t2p_l1744_8831f91762_1786 = value_1786
                                _roots.scopes[-1].append(local_t2p_l1744_8831f91762_1786)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1788 = local_t2p_l1621_5eca5aa561_50.get()
                                            _stmt_stack[-1].append(value_1788)
                                            value_1789 = _Cell(value_1788)
                                            _stmt_stack[-1].append(value_1789)
                                            value_1790 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1789)
                                            _stmt_stack[-1].append(value_1790)
                                            value_1791 = _Cell(value_1790)
                                            _stmt_stack[-1].append(value_1791)
                                            value_1792 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1791)
                                            if value_1792:
                                                value_1794 = local_t2p_l1618_0b7ee226e5_38.get()
                                                _stmt_stack[-1].append(value_1794)
                                                value_1795 = _Cell(value_1794)
                                                _stmt_stack[-1].append(value_1795)
                                                value_1796 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1795)
                                                _stmt_stack[-1].append(value_1796)
                                                value_1797 = _Cell(value_1796)
                                                _stmt_stack[-1].append(value_1797)
                                                value_1798 = 0.0
                                                value_1799 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1798,))
                                                _stmt_stack[-1].append(value_1799)
                                                value_1800 = _Cell(value_1799)
                                                _stmt_stack[-1].append(value_1800)
                                                value_1801 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1797, value_1800)
                                                _stmt_stack[-1].append(value_1801)
                                                value_1793 = value_1801
                                            else:
                                                value_1802 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_1802)
                                                value_1793 = value_1802
                                            value_1803 = _Cell(value_1793)
                                            _stmt_stack[-1].append(value_1803)
                                            value_1804 = local_t2p_l1621_5eca5aa561_50.get()
                                            _stmt_stack[-1].append(value_1804)
                                            value_1805 = _Cell(value_1804)
                                            _stmt_stack[-1].append(value_1805)
                                            value_1806 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1805)
                                            _stmt_stack[-1].append(value_1806)
                                            value_1807 = _Cell(value_1806)
                                            _stmt_stack[-1].append(value_1807)
                                            value_1808 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1807)
                                            if value_1808:
                                                value_1810 = local_t2p_l1618_0b7ee226e5_38.get()
                                                _stmt_stack[-1].append(value_1810)
                                                value_1811 = _Cell(value_1810)
                                                _stmt_stack[-1].append(value_1811)
                                                value_1812 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1811)
                                                _stmt_stack[-1].append(value_1812)
                                                value_1813 = _Cell(value_1812)
                                                _stmt_stack[-1].append(value_1813)
                                                value_1814 = 1.0
                                                value_1815 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1814,))
                                                _stmt_stack[-1].append(value_1815)
                                                value_1816 = _Cell(value_1815)
                                                _stmt_stack[-1].append(value_1816)
                                                value_1817 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1813, value_1816)
                                                _stmt_stack[-1].append(value_1817)
                                                value_1809 = value_1817
                                            else:
                                                value_1818 = 0.0
                                                value_1819 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1818,))
                                                _stmt_stack[-1].append(value_1819)
                                                value_1809 = value_1819
                                            value_1820 = _Cell(value_1809)
                                            _stmt_stack[-1].append(value_1820)
                                            value_1821 = local_t2p_l1619_815cffc3c1_42.get()
                                            _stmt_stack[-1].append(value_1821)
                                            value_1822 = _Cell(value_1821)
                                            _stmt_stack[-1].append(value_1822)
                                            value_1823 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1822)
                                            _stmt_stack[-1].append(value_1823)
                                            value_1824 = _Cell(value_1823)
                                            _stmt_stack[-1].append(value_1824)
                                            value_1825 = local_t2p_l1622_fa4d1e5576_54.get()
                                            _stmt_stack[-1].append(value_1825)
                                            value_1826 = _Cell(value_1825)
                                            _stmt_stack[-1].append(value_1826)
                                            value_1827 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1826)
                                            _stmt_stack[-1].append(value_1827)
                                            value_1828 = _Cell(value_1827)
                                            _stmt_stack[-1].append(value_1828)
                                            value_1829 = _roots.keep(_Vector([value_1803, value_1820, value_1824, value_1828], 4))
                                            local_t2p_l1745_aac493346b_1829 = _roots.bind(_Cell(value_1829))
                                        value_1831 = _roots.keep(local_t2p_l1745_aac493346b_1829)
                                        value_1832 = value_1831
                                    value_1833 = _Cell(value_1832)
                                    _stmt_stack[-1].append(value_1833)
                                    value_1834 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_1833)
                                    _stmt_stack[-1].append(value_1834)
                                    local_t2p_l1746_0f8e5d6a4a_1834 = value_1834
                                    _roots.scopes[-1].append(local_t2p_l1746_0f8e5d6a4a_1834)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1836 = local_t2p_l1743_be3afb5a83_1783
                                    value_1837 = _Cell(value_1836)
                                    _stmt_stack[-1].append(value_1837)
                                    value_1838 = local_t2p_l1744_8831f91762_1786
                                    value_1839 = _Cell(value_1838)
                                    _stmt_stack[-1].append(value_1839)
                                    value_1840 = local_t2p_l1746_0f8e5d6a4a_1834
                                    value_1841 = _Cell(value_1840)
                                    _stmt_stack[-1].append(value_1841)
                                    value_1842 = _Cell(True)
                                    _stmt_stack[-1].append(value_1842)
                                    value_1843 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1837, value_1839, value_1841, value_1842)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1844 = local_t2p_l1746_0f8e5d6a4a_1834
                                value_1845 = value_1844
                            value_1846 = _roots.keep(value_1845)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1847 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1847)
                raise _Return(value_1847)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437 = False
def fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437(state, local_t2p_l1787_4c4167fdca_0, local_t2p_l1788_4e6c2848ab_1, local_t2p_l1789_cf36b144ac_2, local_t2p_l1790_450274f35e_3, local_t2p_l1791_50f7ecbecc_4, local_t2p_l1792_aca0c38372_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437 = True
    with state._heap.frame(state, (local_t2p_l1787_4c4167fdca_0, local_t2p_l1788_4e6c2848ab_1, local_t2p_l1789_cf36b144ac_2, local_t2p_l1790_450274f35e_3, local_t2p_l1791_50f7ecbecc_4, local_t2p_l1792_aca0c38372_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1787_4c4167fdca_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1788_4e6c2848ab_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1792_aca0c38372_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1789_cf36b144ac_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1790_450274f35e_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_10462____8ff92ef6eb(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0 = False
def fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0(state, local_t2p_l2077_098d73c45b_0, local_t2p_l2078_8b5896a18e_1, local_t2p_l2079_8512047026_2, local_t2p_l2080_34b6c3a29c_3, local_t2p_l2081_91e746e817_4, local_t2p_l2082_b133ec412f_5, local_t2p_l2083_eb28528119_6, local_t2p_l2084_d8c24e59da_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0 = True
    with state._heap.frame(state, (local_t2p_l2077_098d73c45b_0, local_t2p_l2078_8b5896a18e_1, local_t2p_l2079_8512047026_2, local_t2p_l2080_34b6c3a29c_3, local_t2p_l2081_91e746e817_4, local_t2p_l2082_b133ec412f_5, local_t2p_l2083_eb28528119_6, local_t2p_l2084_d8c24e59da_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l2079_8512047026_2.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l2085_1636a98ccb_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l2085_1636a98ccb_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2085_1636a98ccb_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "removeEventListener"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l2086_1afdb1e639_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l2086_1afdb1e639_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2085_1636a98ccb_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l2086_1afdb1e639_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l2087_7ab6240dc0_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l2087_7ab6240dc0_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l2087_7ab6240dc0_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2085_1636a98ccb_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2086_1afdb1e639_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = "touchstart"
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l2080_34b6c3a29c_3.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _roots.keep(_Vector([value_34, value_38], 2))
                            local_t2p_l2088_c9c74dd12a_39 = _roots.bind(_Cell(value_39))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l2088_c9c74dd12a_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_46 = local_t2p_l2079_8512047026_2.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l2089_45b0b1a2e8_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l2089_45b0b1a2e8_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l2089_45b0b1a2e8_48
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = "removeEventListener"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l2090_40d09093cb_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l2090_40d09093cb_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l2089_45b0b1a2e8_48
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l2090_40d09093cb_55
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l2091_43a546c83e_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l2091_43a546c83e_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l2091_43a546c83e_61
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l2089_45b0b1a2e8_48
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l2090_40d09093cb_55
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_69 = "touchend"
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l2081_91e746e817_4.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _roots.keep(_Vector([value_71, value_75], 2))
                            local_t2p_l2092_76ee652a21_76 = _roots.bind(_Cell(value_76))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = _roots.keep(local_t2p_l2092_76ee652a21_76)
                        value_79 = value_78
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = value_81
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_83 = local_t2p_l2078_8b5896a18e_1.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("_iosTouchEndTimerId")
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_87, value_89)
                        value_91 = not (value_90)
                        value_92 = value_91
                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l2093_ff2a4a20bf_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l2093_ff2a4a20bf_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_95 = local_t2p_l2093_ff2a4a20bf_93
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_96)
                    if value_97:
                        value_99 = local_t2p_l2078_8b5896a18e_1.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("targetWindow")
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_103, value_105)
                        value_107 = not (value_106)
                        value_108 = value_107
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
                        _stmt_stack[-1].append(value_109)
                        value_98 = value_109
                    else:
                        value_110 = local_t2p_l2093_ff2a4a20bf_93
                        value_98 = value_110
                    value_111 = _roots.keep(value_98)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_112)
                if value_113:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l2078_8b5896a18e_1.get()
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell("targetWindow")
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_115, value_116)
                                _stmt_stack[-1].append(value_117)
                                local_t2p_l2094_42c33c169c_117 = value_117
                                _roots.scopes[-1].append(local_t2p_l2094_42c33c169c_117)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_119 = local_t2p_l2094_42c33c169c_117
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = "clearTimeout"
                                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_120, value_123)
                                _stmt_stack[-1].append(value_124)
                                local_t2p_l2095_3d3e3e9249_124 = value_124
                                _roots.scopes[-1].append(local_t2p_l2095_3d3e3e9249_124)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l2094_42c33c169c_117
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = local_t2p_l2095_3d3e3e9249_124
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_127, value_129)
                                _stmt_stack[-1].append(value_130)
                                local_t2p_l2096_4af9f99203_130 = value_130
                                _roots.scopes[-1].append(local_t2p_l2096_4af9f99203_130)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_132 = local_t2p_l2096_4af9f99203_130
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = local_t2p_l2094_42c33c169c_117
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l2095_3d3e3e9249_124
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_138 = local_t2p_l2078_8b5896a18e_1.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell("_iosTouchEndTimerId")
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _roots.keep(_Vector([value_142], 1))
                                    local_t2p_l2097_bcef4ff140_143 = _roots.bind(_Cell(value_143))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_145 = _roots.keep(local_t2p_l2097_bcef4ff140_143)
                                value_146 = value_145
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_133, value_135, value_137, value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = value_148
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_150 = local_t2p_l2078_8b5896a18e_1.get()
                                local_t2p_l2098_c450038df6_150 = value_150
                                _roots.scopes[-1].append(local_t2p_l2098_c450038df6_150)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_152 = "_iosTouchEndTimerId"
                                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                                local_t2p_l2099_6c4d28240f_153 = value_153
                                _roots.scopes[-1].append(local_t2p_l2099_6c4d28240f_153)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    local_t2p_l2100_975617c521_155 = value_155
                                    _roots.scopes[-1].append(local_t2p_l2100_975617c521_155)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_157 = local_t2p_l2098_c450038df6_150
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = local_t2p_l2099_6c4d28240f_153
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = local_t2p_l2100_975617c521_155
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(True)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_158, value_160, value_162, value_163)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_165 = local_t2p_l2100_975617c521_155
                                value_166 = value_165
                            value_167 = _roots.keep(value_166)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_168)
                return value_168
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4 = False
def fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4(state, local_t2p_l3020_c46e945e50_0, local_t2p_l3021_769c770f1d_1, local_t2p_l3022_f46c52d41d_2, local_t2p_l3023_338e3cc57d_3, local_t2p_l3024_1beeabeac6_4, local_t2p_l3025_5a66676681_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4, unit_4b904c3060f4, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4 = True
    with state._heap.frame(state, (local_t2p_l3020_c46e945e50_0, local_t2p_l3021_769c770f1d_1, local_t2p_l3022_f46c52d41d_2, local_t2p_l3023_338e3cc57d_3, local_t2p_l3024_1beeabeac6_4, local_t2p_l3025_5a66676681_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3020_c46e945e50_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3021_769c770f1d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3025_5a66676681_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3022_f46c52d41d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3023_338e3cc57d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3025_5a66676681_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3025_5a66676681_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f = False
def fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f(state, local_t2p_l3935_7af8072874_0, local_t2p_l3936_d6ed3ddf58_1, local_t2p_l3937_fe74bdac1e_2, local_t2p_l3938_9577e71c25_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_31927____22943f3f6f = True
    with state._heap.frame(state, (local_t2p_l3935_7af8072874_0, local_t2p_l3936_d6ed3ddf58_1, local_t2p_l3937_fe74bdac1e_2, local_t2p_l3938_9577e71c25_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3935_7af8072874_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef = False
def fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef(state, local_t2p_l4020_efd975959a_0, local_t2p_l4021_19f52cd4ee_1, local_t2p_l4022_dc8992304b_2, local_t2p_l4023_23c687c7b5_3, local_t2p_l4024_f129c921a3_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef, unit_4e31027b0653
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef = True
    with state._heap.frame(state, (local_t2p_l4020_efd975959a_0, local_t2p_l4021_19f52cd4ee_1, local_t2p_l4022_dc8992304b_2, local_t2p_l4023_23c687c7b5_3, local_t2p_l4024_f129c921a3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4020_efd975959a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4024_f129c921a3_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4021_19f52cd4ee_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4022_dc8992304b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_32236____c2e6a60055(state, value_7, value_9, value_11, value_13)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856 = False
def fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856(state, local_t2p_l4043_2984959a69_0, local_t2p_l4044_0da2cf608d_1, local_t2p_l4045_5e409b4d41_2, local_t2p_l4046_0a56d88530_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856 = True
    with state._heap.frame(state, (local_t2p_l4043_2984959a69_0, local_t2p_l4044_0da2cf608d_1, local_t2p_l4045_5e409b4d41_2, local_t2p_l4046_0a56d88530_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4043_2984959a69_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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
